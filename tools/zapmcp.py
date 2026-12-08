"""Small helper for talking to the Zapier MCP server from GitHub Actions.

Credentials come from GitHub secrets (both are passwords: never printed, scrubbed from every error):
  ZAPIER_MCP_TOKEN – the server's connection token (Zapier server → Settings → API token);
                     sent as "Authorization: Bearer …" to https://mcp.zapier.com/api/v1/connect (preferred)
  ZAPIER_MCP_URL   – alternatively a full server URL (old style, or …/connect?token=…)
"""
import asyncio
import datetime as dt
import json
import logging
import os
import re
import sys
from contextlib import AsyncExitStack

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

logging.getLogger("mcp").setLevel(logging.WARNING)
logging.getLogger("httpx").setLevel(logging.WARNING)

UNFILTERED = "everything, unfiltered: the complete raw result exactly as returned"


CONNECT_URL = "https://mcp.zapier.com/api/v1/connect"


def secret_conn():
    """→ (url, headers) for the Zapier MCP server."""
    token = os.environ.get("ZAPIER_MCP_TOKEN", "").strip()
    url = os.environ.get("ZAPIER_MCP_URL", "").strip()
    if token:
        return url or CONNECT_URL, {"Authorization": f"Bearer {token}"}
    if url:
        return url, {}
    sys.exit("FEHLER: GitHub-Secret ZAPIER_MCP_TOKEN fehlt (Repo → Settings → Secrets and variables → Actions).")


def scrub(text):
    """Remove the secret address (and anything that looks like a Zapier MCP URL) from text."""
    text = str(text)
    for name in ("ZAPIER_MCP_URL", "ZAPIER_MCP_TOKEN"):
        val = os.environ.get(name, "").strip()
        if val:
            text = text.replace(val, "***")
    return re.sub(r"https?://[^\s\"']*zapier\.com[^\s\"']*", "https://***zapier***", text)


class ZapierError(Exception):
    pass


# Newer Zapier MCP servers only offer the generic tools execute_zapier_read_action / execute_zapier_write_action.
# Then the per-action names below are "virtual" tools: (execute tool, selected_api, action key, connection slot).
_R, _W = "execute_zapier_read_action", "execute_zapier_write_action"
VIRTUAL = {
    "youtube_upload_video": (_W, "YouTubeV4CLIAPI", "upload_video", "youtube"),
    "youtube_update_video_thumbnail": (_W, "YouTubeV4CLIAPI", "upload_video_thumbnail", "youtube"),
    "youtube_make_api_get_request": (_R, "YouTubeV4CLIAPI", "_zap_raw_request", "youtube"),
    "google_drive_upload_file": (_W, "GoogleDriveCLIAPI", "file", "drive"),
    "google_drive_make_api_get_request": (_R, "GoogleDriveCLIAPI", "_zap_raw_request", "drive"),
    "google_drive_make_api_mutating_request": (_W, "GoogleDriveCLIAPI", "_zap_raw_request", "drive"),
}


class Zapier:
    """async with Zapier() as z: tools = z.tools; data = await z.call(name, args)"""

    def __init__(self, call_timeout_min=25, connections=None):
        """connections: {"youtube": <connection_id>, "drive": <connection_id>} – used for the generic tools."""
        self.call_timeout = dt.timedelta(minutes=call_timeout_min)
        self.tools = {}
        self.virtual = {}
        self.connections = connections or {}

    async def __aenter__(self):
        self._stack = AsyncExitStack()
        try:
            url, headers = secret_conn()
            read, write, _ = await self._stack.enter_async_context(
                streamablehttp_client(url, headers=headers, timeout=60, sse_read_timeout=self.call_timeout.total_seconds()))
            self.session = await self._stack.enter_async_context(
                ClientSession(read, write, read_timeout_seconds=self.call_timeout))
            await self.session.initialize()
            cursor = None
            while True:
                res = await self.session.list_tools(cursor) if cursor else await self.session.list_tools()
                for t in res.tools:
                    self.tools[t.name] = t
                cursor = getattr(res, "nextCursor", None)
                if not cursor:
                    break
            if _R in self.tools and _W in self.tools:
                self.virtual = {n: v for n, v in VIRTUAL.items() if n not in self.tools}
        except BaseException as e:  # noqa: BLE001 – scrub the secret from every error
            try:
                await self._stack.aclose()
            except BaseException:  # noqa: BLE001
                pass
            raise ZapierError("Verbindung zum Zapier-MCP-Server fehlgeschlagen: " + scrub(repr(e))) from None
        return self

    async def __aexit__(self, *exc):
        try:
            await self._stack.aclose()
        except BaseException:  # noqa: BLE001
            pass
        return False

    def find(self, pattern, required=True):
        """Return the tool name matching a regex (first match, sorted), e.g. r'youtube.*upload.*video'."""
        names = set(self.tools) | set(self.virtual)
        hits = sorted(n for n in names if re.search(pattern, n, re.I))
        if not hits and required:
            raise ZapierError(f"Kein Werkzeug passt zu /{pattern}/. Angeboten werden: {', '.join(sorted(names))}")
        return hits[0] if hits else None

    def params(self, name):
        if name in self.virtual:
            return {}
        schema = self.tools[name].inputSchema or {}
        return schema.get("properties", {})

    def fit_args(self, name, args):
        """Keep only parameters the tool offers and coerce booleans / lists to the schema's types."""
        if name in self.virtual:   # generic tool: wrap into execute_zapier_*_action arguments
            tool, api, action, slot = self.virtual[name]
            params = {k: ("true" if v else "false") if isinstance(v, bool) else v
                      for k, v in args.items() if v is not None and k != "output_hint"}
            if action == "_zap_raw_request":
                params.setdefault("fail_on_errors", "false")
            out = {"selected_api": api, "action": action, "tool_name": name, "params": params}
            if self.connections.get(slot):
                out["connection_id"] = self.connections[slot]
            return out
        props = self.params(name)
        out = {}
        for k, v in args.items():
            if k not in props or v is None:
                continue
            types = _types(props[k])
            if isinstance(v, bool) and "boolean" not in types and "string" in types:
                v = "true" if v else "false"
            elif isinstance(v, list) and "array" not in types and "string" in types:
                v = ",".join(map(str, v))
            out[k] = v
        if "output_hint" in props and "output_hint" not in out:
            out["output_hint"] = UNFILTERED
        return out

    async def call(self, name, args):
        """Call a tool; returns parsed JSON (or text). Raises ZapierError on tool errors."""
        real = self.virtual[name][0] if name in self.virtual else name
        try:
            res = await self.session.call_tool(real, self.fit_args(name, args), read_timeout_seconds=self.call_timeout)
        except BaseException as e:  # noqa: BLE001
            raise ZapierError(f"{name}: " + scrub(repr(e))) from None
        texts = [c.text for c in res.content if getattr(c, "text", None)]
        text = "\n".join(texts)
        if res.isError:
            raise ZapierError(f"{name}: " + scrub(text)[:1500])
        for t in texts:   # first block that is JSON (generic tools add an "Action run ID" block)
            try:
                data = json.loads(t)
            except ValueError:
                continue
            if isinstance(data, dict) and data.get("error") and "results" not in data:
                raise ZapierError(f"{name}: " + scrub(json.dumps(data, ensure_ascii=False))[:1500])
            return data
        return text

    async def api(self, name, url, method=None, querystring=None, body=None):
        """Zapier 'Make API Request' actions: returns the HTTP body of a 2xx answer, else raises."""
        args = {"url": url, "output_hint": UNFILTERED}
        if querystring:
            args["querystring"] = {k: str(v) for k, v in querystring.items()}
        if method:
            args["method"] = method
        if body is not None:
            args["body"] = json.dumps(body, ensure_ascii=False)
            args["headers"] = {"Content-Type": "application/json"}
        data = await self.call(name, args)
        status, payload = http_result(data)
        if status is None or not (200 <= int(status) < 300):
            raise ZapierError(f"{name} {method or 'GET'} {url}: HTTP {status}: {scrub(json.dumps(payload))[:800]}")
        return payload


def _types(prop):
    t = set()
    if "type" in prop:
        t |= set(prop["type"] if isinstance(prop["type"], list) else [prop["type"]])
    for sub in prop.get("anyOf", []) + prop.get("oneOf", []):
        t |= _types(sub)
    return t


def http_result(data):
    """Find {status, body} inside Zapier's nested {'results': {'results': [...]}} answer."""
    stack = [data]
    while stack:
        cur = stack.pop(0)
        if isinstance(cur, dict):
            if "status" in cur and "body" in cur:
                body = cur["body"]
                if isinstance(body, str):
                    try:
                        body = json.loads(body)
                    except ValueError:
                        pass
                return cur["status"], body
            stack.extend(cur.values())
        elif isinstance(cur, list):
            stack.extend(cur)
    return None, data


def run(coro):
    try:
        return asyncio.run(coro)
    except ZapierError as e:
        print("FEHLER:", scrub(e), file=sys.stderr)
        sys.exit(1)

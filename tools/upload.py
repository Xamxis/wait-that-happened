#!/usr/bin/env python3
"""Wait, That Happened? upload (RUNBOOK section U) without Claude: GitHub Actions → Zapier MCP.

Slots (Europe/Vienna, start 13:57 / 17:57):
  slot 1 (14:00): today's <DATE>_1_* (Wed/Sun: the long video + its .jpg thumbnail), then the teasers
                  <DATE>_t1_* and <DATE>_t2_* (Wed/Sun) or <DATE>_t3_* (Thu/Mon) with {LONG_URL} replaced.
  slot 2 (18:00): today's <DATE>_2_* plus any leftover slot-1 file of today (1, t1, t2, t3).

  python3 tools/upload.py                     # scheduled: slot from $SCHEDULE (cron, UTC)
  python3 tools/upload.py --slot 2            # manual
  python3 tools/upload.py --dry-run           # only tools/list, channel check + planned steps, no upload/commit
"""
import argparse
import asyncio
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zapmcp import Zapier, ZapierError, scrub  # noqa: E402

VIE = ZoneInfo("Europe/Vienna")
# Zapier connections (only used when the server offers the generic execute_zapier_* tools)
CONNECTIONS = {"youtube": "02a44fbb-3532-8aab-8e96-4388fc841529",   # YouTube "Wait, That happened?"
               "drive": "023541ec-96a4-8486-a264-17a674fdf589"}     # Google Drive xamxis12
ROOT = Path(__file__).resolve().parent.parent
PENDING = ROOT / "out" / "pending"
LOG = ROOT / "log" / "uploads.md"
RAW = "https://raw.githubusercontent.com/Xamxis/wait-that-happened/main/out/pending/"
CHANNEL_ID = "UCCK1aprn_EqnQ6tDG8QdjNA"              # "Wait, That happened?" – anything else = wrong connection
UPLOADS_PLAYLIST = "UUCK1aprn_EqnQ6tDG8QdjNA"
DRIVE_FOLDER = "1smwZy1LIEDvcnF1clv1NB-Ga3AdFqWts"    # "Wait That Happened Videos" (xamxis12)
DRIVE_LINK = "https://drive.google.com/drive/folders/" + DRIVE_FOLDER
SLOT_TIMES = {(13, 57): "1", (17, 57): "2"}
WAIT_STEP_MIN, WAIT_MAX_MIN = 10, 45
SLOT1_KEYS = ("1", "t1", "t2", "t", "t3")            # t = old-style single teaser, uploaded like t1
ORDER = {"2": 0, "1": 1, "t1": 2, "t2": 3, "t": 4, "t3": 5}   # slot 2: its own Short first, then leftovers

T_UPLOAD = r"youtube.*upload.*video"
T_THUMB = r"youtube.*thumbnail"
T_DRIVE = r"google_drive.*upload_file"
T_YT_GET = r"youtube.*api_get"
T_DRIVE_GET = r"google_drive.*api_get"

summary_lines = []


def say(msg=""):
    print(scrub(msg), flush=True)


def summary(msg):
    summary_lines.append(msg)
    say(msg)


def write_summary():
    out = os.environ.get("GITHUB_STEP_SUMMARY")
    if out and summary_lines:
        with open(out, "a", encoding="utf-8") as fh:
            fh.write("\n".join(f"- {l}" for l in summary_lines) + "\n")


# ---------------------------------------------------------------- time / slot
def vienna_of_cron(sched, now_utc):
    """Vienna time of the cron line (UTC, single minute + hour) that started this run."""
    minute, hour = (int(x) for x in sched.split()[:2])
    t = now_utc.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if t - now_utc > dt.timedelta(hours=12):
        t -= dt.timedelta(days=1)
    if t - now_utc < dt.timedelta(hours=-12):
        t += dt.timedelta(days=1)
    return t.astimezone(VIE)


def decide_slot(args):
    if args.slot != "auto":
        return args.slot
    now = dt.datetime.now(dt.timezone.utc)
    sched = os.environ.get("SCHEDULE", "").strip()
    if sched:
        v = vienna_of_cron(sched, now)
        s = SLOT_TIMES.get((v.hour, v.minute))
        if s is None:
            say(f"Cron '{sched}' = {v:%H:%M} Wiener Zeit, nicht 13:57/17:57 (andere Sommer-/Winterzeit-Variante) → nichts zu tun.")
            sys.exit(0)
        return s
    return "1" if now.astimezone(VIE).hour < 16 else "2"


# ---------------------------------------------------------------- repo state
def git(*a, check=True):
    return subprocess.run(["git", *a], cwd=ROOT, check=check, capture_output=True, text=True)


def pull():
    r = git("pull", "--rebase", "-q", check=False)
    if r.returncode:
        say("git pull fehlgeschlagen: " + r.stderr.strip())


def norm(title):
    return re.sub(r"^\(long\)\s*", "", title.strip())


def log_entries():
    """[(date, key, title, url)] from log/uploads.md (formats '[1]: …' and the old 'short: …')."""
    out = []
    for line in LOG.read_text(encoding="utf-8").splitlines():
        m = re.match(r"- (\d{4}-\d\d-\d\d) (?:\[([\w-]+)\]|([\w-]+)):\s*(.*?) → (https://\S+)", line)
        if m:
            out.append((m.group(1), m.group(2) or m.group(3), m.group(4).strip(), m.group(5)))
    return out


def long_url_for(date):
    """URL of the long video of `date` (log line '[1]: (long) …' or '[long]')."""
    for d, key, title, url in log_entries():
        if d == date and (key == "long" or (key == "1" and title.startswith("(long)"))):
            return url
    return None


def pending(date, keys):
    items = []
    for j in sorted(PENDING.glob(f"{date}_*_*.json")):
        m = re.match(rf"{date}_(1|2|t1|t2|t3|t)_", j.name)
        if not m or m.group(1) not in keys:
            continue
        meta = json.loads(j.read_text(encoding="utf-8"))
        thumb = j.with_suffix(".jpg")
        items.append(dict(date=date, key=m.group(1), json=j, mp4=j.with_suffix(".mp4"), meta=meta,
                          long=bool(meta.get("long")), title=meta["title"].strip(),
                          thumb=thumb if thumb.exists() else None))
    items.sort(key=lambda f: ORDER[f["key"]])
    return items


def plan(slot, date):
    """→ (state 'ready'|'done'|'wait', files to upload, files already logged, reason)"""
    logged_titles = {norm(t) for _, _, t, _ in log_entries()}
    logged_keys = {k for d, k, _, _ in log_entries() if d == date}
    main = slot                                   # "1" or "2"
    keys = SLOT1_KEYS if slot == "1" else ("2",) + SLOT1_KEYS
    pend = pending(date, keys)
    new = [f for f in pend if norm(f["title"]) not in logged_titles]
    already = [f for f in pend if norm(f["title"]) in logged_titles]
    main_new = any(f["key"] == main for f in new)
    main_logged = main in logged_keys
    label = "Slot 1 (14:00)" if slot == "1" else "Slot 2 (18:00)"
    if main_new:
        return "ready", new, already, f"{label}: " + ", ".join(f["key"] for f in new)
    if main_logged:
        if new:
            return "ready", new, already, f"{label} ist schon im Log, Reste: " + ", ".join(f["key"] for f in new)
        return "done", [], already, f"{label} ist schon im Log"
    return "wait", new, already, f"{label}: {date}_{main}_* noch nicht in out/pending"


# ---------------------------------------------------------------- zapier steps
def find_id(obj):
    s = json.dumps(obj, ensure_ascii=False)
    for pat in (r"watch\?v=([\w-]{11})", r"youtu\.be/([\w-]{11})", r'"id"\s*:\s*"([\w-]{11})"'):
        m = re.search(pat, s)
        if m:
            return m.group(1)
    return None


async def check_channel(z):
    body = await z.api(z.find(T_YT_GET), "https://www.googleapis.com/youtube/v3/channels",
                       querystring=dict(part="id,snippet", mine="true"))
    items = body.get("items") or []
    ids = [i.get("id") for i in items]
    names = [i.get("snippet", {}).get("title", "?") for i in items]
    if ids != [CHANNEL_ID]:
        raise SystemExit(f"FEHLER: Die YouTube-Verbindung des Zapier-Servers gehört zum Kanal {names} {ids}, "
                         f"nicht zu \"Wait, That happened?\" ({CHANNEL_ID}). Abbruch, es wurde NICHTS hochgeladen.")
    say(f"  YouTube-Kanal der Verbindung: {names[0]} ({CHANNEL_ID}) ✓")


async def recent_uploads(z):
    """{title: video_id} of the channel's 25 newest uploads (to never upload twice)."""
    body = await z.api(z.find(T_YT_GET), "https://www.googleapis.com/youtube/v3/playlistItems",
                       querystring=dict(part="snippet", playlistId=UPLOADS_PLAYLIST, maxResults=25))
    return {norm(it["snippet"]["title"]): it["snippet"]["resourceId"]["videoId"] for it in body.get("items", [])}


async def youtube_upload(z, f, description, dry):
    meta = f["meta"]
    args = dict(title=f["title"], description=description, video=RAW + f["mp4"].name,
                privacy_status="public", tags=meta.get("tags") or [], made_for_kids=False,
                default_language="en", default_audio_language="en", category_id="23",
                notify_subscribers=True)
    name = z.find(T_UPLOAD)
    if dry:
        shown = dict(z.fit_args(name, args))
        shown["description"] = shown.get("description", "")[:120].replace("\n", " ⏎ ") + " …"
        say(f"   [dry-run] {name}({json.dumps(shown, ensure_ascii=False)})")
        return "DRYRUNID000"
    for attempt in (1, 2):
        try:
            res = await z.call(name, args)
            vid = find_id(res)
            if not vid:
                raise ZapierError("keine Video-ID in der Antwort: " + scrub(json.dumps(res))[:600])
            return vid
        except ZapierError as e:
            say(f"   YouTube-Upload Versuch {attempt} fehlgeschlagen: {e}")
            await asyncio.sleep(20)
            try:   # maybe it went through anyway – never upload twice
                vid = (await recent_uploads(z)).get(norm(f["title"]))
                if vid:
                    say("   … ist trotzdem auf YouTube angekommen: " + vid)
                    return vid
            except ZapierError as e2:
                say("   Prüfung auf dem Kanal fehlgeschlagen: " + str(e2))
                return None   # can't verify → do not retry blindly
    return None


async def set_thumbnail(z, vid, f, dry):
    tool = z.find(T_THUMB)
    args = dict(video_id=vid, thumbnail=RAW + f["thumb"].name)
    if dry:
        say(f"   [dry-run] {tool}({json.dumps(z.fit_args(tool, args), ensure_ascii=False)})")
        return "ok"
    try:
        await z.call(tool, args)
        return "Thumbnail ✅"
    except ZapierError as e:
        return "Thumbnail ❌ (" + str(e)[:160] + ")"


async def check_video(z, vid):
    """Verify privacy=public and no leftover {LONG_URL}; returns a short German status text."""
    try:
        body = await z.api(z.find(T_YT_GET), "https://www.googleapis.com/youtube/v3/videos",
                           querystring=dict(part="status,snippet", id=vid))
        it = (body.get("items") or [{}])[0]
        priv = it.get("status", {}).get("privacyStatus", "?")
        ch = it.get("snippet", {}).get("channelId", "?")
        desc = it.get("snippet", {}).get("description", "")
        ok = priv == "public" and ch == CHANNEL_ID and "{LONG_URL}" not in desc
        return (("✅" if ok else "⚠️") + f" Status {priv}" + ("" if ch == CHANNEL_ID else f", FALSCHER KANAL {ch}!")
                + ("" if "{LONG_URL}" not in desc else ", {LONG_URL} nicht ersetzt!"))
    except ZapierError as e:
        return "⚠️ Prüfung fehlgeschlagen: " + str(e)[:200]


def drive_name(f):
    return re.sub(r"\.mp4$", "", f["meta"].get("drive_name") or f["mp4"].stem)


async def drive_has(z, name):
    q = f"name contains '{name.replace(chr(92), chr(92) * 2).replace(chr(39), chr(92) + chr(39))}' and '{DRIVE_FOLDER}' in parents and trashed = false"
    body = await z.api(z.find(T_DRIVE_GET), "https://www.googleapis.com/drive/v3/files",
                       querystring=dict(q=q, fields="files(id,name)", pageSize=10))
    return bool(body.get("files"))


async def drive_archive(z, f, dry):
    name = drive_name(f)
    args = dict(file=RAW + f["mp4"].name, folder=DRIVE_FOLDER, new_name=name)
    tool = z.find(T_DRIVE)
    if dry:
        say(f"   [dry-run] {tool}({json.dumps(z.fit_args(tool, args), ensure_ascii=False)})")
        return True
    for attempt in (1, 2):
        try:
            await z.call(tool, args)
            return True
        except ZapierError as e:
            say(f"   Drive-Archiv Versuch {attempt} fehlgeschlagen: {e}")
            await asyncio.sleep(15)
            try:
                if await drive_has(z, name):
                    return True
            except ZapierError:
                pass
    return False


# ---------------------------------------------------------------- main
def commit_and_push(date, slot, removed, titles):
    if not removed and not titles:
        return
    for p in removed:
        git("rm", "-q", "--ignore-unmatch", str(p.relative_to(ROOT)))
    git("add", "log/uploads.md")
    msg = (f"Upload {date} slot {slot} (Action): " + "; ".join(titles))[:200] if titles else f"Upload {date} slot {slot} (Action): aufräumen"
    git("-c", "user.name=Wait That Happened Bot", "-c", "user.email=noreply@anthropic.com", "commit", "-q", "-m", msg)
    for _ in range(5):
        r = git("push", "-q", check=False)
        if r.returncode == 0:
            return
        say("push abgelehnt, hole Änderungen und versuche erneut …")
        git("pull", "--rebase", "-q", check=False)
        time.sleep(5)
    raise SystemExit("FEHLER: git push klappt nicht – Log/Pending bitte prüfen.")


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slot", choices=["auto", "1", "2"], default="auto")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-wait", action="store_true")
    ap.add_argument("--date", help="YYYY-MM-DD (default: heute in Wien)")
    args = ap.parse_args()
    dry = args.dry_run
    slot = decide_slot(args)
    date = args.date or dt.datetime.now(VIE).date().isoformat()
    say(f"Wait, That Happened? Upload – {date}, Slot {slot} ({'14:00' if slot == '1' else '18:00'} Wien)" + (" – DRY RUN" if dry else ""))

    async with Zapier(connections=CONNECTIONS) as z:
        say(f"tools/list: {len(z.tools)} Werkzeuge")
        for n in sorted(z.tools):
            say(f"  - {n}({', '.join(sorted(z.params(n)))})")
        for p in (T_UPLOAD, T_THUMB, T_DRIVE, T_YT_GET, T_DRIVE_GET):
            say(f"  verwendet für /{p}/: {z.find(p)}")
        await check_channel(z)          # wrong channel → abort before anything is uploaded

        # wait for production (every 10 min, max 45 min)
        waited = 0
        while True:
            if not dry:
                pull()
            state, files, already, why = plan(slot, date)
            say(f"Stand: {state} – {why}")
            if state != "wait" or dry or args.no_wait or waited >= WAIT_MAX_MIN:
                break
            step = min(WAIT_STEP_MIN, WAIT_MAX_MIN - waited)
            say(f"… warte {step} Min (bisher {waited} Min)")
            await asyncio.sleep(step * 60)
            waited += step

        removed, titles, failed = [], [], False
        # already in the log but files still pending: make sure they are archived, then clean up
        for f in already:
            say(f"• schon hochgeladen laut Log: {f['title']} → Drive prüfen und aufräumen")
            if dry:
                continue
            try:
                ok = await drive_has(z, drive_name(f)) or await drive_archive(z, f, dry)
            except ZapierError as e:
                say("   Drive-Prüfung fehlgeschlagen: " + str(e))
                ok = False
            if ok:
                removed += [p for p in (f["json"], f["mp4"], f["thumb"]) if p]
            else:
                failed = True

        if state == "wait":
            if dry:
                say("[dry-run] Für diesen Slot liegt noch nichts bereit.")
            else:
                summary(f"❌ {date} Slot {slot}: nach {waited} Min Warten liegt der {'Slot-1-Upload' if slot == '1' else 'Slot-2-Short'} "
                        f"nicht bereit ({why}). Produktion fehlgeschlagen?")
                failed = True
                if files:
                    say("Lade trotzdem hoch, was schon bereit ist: " + ", ".join(f["key"] for f in files))
        elif state == "done":
            say("Nichts zu tun.")

        online = await recent_uploads(z) if files else {}
        long_failed = False
        for f in files:
            say(f"• {f['json'].name} ({'langes Video' if f['long'] else 'Short'}, {f['key']}): {f['title']}")
            if not f["mp4"].exists():
                summary(f"❌ Datei fehlt: {f['mp4'].name}")
                failed = True
                long_failed |= f["long"]
                continue
            desc = f["meta"].get("description", "")
            if "{LONG_URL}" in desc:
                src = (f["meta"].get("teaser_for") or "")[:10] or date
                url_long = long_url_for(src)
                if dry and not url_long and any(g["long"] for g in files):
                    url_long = "https://www.youtube.com/watch?v=DRYRUNID000"
                if long_failed or not url_long:
                    summary(f"❌ {f['title']}: langes Video vom {src} nicht online → Teaser bleibt in out/pending")
                    failed = True
                    continue
                desc = desc.replace("{LONG_URL}", url_long)
            if norm(f["title"]) in online:            # on the channel but not in the log → never twice
                vid = online[norm(f["title"])]
                say("   ist schon auf dem Kanal: " + vid)
            else:
                vid = await youtube_upload(z, f, desc, dry)
            if not vid:
                summary(f"❌ YouTube-Upload fehlgeschlagen: {f['title']} (bleibt in out/pending)")
                failed = True
                if f["long"]:
                    long_failed = True
                    summary("❌ Langes Video gescheitert → seine Teaser werden NICHT hochgeladen.")
                continue
            url = f"https://www.youtube.com/watch?v={vid}"
            extra = ""
            if f["long"] and f["thumb"]:
                extra = " – " + await set_thumbnail(z, vid, f, dry)
            if dry:
                await drive_archive(z, f, dry)
                continue
            with LOG.open("a", encoding="utf-8") as fh:
                fh.write(f"- {f['date']} [{f['key']}]: {'(long) ' if f['long'] else ''}{f['title']} → {url}\n")
            titles.append(norm(f["title"]))
            archived = await drive_archive(z, f, dry)
            check = await check_video(z, vid)
            summary(f"✅ {f['key']}: [{f['title']}]({url}) – {check}{extra}" + ("" if archived else " – ❌ Drive-Archiv fehlt"))
            if archived:
                removed += [p for p in (f["json"], f["mp4"], f["thumb"]) if p]
            else:
                failed = True

        if not dry:
            commit_and_push(date, slot, removed, titles)
            if titles:
                summary(f"Drive-Ordner: {DRIVE_LINK}")
            if any(f["key"] in ("t1", "t2", "t", "t3") and norm(f["title"]) in titles for f in files):
                summary("👉 Tipp: In YouTube Studio kannst du bei den Teasern das lange Video als „Ähnliches Video“ einstellen.")
        write_summary()
        if failed:
            sys.exit(1)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        raise
    except SystemExit as e:
        if isinstance(e.code, str):
            summary(e.code)
            write_summary()
        raise
    except BaseException as e:  # noqa: BLE001 – never let a traceback print the secret address
        print("FEHLER:", scrub(e if isinstance(e, ZapierError) else repr(e))[:3000], file=sys.stderr)
        sys.exit(1)

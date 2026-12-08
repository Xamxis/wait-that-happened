#!/usr/bin/env python3
"""Update the Google Sheet "Wait That Happened Statistiken" without Claude (GitHub Actions → Zapier MCP).

Same logic and cells as the former scheduled task
"Wait, That Happened? – Statistik-Update Tabelle inkl. Monetarisierung Stufe 1":
sheets Kanal (A1:B17), Videos (A2:O…), one appended row in Verlauf, and Monetarisierung (A1:I…).
Only values, never formats, charts, sheets or the Dashboard.
Runs every 2nd day at 0:00 Europe/Vienna (checked here; GitHub cron is UTC).

  python3 tools/stats.py               # scheduled: checks 0:00 Vienna + every-2nd-day
  python3 tools/stats.py --force       # run now
  python3 tools/stats.py --dry-run     # read everything, print, write nothing
"""
import argparse
import asyncio
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zapmcp import Zapier, ZapierError, scrub  # noqa: E402

VIE = ZoneInfo("Europe/Vienna")
# Zapier connections (only used when the server offers the generic execute_zapier_* tools)
CONNECTIONS = {"youtube": "02a44fbb-3532-8aab-8e96-4388fc841529",   # YouTube "Wait, That happened?"
               "drive": "023541ec-96a4-8486-a264-17a674fdf589"}     # Google Drive xamxis12
SHEET = "10oIofX4ZTTWvlzOXd5a4mTpYBmkvr26PY_2DBSw6rvU"
SHEETS = f"https://sheets.googleapis.com/v4/spreadsheets/{SHEET}"
YT = "https://www.googleapis.com/youtube/v3/"
REP = "https://youtubeanalytics.googleapis.com/v2/reports"
CHANNEL_ID = "UCCK1aprn_EqnQ6tDG8QdjNA"
UPLOADS = "UUCK1aprn_EqnQ6tDG8QdjNA"
START = "2026-12-01"
HINT = ("Spalten mit * im Blatt Videos kommen aus YouTube Analytics (2–3 Tage verzögert, "
        "leer = noch keine Daten). Update alle 2 Tage um 0:00.")
STATUS_DE = {"public": "öffentlich", "unlisted": "nicht gelistet", "private": "privat"}
SOURCES = [("Shorts-Feed", "SHORTS"), ("YouTube-Suche", "YT_SEARCH"), ("Kanalseite", "YT_CHANNEL"),
           ("Vorgeschlagene Videos", "RELATED_VIDEO"), ("Abo-Feed / Startseite Abos", "SUBSCRIBER"),
           ("Andere YouTube-Seiten", "YT_OTHER_PAGE"), ("Externe Links", "EXT_URL")]


def is_run_day(d):
    """Every second day (by day number), so the rhythm never breaks at month/year ends."""
    return d.toordinal() % 2 == 1          # 2026-12-09 = run day


def scheduled_ok():
    sched = os.environ.get("SCHEDULE", "").strip()
    now = dt.datetime.now(dt.timezone.utc)
    if sched:   # the cron line that started us (UTC, one minute + one hour) – which DST variant is it?
        minute, hour = (int(x) for x in sched.split()[:2])
        t = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
        if t - now > dt.timedelta(hours=12):
            t -= dt.timedelta(days=1)
        if t - now < dt.timedelta(hours=-12):
            t += dt.timedelta(days=1)
        v = t.astimezone(VIE)
        if (v.hour, v.minute) != (0, 0):
            print(f"Cron '{sched}' = {v:%H:%M} Wien, nicht 0:00 (andere Sommer-/Winterzeit-Variante) → nichts zu tun.")
            return False
    else:
        v = now.astimezone(VIE)
    if not is_run_day(v.date()):
        print(f"{v.date()} ist kein Statistik-Tag (alle 2 Tage) → nichts zu tun.")
        return False
    return True


def iso_seconds(d):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    if not m:
        return 0
    dd, h, mi, s = (int(x or 0) for x in m.groups())
    return dd * 86400 + h * 3600 + mi * 60 + s


def vie_str(t):
    return t.astimezone(VIE).strftime("%d.%m.%Y %H:%M")


def num(x):
    try:
        f = float(x)
        return int(f) if f == int(f) else f
    except (TypeError, ValueError):
        return ""


def rows_by_name(r):
    heads = [h["name"] for h in (r or {}).get("columnHeaders", [])]
    return [dict(zip(heads, row)) for row in (r or {}).get("rows", []) or []]


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if not (a.force or a.dry_run) and not scheduled_ok():
        return
    now = dt.datetime.now(dt.timezone.utc)
    today_d = now.astimezone(VIE).date()
    today = today_d.isoformat()

    async with Zapier(connections=CONNECTIONS) as z:
        yt_get = z.find(r"youtube.*api_get")
        drv_get = z.find(r"google_drive.*api_get")
        drv_mut = z.find(r"google_drive.*mutating")
        print(f"tools/list: {len(z.tools)} Werkzeuge; verwendet: {yt_get}, {drv_get}, {drv_mut}")

        async def analytics(**q):
            try:
                return await z.api(yt_get, REP, querystring=dict(ids="channel==MINE", **q))
            except ZapierError as e:
                print("Analytics fehlgeschlagen (Felder bleiben leer):", str(e)[:300])
                return None

        # 1. channel (and check that the connection really is "Wait, That happened?")
        chb = await z.api(yt_get, YT + "channels", querystring=dict(part="id,statistics", mine="true"))
        items = chb.get("items") or []
        if [i.get("id") for i in items] != [CHANNEL_ID]:
            raise SystemExit(f"FEHLER: Die YouTube-Verbindung gehört nicht zum Kanal {CHANNEL_ID} "
                             f"({[i.get('id') for i in items]}). Abbruch, nichts geschrieben.")
        ch = items[0]["statistics"]
        # 2. all video ids
        ids, token = [], None
        while True:
            q = dict(part="contentDetails", playlistId=UPLOADS, maxResults=50)
            if token:
                q["pageToken"] = token
            body = await z.api(yt_get, YT + "playlistItems", querystring=q)
            ids += [i["contentDetails"]["videoId"] for i in body.get("items", [])]
            token = body.get("nextPageToken")
            if not token:
                break
        # 3. video details
        vids = []
        for k in range(0, len(ids), 50):
            body = await z.api(yt_get, YT + "videos", querystring=dict(
                part="snippet,statistics,contentDetails,status", id=",".join(ids[k:k + 50]), maxResults=50))
            vids += body.get("items", [])
        # 4. analytics per video + channel totals (failures → empty cells)
        per = await analytics(startDate=START, endDate=today, dimensions="video", maxResults=200, sort="-views",
                              metrics="views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained")
        tot = await analytics(startDate=START, endDate=today,
                              metrics="views,estimatedMinutesWatched,averageViewDuration,likes,comments,shares,subscribersGained,subscribersLost")
        # 6a–6c. monetisation queries
        lng = await analytics(startDate=(today_d - dt.timedelta(days=365)).isoformat(), endDate=today,
                              metrics="views,estimatedMinutesWatched", filters="creatorContentType==videoOnDemand")
        days = await analytics(startDate=START, endDate=today, metrics="views", dimensions="day", sort="day")
        trf = await analytics(startDate=START, endDate=today, metrics="views,estimatedMinutesWatched",
                              dimensions="insightTrafficSourceType")

        an = {r["video"]: r for r in rows_by_name(per)}
        tt = (rows_by_name(tot) or [{}])[0]

        # 5. build values
        vids.sort(key=lambda v: v["snippet"]["publishedAt"], reverse=True)
        vrows, mrows, likes, comments = [], [], 0, 0
        shorts90, uploads90 = 0, 0
        cutoff = now - dt.timedelta(days=90)
        for v in vids:
            st, sec = v.get("statistics", {}), iso_seconds(v["contentDetails"].get("duration"))
            pub = dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))
            typ = "Short" if sec <= 180 else "Doku"
            priv = v["status"]["privacyStatus"]
            views = int(st.get("viewCount", 0))
            r = an.get(v["id"])
            likes += int(st.get("likeCount", 0))
            comments += int(st.get("commentCount", 0))
            if pub >= cutoff:
                if typ == "Short":
                    shorts90 += views
                if priv == "public":
                    uploads90 += 1
            vrows.append([
                v["id"], v["snippet"]["title"], typ, vie_str(pub),
                f"{sec // 60}:{sec % 60:02d}", STATUS_DE.get(priv, priv),
                views, int(st.get("likeCount", 0)), int(st.get("commentCount", 0)),
                num(r["estimatedMinutesWatched"]) if r else "", num(r["averageViewDuration"]) if r else "",
                round(float(r["averageViewPercentage"]), 1) if r else "", num(r["shares"]) if r else "",
                num(r["subscribersGained"]) if r else "", f"https://youtu.be/{v['id']}"])
            if r:
                aviews = float(r.get("views") or 0)
                per1000 = round(float(r["subscribersGained"]) / aviews * 1000, 2) if aviews else ""
                mrows.append([v["id"], v["snippet"]["title"], typ, views, num(r["estimatedMinutesWatched"]),
                              num(r["averageViewDuration"]), round(float(r["averageViewPercentage"]), 1),
                              num(r["subscribersGained"]), per1000])
            else:
                mrows.append([v["id"], v["snippet"]["title"], typ, views, "", "", "", "", ""])
        stamp = vie_str(now)
        subs = int(ch.get("subscriberCount", 0))
        kanal = [
            ["Kennzahl", "Wert"],
            ["Zuletzt aktualisiert", stamp],
            ["Kanal", "Wait, That happened? (@waitthathappened-b3j)"],
            ["Abonnenten", subs],
            ["Aufrufe gesamt", int(ch.get("viewCount", 0))],
            ["Videos gesamt", len(ids)],
            ["Likes gesamt (Summe Videos)", likes],
            ["Kommentare gesamt (Summe Videos)", comments],
            ["", ""],
            ["Analytics (YouTube Studio, 2–3 Tage Verzögerung)", ""],
            ["Wiedergabezeit gesamt (Min)", num(tt.get("estimatedMinutesWatched"))],
            ["Ø Wiedergabedauer (s)", num(tt.get("averageViewDuration"))],
            ["Geteilt", num(tt.get("shares"))],
            ["Abos gewonnen", num(tt.get("subscribersGained"))],
            ["Abos verloren", num(tt.get("subscribersLost"))],
            ["", ""],
            ["Hinweis", HINT],
        ]
        verlauf = [stamp, subs, kanal[4][1], len(ids), likes, comments]

        # Monetarisierung (first tier: 500 subs + 3 uploads/90 d + 3,000 h long OR 3M Shorts views/90 d)
        lrow = (rows_by_name(lng) or [None])[0] if lng is not None else None
        hours = round(float(lrow.get("estimatedMinutesWatched") or 0) / 60, 1) if lrow else (0.0 if lng is not None else "")
        drows = rows_by_name(days)
        last_day = dt.date.fromisoformat(drows[-1]["day"]).strftime("%d.%m.%Y") if drows else ""
        W = 9

        def row(*cells):
            return list(cells) + [""] * (W - len(cells))

        mon = [
            row("Monetarisierung: Fortschritt zum YouTube-Partnerprogramm"),
            row("Zuletzt aktualisiert", stamp),
            row("Analytics-Daten bis", last_day),
            row(),
            row("Weg", "Kennzahl", "Aktuell", "Ziel", "Fortschritt (%)", "Hinweis"),
            row("Weg 1: lange Videos", "Wiedergabezeit lange Videos, letzte 365 Tage (Std)", hours, 3000,
                round(hours / 3000 * 100, 2) if hours != "" else "",
                "Nur lange Videos zählen, Shorts nicht. Quelle: Analytics (1–3 Tage verzögert)."),
            row("Beide Wege (Pflicht)", "Abonnenten", subs, 500, round(min(100, subs / 500 * 100), 2), "Live-Wert"),
            row("Weg 2: Shorts", "Shorts-Aufrufe letzte 90 Tage", shorts90, 3000000, round(shorts90 / 3000000 * 100, 4),
                "Summe der öffentlichen Aufrufzahlen aller Shorts der letzten 90 Tage (Näherung, YouTube Studio zählt evtl. leicht anders)."),
            row("Beide Wege (Pflicht)", "Öffentliche Uploads letzte 90 Tage", uploads90, 3,
                round(min(100, uploads90 / 3 * 100), 2), "Shorts und lange Videos zählen. Fortschritt max. 100 %."),
            row("Woher die Zuschauer kommen (Analytics, seit 01.12.2026)"),
            row("Quelle", "Aufrufe", "Anteil (%)", "Wiedergabezeit (Min)"),
        ]
        if trf is not None:
            src = {r["insightTrafficSourceType"]: r for r in rows_by_name(trf)}
            known = {k for _, k in SOURCES}
            total = sum(float(r.get("views") or 0) for r in src.values())
            lines = [(label, float(src.get(k, {}).get("views") or 0), float(src.get(k, {}).get("estimatedMinutesWatched") or 0))
                     for label, k in SOURCES]
            lines.append(("Direkt / Sonstige",
                          sum(float(r.get("views") or 0) for k, r in src.items() if k not in known),
                          sum(float(r.get("estimatedMinutesWatched") or 0) for k, r in src.items() if k not in known)))
            for label, vv, mm in lines:
                mon.append(row(label, num(vv), round(vv / total * 100, 1) if total else 0, num(mm)))
        else:
            for label in [l for l, _ in SOURCES] + ["Direkt / Sonstige"]:
                mon.append(row(label, "", "", ""))
        mon += [row(), row("Pro Video (Analytics, 1–3 Tage verzögert)"),
                row("Video-ID", "Titel", "Typ", "Aufrufe", "Wiedergabezeit (Min)*", "Ø Wiedergabedauer (s)*",
                    "Ø angesehen (%)*", "Abos gewonnen*", "Abos pro 1.000 Aufrufe*")]
        mon += mrows

        top = max(vrows, key=lambda r: r[6]) if vrows else None
        print(f"Abonnenten {subs}, Aufrufe {kanal[4][1]}, Videos {len(ids)}, Likes {likes}, Kommentare {comments}")
        if top:
            print(f"Top-Video: {top[1]} ({top[6]} Aufrufe)")
        print(f"Wiedergabezeit lange Videos {hours} Std, Shorts-Aufrufe 90 Tage {shorts90}, Uploads 90 Tage {uploads90}")
        if a.dry_run:
            print("[dry-run] Kanal:", json.dumps(kanal, ensure_ascii=False))
            print("[dry-run] Videos: %d Zeilen, erste: %s" % (len(vrows), json.dumps(vrows[:1], ensure_ascii=False)))
            print("[dry-run] Verlauf-Zeile:", verlauf)
            print("[dry-run] Monetarisierung Z1–Z19:", json.dumps(mon[:19], ensure_ascii=False))
            return

        col = await z.api(drv_get, f"{SHEETS}/values/Verlauf!A:A")
        n = len(col.get("values", [])) + 1
        await z.api(drv_mut, f"{SHEETS}/values:batchClear", method="POST",
                    body={"ranges": ["Kanal!A1:B30", "Videos!A2:O1000"]})
        await z.api(drv_mut, f"{SHEETS}/values:batchUpdate", method="POST", body={
            "valueInputOption": "RAW",
            "data": [{"range": "Kanal!A1", "values": kanal}, {"range": "Videos!A2", "values": vrows or [[""]]}]})
        await z.api(drv_mut, f"{SHEETS}/values:batchUpdate", method="POST", body={
            "valueInputOption": "USER_ENTERED", "data": [{"range": f"Verlauf!A{n}", "values": [verlauf]}]})
        await z.api(drv_mut, f"{SHEETS}/values:batchClear", method="POST", body={"ranges": ["Monetarisierung!A1:I1000"]})
        await z.api(drv_mut, f"{SHEETS}/values:batchUpdate", method="POST", body={
            "valueInputOption": "RAW", "data": [{"range": "Monetarisierung!A1", "values": mon}]})
        print(f"Tabelle aktualisiert ({stamp}), Verlauf-Zeile {n}.")
        out = os.environ.get("GITHUB_STEP_SUMMARY")
        if out:
            with open(out, "a", encoding="utf-8") as fh:
                fh.write(f"- Statistik {stamp}: {subs} Abonnenten, {kanal[4][1]} Aufrufe, {len(ids)} Videos"
                         + (f", Top: {top[1]} ({top[6]})" if top else "")
                         + f", lange Videos {hours} Std, Shorts-Aufrufe 90 Tage {shorts90}\n")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (SystemExit, KeyboardInterrupt):
        raise
    except BaseException as e:  # noqa: BLE001 – never let a traceback print the secret address
        print("FEHLER:", scrub(e if isinstance(e, ZapierError) else repr(e))[:3000], file=sys.stderr)
        sys.exit(1)

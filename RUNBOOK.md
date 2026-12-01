# Wait, That Happened? – Runbook for scheduled runs

Channel: **Wait, That Happened?** (YouTube, English, cartoon Shorts about funny true stories and mishaps).
All times are Europe/Vienna. Every run is a fresh session: follow this file step by step.
Two runs per day: **P. Production ~10:30** (story → video → hand-off) and **U. Upload 12:00** (YouTube + Drive archive).

## Hard rules (never break)
1. **True stories only.** Every number, date, name and quote must be confirmed by **at least two independent, reputable sources** (WebSearch/WebFetch, read the pages). If sources disagree, say "about"/"~" or drop the detail. If a key part of the story is disputed (e.g. someone denies a quote), say whose account it is ("according to …").
2. **Funny, never cruel.** Mishaps, blunders, rejected ideas, overconfident experts, absurd coincidences, business fails, sports/tech/history/science oddities. **No** deaths, injuries, crime victims, disasters, war, tragedies, children, private persons, or punching down. Public figures and companies only, and only for what they publicly did or said.
3. **Never mention AI, artificial voices, generators, Claude, "automated" or similar** in titles, descriptions, tags or on-screen text.
4. **Own look only:** use the channel's own characters, palette and sets in `pipeline/scene/`. Never copy assets, characters, layouts or style of other channels. No real logos: company names may appear as plain text on signs/cards only.
5. All uploads **public**, English only, one Short per day.
6. Do not repeat a story already in `log/topics.md`.

## Story format (mandatory arc, 55–80 s, ~160–220 spoken words)
| part | what | beat `part` |
|---|---|---|
| Hook | 1–2 sentences, the absurd outcome **with the reason held back** ("…and why he laughed is the best part"). First sentence ≤ 12 words, no greeting/intro/channel name. | `hook` |
| Setup | who, where, **one number** (year, price, count) | `setup` (1–2 beats) |
| Mock | someone laughs at / dismisses / mocks the idea or person (sourced!) | `mock` |
| 3× escalation | three beats, each bigger than the last (`level` 1, 2, 3) | `esc1`, `esc2`, `esc3` |
| "You see," | the explanation; the narration of this beat **starts with "You see,"** | `yousee` |
| Payoff | the final fact that hits the mocker. **No moral, no lesson, no "follow" line.** End right on the punchline. | `payoff` |
Short sentences, energetic tone, every beat adds a new fact. Numbers in narration are written as words; captions show digits via `caps`.

## 0. Setup (every run)
```sh
# if /home/claude/wait-that-happened is missing: add_repo (owner Xamxis, repo wait-that-happened, access push), clone it there
cd /home/claude/wait-that-happened && git pull -q
sh pipeline/setup.sh        # Kokoro model (~350 MB) + deps, ~1 min. Playwright/Chromium are pre-installed.
```
Voice settings live in `pipeline/voice.py` (VOICE `am_puck:0.55+am_fenrir:0.45`, SPEED 0.95 – Timon wants it calmer than the 1.12 test, do not speed up). Do not change them in a run.
Git commits: `git -c user.name="Wait That Happened Bot" -c user.email="noreply@anthropic.com" commit ...`, push with `git -c push.negotiate=true push`.

## P. Production run (daily ~10:30)
1. **Pick a story** (5–10 searches): a true, funny story that fits the arc above and the hard rules. Good sources of ideas: famous rejections, failed predictions, business blunders, record mishaps, sports/tech/science oddities, history surprises. Prefer stories people know the outcome of but not the backstory. Check `log/topics.md` for repeats.
2. **Verify** every fact with 2 sources (read the pages, not only snippets). Note the outlet names for the description.
3. **Write** `/home/claude/jobs/<DATE>/story.json` modeled on `pipeline/example_story.json`:
   - `cast`: 1–4 characters, each `{skin, hair, hairStyle (swoop|spiky|slick|curly|bald|long), shirt, pants, jacket?, tie?, glasses?, beard?, mustache?, build (slim|round)?}`. Use channel palette colors (`#6b4de6` grape, `#2fd6a3` mint, `#ff8a3d` tangerine, `#ffd23f` lemon, `#ff4f7b` berry, `#3a3356` slate) and vary looks between stories. Cartoon caricatures, no attempt at real likeness.
   - beats: `part`, `set` (`boardroom` | `store` {sign, poster} | `startup` {sign} | `street` {sign, window, night} | `living` {screen}), `shot` (`wide`|`mid`|`close:<id>`|`low`|`high`), optional `cuts` `[[word, shot]]`, `focus` (x), `fx` `shake`, `level` (1–3 on escalations), `cast` `[{id, x (-2..2), pose, then:[pose, word, …], face (1/-1), speak}]`, `card` `{big, sub, at (word), color}` and `say` (narration).
   - poses: `idle talk pitch point laugh smug shock sad cheer think facepalm nervous`. The mocker gets `laugh`/`smug` in `mock`, and `sad`/`facepalm`/`shock` in the payoff.
   - `caps`: `[spoken phrase, caption]` pairs so captions show digits (`["fifty million dollars", "$50 MILLION"]`); `highlight`: key words shown in yellow.
   - Signs/cards: plain text only, no logos. Keep `card.big` ≤ ~14 chars, `sub` ≤ ~30.
4. **Render:** `WORK=/home/claude/jobs/<DATE> sh pipeline/make.sh` (~8–10 min). Prints the duration: it must be **55–80 s**; otherwise add/trim narration and rebuild.
   Quick look before the full render: `WORK=<job> python3 pipeline/tts.py && WORK=<job> node pipeline/render.js --preview 1,10,20,30,40,50` → look at `prev_*.jpg` (Read tool). Check: card/sign text not cut off, characters visible, captions readable.
   After the render, check 4–5 frames of `final.mp4` (`ffmpeg -ss <t> -i final.mp4 -frames:v 1 f.png`).
5. **Hand-off** (section H). 6. Append `- <DATE>: <one-line story> (<main numbers>)` to `log/topics.md`, commit + push.
   If production fails, report in one short German sentence (what failed) and do not hand off a broken video.

## H. Hand-off format
Copy to `out/pending/`:
- `<DATE>_<slug>.mp4` (= `final.mp4`)
- `<DATE>_<slug>.json`:
```json
{"title": "... #shorts", "description": "...\n\nSources: ...\n\n💬 ...? Tell us in the comments.\n\n#Tag #Tag #shorts",
 "tags": ["...", "..."], "drive_name": "<DATE> - <Title without #shorts>"}
```
Metadata rules (same scheme as Deep Record):
- **Title** ≤ 60 chars, curiosity question or most surprising fact, the main search keyword (company, person, thing) within the first 40 chars, ends with `#shorts`. No clickbait lies.
- **Description:** 2–3 sentences, then `Sources: <outlet names>`, then `💬 <one concrete question>? Tell us in the comments.`, then 3–5 hashtags incl. the main keyword and `#shorts`.
- **Tags:** 5–10 (names, topic, `funny true story`, `shorts`).
Commit + push, then verify: `curl -sI https://raw.githubusercontent.com/Xamxis/wait-that-happened/main/out/pending/<file> | head -1` → 200.

## U. Upload run (daily 12:00)
1. `git pull`. Upload every `.json` in `out/pending/` that is not yet in `log/uploads.md`. If none: report in one short German sentence that today's Short is missing (production failed), then stop.
2. For each (Zapier MCP; always `inspect_zapier_actions` first, and use **exactly** the connections below):
   - **YouTube** – connection_id `02a44fbb-3532-8aab-8e96-4388fc841529` ("YouTube #2" = channel "Wait, That happened?", UCCK1aprn_EqnQ6tDG8QdjNA, NEW Gmail). **Always pass this connection_id** – the default YouTube connection is Deep Record. `youtube_upload_video`: title, description, `video` = raw URL of the mp4, `privacy_status` "public", tags, `made_for_kids` "false", `default_language` "en", `default_audio_language` "en", `category_id` "23" (Comedy), `notify_subscribers` "true".
   - **Drive archive** – connection_id `023541ec-96a4-8486-a264-17a674fdf589` (xamxis12@…, the OLD Gmail account). `google_drive_upload_file`: `file` = raw URL, `folder` = `1smwZy1LIEDvcnF1clv1NB-Ga3AdFqWts` (folder "Wait That Happened Videos"), `new_name` = `drive_name` (without ".mp4").
   - Never use any other YouTube or Drive connection (e.g. Deep Record's). If the named connection is missing or fails twice, keep the files in pending and report.
3. Append `- <DATE>: <title> → <youtube url>` to `log/uploads.md`, `git rm` the uploaded files from `out/pending/`, commit + push.
4. Send the user a short German message: what went online + YouTube link + Drive folder link https://drive.google.com/drive/folders/1smwZy1LIEDvcnF1clv1NB-Ga3AdFqWts

# Wait, That Happened? – Runbook for scheduled runs

Channel: **Wait, That Happened?** (YouTube, English, cartoon Shorts about funny true stories and mishaps).
All times are Europe/Vienna. Every run is a fresh session: follow this file step by step.
**Two Shorts per day** (decision Timon 2026-12-01): slot 1 goes online at **14:00**, slot 2 at **18:00**.
Each slot has its own **P. Production run** (slot 1 ~12:25, slot 2 ~16:25: story → video → hand-off) and its own **U. Upload run** (slot 1 ~13:57, slot 2 ~17:57: YouTube + Drive archive). **S. Statistics run** updates the Drive sheet at 14:20 and 18:20.

## Hard rules (never break)
1. **True stories only.** Every number, date, name and quote must be confirmed by **at least two independent, reputable sources** (WebSearch/WebFetch, read the pages). If sources disagree, say "about"/"~" or drop the detail. If a key part of the story is disputed (e.g. someone denies a quote), say whose account it is ("according to …").
2. **Funny, never cruel.** Mishaps, blunders, rejected ideas, overconfident experts, absurd coincidences, business fails, sports/tech/history/science oddities. **No** deaths, injuries, crime victims, disasters, war, tragedies, children, private persons, or punching down. Public figures and companies only, and only for what they publicly did or said.
3. **Never mention AI, artificial voices, generators, Claude, "automated" or similar** in titles, descriptions, tags or on-screen text.
4. **Own look only:** use the channel's own characters, palette, locations and props in `pipeline/cine/` (the 3D style). Do not copy other channels' assets, characters or layouts. Our general approach (2D cartoon characters in detailed 3D worlds) is fine. Never copy assets, characters, layouts or style of other channels. No real logos: company names may appear as plain text on signs/cards only.
5. All uploads **public**, English only, two Shorts per day (14:00 and 18:00). **Wednesday and Sunday:** the 14:00 slot is a ~10-minute landscape video (section L) **plus teaser Shorts 1 and 2 for it** (also 14:00) instead of the normal Short; 18:00 stays a normal Short. **Thursday and Monday:** 14:00 = the normal slot-1 Short **plus teaser 3** of the previous day's long video; 18:00 normal (Timon 2026-12-03: 3 teasers per long video).
6. Do not repeat a story already in `log/topics.md`.
7. **Audience: kids from about 10 AND adults** (Timon 2026-12-03). Pick topics that are fun and exciting for kids (toys, games, food, animals, sports, inventions, famous brands kids know, space, records, funny flops), told so a 10-year-old understands everything: short simple sentences, explain every hard word or number in plain terms ("that's more than all the people in Germany"). Still witty enough for adults. No business jargon without an explanation.
8. **New look = 3D style "cine"** (Timon 2026-12-03, approved): every Short and long video is rendered with `"style": "cine"` (see `pipeline/cine/README.md`). If a story needs clothing, props, vehicles or a location that do not exist yet, **build them** in `pipeline/cine/` (kit.js / locs.js / toon.js), check them in a preview and commit them. Only if that is really necessary may a video be late.

## Story format (arc + LENGTH ROTATION + outro)
**Length rotation (Timon 2026-12-02: not always > 1 minute, test shorter ones).** Day of month (Vienna) decides:
| slot | odd day | even day |
|---|---|---|
| slot 1 (14:00) | **short** 20–35 s (~45–80 words) | **medium** 35–50 s (~80–115 words) |
| slot 2 (18:00) | **medium** 35–50 s | **long** 50–70 s (~115–165 words) |
| Wed/Sun slot 1 | 10-min video + **teasers 1+2** 30–45 s (section L) | same |
| Thu/Mon slot 1 | normal Short (rotation above) + **teaser 3** from yesterday's long run | same |
Word counts are spoken words (the Shorts outro is silent, see below). The voice runs ~2.5–2.9 words/s.
Keep the rotation running unchanged until **2026-12-19**, then compare average % viewed and views per length class (Timon 2026-12-05: Claude decides; ~2 weeks of data first). Put `"length": "short|medium|long|teaser"` into the hand-off JSON.

Arc (parts = beat `part`):
| part | what | short | medium | long |
|---|---|---|---|---|
| `hook` | **see "Retention rules" below**: ≤ 10 words (~3 s), the most absurd image/number first, reason held back, no greeting, no filler | ✓ | ✓ | ✓ |
| `setup` | who, where, one number | (merge into hook) | 1 beat | 1–2 beats |
| `mock` | someone laughs at / dismisses it (sourced!) | ✓ | ✓ | ✓ |
| `esc1..3` | escalations, each bigger (`level` 1–3) | 1–2 | 2–3 | 3 |
| `yousee` | explanation, narration starts with "You see," | optional | short | ✓ |
| `payoff` | final fact that hits the mocker, no moral | ✓ | ✓ | ✓ |
| `outro` | **Shorts: SILENT outro** (2026-12-05, retention data): `"say": ""` – no spoken follow line. Cast reacts (mocker `cry`/`facepalm`/`fall`, others `wave`). The renderer shows a "FOLLOW FOR MORE TRUE STORIES" pill over the last ~2 s of the payoff (optional story field `"follow": "..."`, ≤ 30 chars), then the end card pops at once and holds ~1 s while the music fades – a soft ending, no hard cut. Optional `"endcard": "..."` (default NEW TRUE STORY TOMORROW). Long videos keep a spoken outro line. | ✓ | ✓ | ✓ |
Short sentences, energetic tone, every beat adds a new fact. Numbers in narration are written as words; captions show digits via `caps`.

### Retention rules (analysis 2026-12-05, approved by Timon)
Our data: every Short stopped at ~1,200–1,600 views (= YouTube's first test audience). In the first 10 % we kept only 39–52 % as many viewers as comparable Shorts (~45 % swiped away), from the middle on we were ABOVE average. The stories work, the start does not. Teaser endings "linked below" lost ~30 % of viewers in the last 10 %. Goal: > 75 % still watching after 3 s, average % viewed > 70 %.
1. **Hook = first 3 seconds.** First sentence ≤ 10 words, starts with the absurd outcome or the biggest number ("This famous toy once needed a real potato."). **Never** filler like "And the reason why is the best part", never date/place first, no greeting.
2. **Frame 0 must already show it:** the hook beat has a `card` with `"at": 0` (big = the shocking fact/number, ≤ 14 chars), the main character is already acting (pose/emo/prop that shows the hook, e.g. holding the potato, laughing at the phone), camera already moving. No empty or calm opening shot.
3. **Second beat keeps the tension:** start with action or the conflict, not with "In 1962, London…". Put the date into the middle of the sentence or onto a card.
4. **Something changes every ~3 s:** a `cams` re-framing, a pose change (`then`), a card or a walk-in – never more than 3 s with the same picture. Each beat ≤ ~6 s of narration.
5. **Re-hook in the middle** (medium/long): one short line that opens a new question, e.g. "But it gets worse." / "And then it got weird." / "Here's the crazy part:".
6. **End on the punchline, loop-friendly:** the payoff is the last spoken sentence and calls back to the hook's words or picture (so a replay feels natural). No moral, no "thanks for watching", no spoken follow/like/subscribe request.
7. **Kid-proof:** a 10-year-old must understand the hook without any context (rule 7).


## Acting (Timon 2026-12-02: characters must ACT the story like in good cartoon-story Shorts, not just sway)
**3D style:** the full beat format (locations, `at: [x, z]` positions, `enter`/`move` paths, `cam` shots with moves and focus, `cams` re-framings, `vehicles`, 24 `emo` expressions, extra poses like `shrug clap cross hips thumbs scared excited wink proud confused surprised run`) is in `pipeline/cine/README.md`. Model story: `stories/2026-12-03_blockbuster_cine_test.json` (approved by Timon). Use **several different locations per Short** (3–6), a camera move in every beat, vehicles/extras where they fit. The older 2D-style fields below (`set`, `shot`, `x`, `cuts`) do not apply to the 3D style.
**Asset library (2026-12-03):** 28 location types (incl. airport, stadium, newsroom, lab, factory, school, diner, park, beach, harbour, station, desert, snowvillage, castle, museum, concert, supermarket, garage, launchpad, courtroom), 156 objects you can drop into any location via `loc.props`, and 100 ready-made characters via `"cast": {"id": {"preset": "chef1"}}` (list in `pipeline/cine/README.md`). Use several different locations per story and give every character a role preset that fits (then tweak colors so the main characters stand out). Prefer presets over hand-made looks.
The narrator stays; the characters **play what is narrated** in every beat:
- **Actions/poses:** `phone` (on the phone), `write` (signs a contract), `count` (counts money), `type` (laptop), `present` (shows the held prop), `wave`, `angry`, `slam` (bangs the table), `fall` (falls over, dizzy stars), `dance`, `cry`, `sleep`, plus `idle talk pitch point laugh smug shock sad cheer think facepalm nervous`. Change poses inside a beat with `then: [pose, word, …]` (at least one change in most beats).
- **Props** (`cast[].prop`): `phone money contract paper cheque:<TEXT> sign:<TEXT> mic trophy briefcase coffee ball book bag clapper pen tablet laptop guitar popcorn burger`, new: `potato` (with plastic face; `potato:plain` without), `cereal[:color]` (cereal box with PRIZE), `remote[:color]` (white motion game controller, swings; 2026-12-05). Keep sign/cheque text ≤ 14 chars.
- **Movement:** `enter: ±1` (walks in from the side), `move: [[word, x], …]` (walks to x at that word). Use it in at least 2 beats per Short.
- **Costumes by role, different look in every story:** `outfit` (`labcoat`, `trench` + `coat`, `jersey` + `number` + `stripe`, `apron`, `uniform`, `hoodie`, `dress` + `dress`), `jacket`, `vest`, `tie`, `bowtie`, `scarf`, `necklace`, `earrings`, `hat` (`{type: cap|top|chef|beanie|cowboy|hardhat|crown|beret|party|headset|helmet, color}`), hair `swoop spiky slick curly bald long afro bob bun ponytail mohawk`, `beard`, `mustache`, `glasses`, `lashes`, `freckles`, `build slim|round`, varied skin tones. A banker looks different from a musician, a scientist, a coach or a chef. Never reuse the same cast look from the last stories in `stories/`.
- Example with all of this: `stories/2026-12-02_sony_marvel_teaser.json`.

## 0. Setup (every run)
```sh
# if /home/claude/wait-that-happened is missing: add_repo (owner Xamxis, repo wait-that-happened, access push), clone it there
cd /home/claude/wait-that-happened && git pull -q
sh pipeline/setup.sh        # Kokoro model (~350 MB) + deps, ~1 min. Playwright/Chromium are pre-installed.
```
Voice settings live in `pipeline/voice.py` (VOICE `am_puck:0.55+am_fenrir:0.45`, SPEED 0.95 – Timon wants it calmer than the 1.12 test, do not speed up). Do not change them in a run.
Git commits: `git -c user.name="Wait That Happened Bot" -c user.email="noreply@anthropic.com" commit ...`, push with `git -c push.negotiate=true push`.

## P. Production run (daily, slot 1 ~12:25, slot 2 ~16:25)
**Wednesday and Sunday (Europe/Vienna): slot 1 is a ~10-minute LONG video (section L) made by its own early run.** A slot-1 Short production run on Wed/Sun does nothing and stops silently. Slot 2 stays a normal Short every day.
The scheduled task tells you your slot (1 or 2). Job dir `/home/claude/jobs/<DATE>-<slot>/`. **Slot 2:** `git pull` first and read today's line in `log/topics.md`: pick a clearly different story (different company/person/field) than slot 1.
1. **Pick a story** (5–10 searches): a true, funny story that fits the arc above and the hard rules. Good sources of ideas: famous rejections, failed predictions, business blunders, record mishaps, sports/tech/science oddities, history surprises. Prefer stories people know the outcome of but not the backstory. Check `log/topics.md` for repeats.
2. **Verify** every fact with 2 sources (read the pages, not only snippets). Note the outlet names for the description.
3. **Write** `/home/claude/jobs/<DATE>/story.json` with `"style": "cine"`, modeled on `stories/2026-12-03_blockbuster_cine_test.json` and `pipeline/cine/README.md` (beats use `loc`, `cam`, `cams`, `cast[].at`, `vehicles`). The old 2D fields in the next line are only for reference:
   - `cast`: 1–5 characters dressed for their role (see **Acting**). Use channel palette colors (`#6b4de6` grape, `#2fd6a3` mint, `#ff8a3d` tangerine, `#ffd23f` lemon, `#ff4f7b` berry, `#3a3356` slate) and vary looks between stories. Cartoon caricatures, no attempt at real likeness.
   - beats: `part`, `set` (`boardroom` | `store` {sign, poster} | `startup` {sign} | `street` {sign, window, night} | `living` {screen}), `shot` (`wide`|`mid`|`close:<id>`|`low`|`high`), optional `cuts` `[[word, shot]]`, `focus` (x), `fx` `shake`, `level` (1–3 on escalations), `cast` `[{id, x (-2..2), pose, then:[pose, word, …], face (1/-1), speak}]`, `card` `{big, sub, at (word), color}` and `say` (narration).
   - poses/props/movement: see **Acting**. The mocker gets `laugh`/`smug` in `mock`, and `sad`/`facepalm`/`shock`/`fall` in the payoff; last beat is the `outro`.
   - `caps`: `[spoken phrase, caption]` pairs so captions show digits (`["fifty million dollars", "$50 MILLION"]`); `highlight`: key words shown in yellow.
   - Signs/cards: plain text only, no logos. Keep `card.big` ≤ ~14 chars, `sub` ≤ ~30.
4. **Render (3D style, ~25 min for 60 s):** `J=/home/claude/jobs/<DATE>; WORK=$J python3 pipeline/tts.py` (prints the duration: it must match today's **length class**; otherwise add/trim narration and rerun), then preview (below), then render in 3 parallel parts and mix:
   `cd pipeline && for i in 0 1 2; do WORK=$J node render.js --part $i/3 > $J/render_$i.log 2>&1 & done; wait; printf "file '%s'\n" $J/video_part0.mp4 $J/video_part1.mp4 $J/video_part2.mp4 > $J/parts.txt && ffmpeg -y -loglevel error -f concat -safe 0 -i $J/parts.txt -c copy $J/video.mp4 && WORK=$J python3 mix.py`
   To fix one scene afterwards without a full render: `WORK=$J node render.js --frames <first>-<last>` writes `video_frames.mp4`; splice it into `video.mp4` with ffmpeg trim/concat, then `mix.py` again.
   Quick look before the full render: `WORK=<job> node pipeline/render.js --preview <3 times per beat>` → look at `prev_*.jpg` (Read tool, put them on one contact sheet). Check: nothing between camera and characters (furniture, other characters, walls), every named character in frame, walkers arrive inside their beat, card/sign text not cut off, captions readable. Fix `yaw`/`dist`/positions and preview again.
   After the render, check 4–5 frames of `final.mp4` (`ffmpeg -ss <t> -i final.mp4 -frames:v 1 f.png`).
5. **Hand-off** (section H). 6. Append `- <DATE>: <one-line story> (<main numbers>)` to `log/topics.md`, commit + push.
   If production fails, report in one short German sentence (what failed) and do not hand off a broken video.

## L. Long video (Wednesday + Sunday, slot 1, online 14:00) – own production run ~08:40
Decision Timon 2026-12-02: on Wed and Sun the 14:00 Short is replaced by a **~10-minute video, ONE story, landscape 16:9, own thumbnail**. Slot 2 (18:00) stays a normal Short. Same hard rules, same look, same voice, same arc – just deeper.
1. Job dir `/home/claude/jobs/<DATE>-1`. Pick ONE big true story with enough verified material for ~10 minutes (rise-and-fall / "they laughed and lost" stories with several chapters work best, e.g. rejected deals, failed predictions, business duels). Not in `log/topics.md`. Verify every fact with 2 sources (use the web-fetch agent for pages); where sources disagree, say "about", give the range ("between seven and ten million") or "according to …".
2. Write `story.json` like the Shorts (`"style": "cine"`, 3D beat format) but with `"format": "landscape"` and a `"thumb"` block. Use many locations (8–15) across the chapters. Model: `stories/2026-12-02_sony_marvel_long.json` (and its generator `stories/2026-12-02_sony_marvel_long_build.py`).
   - ~1650–1750 spoken words, ~70–80 beats → 9:40–10:20 min. Arc: hook (2–3 beats) → setup chapters (backstory, 15–25 beats, with funny asides) → mock (the key rejection/mockery, sourced) → esc1/esc2/esc3 (each 6–10 beats, `level` 1/2/3) → yousee → payoff. Jokes and asides need no source, facts always do.
   - Same **Acting** rules (props, actions, costumes per role, movement) and an `outro` beat at the end ("Follow for more true stories like this.").
   - Landscape shots: `wide`/`mid` show whole bodies, `close:<id>` = waist up. Use x between -2.6 and 2.6. Use motion: `then` pose changes, `enter: ±1` (walk in from the side) and `move: [[word, x], …]` (walk to x at that word) – at least every few beats.
   - `thumb`: `{"top": "...", "big": "<the shocking number/fact>", "pill": "...", "stamp": "...", "tx": 780, "tw": 900, "cast": [{"id": "<mocker>", "pose": "laugh", "face": 1, "x": 190, "h": 560, "dy": 60}]}` → `WORK=<job> node pipeline/thumb.js` writes `thumb.jpg` (1280×720). Look at it: no text over faces.
3. Render in 3 parallel parts (3D style: **≈3.5 h** for 10 min on 4 cores). Time plan for the 05:37 run (Timon 2026-12-04): story + TTS + preview done by **~06:45**, start the long render, write the 3 teaser stories while it runs, render teasers 1+2 right after the long video (~15–20 min each), hand-off of long + t1 + t2 by 13:45, then teaser 3:
```sh
J=/home/claude/jobs/<DATE>-1; cd /home/claude/wait-that-happened
WORK=$J python3 pipeline/tts.py            # prints the duration – aim for 9:40–10:20
WORK=$J node pipeline/render.js --preview 5,60,200,400,560   # check frames first
for i in 0 1 2; do WORK=$J node pipeline/render.js --part $i/3 > $J/render_$i.log 2>&1 & done; wait
printf "file '%s'\n" $J/video_part0.mp4 $J/video_part1.mp4 $J/video_part2.mp4 > $J/parts.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $J/parts.txt -c copy $J/video.mp4
WORK=$J python3 pipeline/mix.py            # re-encodes long videos to stay < 100 MB
```
   Check 6–8 frames of `final.mp4` and that it is < 95 MB.
4. **Three teaser Shorts** (Timon 2026-12-03; if your scheduled task's prompt still says ONE teaser or `<DATE>_t_`, it is outdated – follow this step). After the long video, make 3 vertical teaser Shorts (30–45 s each, normal Short pipeline in the 3D style, job dirs `/home/claude/jobs/<DATE>-t1`, `-t2`, `-t3`). Each tells the same story from a **different angle** so they don't feel like repeats: t1 = hook + the mockery/rejection, t2 = the biggest number or the craziest twist, t3 = a funny side detail or "where are they now". Same acting rules. Each teaser must be a **complete mini-story that ends on a punchline** (retention data 2026-12-05: the spoken "it's linked below" ending lost ~30 % of viewers). The `outro` beat is **silent** (`"say": ""`) with `"endcard": "FULL STORY: LINK BELOW"` and `"follow": "FULL 10-MIN STORY: LINK BELOW"`; the link itself is in the description. Model: `stories/2026-12-02_sony_marvel_teaser.json`. Each JSON gets `"teaser_for": "<DATE>_1_<slug>"`, `"length": "teaser"`, and a description with the placeholder `{LONG_URL}` ("Watch the full 10-minute story here: {LONG_URL}"). Titles must differ from each other. Hand-off names:
   - `<DATE>_t1_<slug>.mp4/.json` and `<DATE>_t2_<slug>.mp4/.json` → online today 14:00 with the long video. Priority if time runs short: long video, t1, t2.
   - `<NEXTDATE>_t3_<slug>.mp4/.json` (NEXTDATE = tomorrow, Thu/Mon) → online tomorrow 14:00 with the normal slot-1 Short. It may be pushed after 14:00 today.
5. Hand-off like section H with slot 1, plus `<DATE>_1_<slug>.jpg` (= thumb.jpg). Long-video metadata: title ≤ 70 chars, **no** `#shorts`; description 4–6 sentences + `Sources:` + comment question + 3–5 hashtags (no #shorts); tags 8–12. Add `"long": true` to the JSON. Append to `log/topics.md` with `(long)`. Commit + push, check raw URLs (200).

## H. Hand-off format
Copy to `out/pending/`:
- `<DATE>_<slot>_<slug>.mp4` (= `final.mp4`)
- `<DATE>_<slot>_<slug>.json`:
```json
{"title": "... #shorts", "description": "...\n\nSources: ...\n\n💬 ...? Tell us in the comments.\n\n#Tag #Tag #shorts",
 "tags": ["...", "..."], "drive_name": "<DATE> - <Title without #shorts>"}
```
Metadata rules (same scheme as Deep Record):
- **Title** ≤ 60 chars, curiosity question or most surprising fact, the main search keyword (company, person, thing) within the first 40 chars, ends with `#shorts`. No clickbait lies.
- **Description:** 2–3 sentences, then `Sources: <outlet names>`, then `💬 <one concrete question>? Tell us in the comments.`, then 3–5 hashtags incl. the main keyword and `#shorts`.
- **Tags:** 5–10 (names, topic, `funny true story`, `shorts`).
Commit + push, then verify: `curl -sI https://raw.githubusercontent.com/Xamxis/wait-that-happened/main/out/pending/<file> | head -1` → 200.

## U. Upload run (daily, slot 1 ~13:57 → online 14:00, slot 2 ~17:57 → online 18:00)
**3 teasers per long video (Timon 2026-12-03):** if your scheduled task's prompt mentions only one teaser (`<DATE>_t_*`), it is outdated: the slot-1 run uploads `<DATE>_t1_*` + `<DATE>_t2_*` on Wed/Sun and `<DATE>_t3_*` on Thu/Mon (see step 1). An old-style `<DATE>_t_*` file is still uploaded like t1.
0. If `log/uploads.md` already has an entry for today's slot (`<DATE> [<slot>]`), stop silently.
1. `git pull`. Upload today's pending file(s) of **your slot** (slot 1 on Wed/Sun: the long video `<DATE>_1_*` first, then teasers `<DATE>_t1_*` and `<DATE>_t2_*`; slot 1 on Thu/Mon: the normal `<DATE>_1_*` Short first, then teaser `<DATE>_t3_*`) (`<DATE>_<slot>_*`; the slot-2 run also uploads a leftover slot-1 file of today if one is still pending) that are not yet in `log/uploads.md`. If none: the production may still be working – `git pull` every 5 minutes for up to 45 minutes; if still nothing, report in one short German sentence that this slot's Short is missing, then stop.
2. For each (Zapier MCP; always `inspect_zapier_actions` first, and use **exactly** the connections below):
   - **YouTube** – connection_id `02a44fbb-3532-8aab-8e96-4388fc841529` ("YouTube #2" = channel "Wait, That happened?", UCCK1aprn_EqnQ6tDG8QdjNA, NEW Gmail). **Always pass this connection_id** – the default YouTube connection is Deep Record. `youtube_upload_video`: title, description, `video` = raw URL of the mp4, `privacy_status` "public", tags, `made_for_kids` "false", `default_language` "en", `default_audio_language` "en", `category_id` "23" (Comedy), `notify_subscribers` "true".
   - **Long video** (`"long": true`, Wed/Sun): same upload but title/description/tags from the JSON as they are (no #shorts), then set the thumbnail: `youtube_update_video_thumbnail` (same YouTube connection_id) with `video_id` and `thumbnail` = raw URL of the `.jpg`. If the thumbnail fails (e.g. phone verification missing), keep the video online and say so in the report.
   - **Teasers** (`<DATE>_t1_*`/`_t2_*` on Wed/Sun right AFTER the long video; `<DATE>_t3_*` on Thu/Mon after the normal Short): replace `{LONG_URL}` in the description with the long video's `https://www.youtube.com/watch?v=<id>` (from this run's upload, or for t3 from yesterday's `[long]`/`[1]` line in `log/uploads.md`), then upload it like a Short. Log it as `- <DATE> [t1]: …` (`[t2]`, `[t3]`). Step 0 only looks at the normal slot entry, so a missing teaser of today is still uploaded. The "Related video" link under a Short cannot be set via the API; mention in the report that Timon can set it in YouTube Studio.
   - **Drive archive** – connection_id `023541ec-96a4-8486-a264-17a674fdf589` (xamxis12@…, the OLD Gmail account). `google_drive_upload_file`: `file` = raw URL, `folder` = `1smwZy1LIEDvcnF1clv1NB-Ga3AdFqWts` (folder "Wait That Happened Videos"), `new_name` = `drive_name` (without ".mp4").
   - Never use any other YouTube or Drive connection (e.g. Deep Record's). If the named connection is missing or fails twice, keep the files in pending and report.
3. Append `- <DATE> [<slot>]: <title> → <youtube url>` to `log/uploads.md`, `git rm` the uploaded files from `out/pending/`, commit + push.
4. Send the user a short German message: what went online + YouTube link + Drive folder link https://drive.google.com/drive/folders/1smwZy1LIEDvcnF1clv1NB-Ga3AdFqWts

## S. Statistics run (daily 14:20 and 18:20)
Google Sheet **"Wait That Happened Statistiken"** (ID `10oIofX4ZTTWvlzOXd5a4mTpYBmkvr26PY_2DBSw6rvU`, in the Drive folder "Wait That Happened Videos", a copy of the Deep Record sheet with the same layout: sheets Dashboard, Kanal, Videos, Verlauf). The scheduled task's prompt has the full steps. Read the YouTube data ONLY with YouTube connection_id `02a44fbb-3532-8aab-8e96-4388fc841529` (channel UCCK1aprn_EqnQ6tDG8QdjNA, uploads playlist UUCK1aprn_EqnQ6tDG8QdjNA; for Analytics use `ids=channel==MINE` with that connection). Write with the Drive connection `023541ec-96a4-8486-a264-17a674fdf589`. Only values, never formats/charts/Dashboard.

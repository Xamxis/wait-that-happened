# Wait, That Happened? – Runbook core (hard rules, story format, acting, setup)

Channel: **Wait, That Happened?** (YouTube, English, cartoon Shorts about funny true stories and mishaps).
All times are Europe/Vienna. Every run is a fresh session: follow this file step by step.
**Two Shorts per day** (decision Timon 2026-12-01): slot 1 goes online at **14:00**, slot 2 at **18:00**.
Each slot has its own **P. Production run** (slot 1 ~12:25, slot 2 ~16:25: story → video → hand-off) and its own **U. Upload run** (slot 1 ~13:57, slot 2 ~17:57: YouTube + Drive archive). **S. Statistics run** updates the Drive sheet at 14:20 and 18:20.

The task steps are in one file per section under `runbook/` (index: `RUNBOOK.md`). Uploads (section U) and the statistics sheet (section S) are done by Claude scheduled tasks (GitHub Actions exist but are switched off).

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


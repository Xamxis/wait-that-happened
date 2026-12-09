# Wait, That Happened? – Runbook core (hard rules, story format, acting, setup)

Channel: **Wait, That Happened?** (YouTube, English, cartoon Shorts about funny true stories and mishaps).
All times are Europe/Vienna. Every run is a fresh session: follow this file step by step.
**ONE video per day, fixed at 14:00** (Timon 2026-12-09, from 2026-12-10; before: two Shorts at 14:00 + 18:00). There is no 18:00 slot any more (no slot 2).
The **P. Production run** (~12:25: story → video → hand-off) and the **U. Upload run** (~13:57: YouTube + Drive archive) work on slot 1 only. **S. Statistics run** updates the Drive sheet on Wednesdays at 18:00.

The task steps are in one file per section under `runbook/` (index: `RUNBOOK.md`). Uploads (section U) and the statistics sheet (section S) are done by Claude scheduled tasks (GitHub Actions exist but are switched off).

## Hard rules (never break)
1. **True stories only.** Every number, date, name and quote must be confirmed by **at least two independent, reputable sources** (WebSearch/WebFetch, read the pages). If sources disagree, say "about"/"~" or drop the detail. If a key part of the story is disputed (e.g. someone denies a quote), say whose account it is ("according to …").
2. **Funny, never cruel.** Mishaps, blunders, rejected ideas, overconfident experts, absurd coincidences, business fails, sports/tech/history/science oddities. **No** deaths, injuries, crime victims, disasters, war, tragedies, children, private persons, or punching down. Public figures and companies only, and only for what they publicly did or said.
3. **Never mention AI, artificial voices, generators, Claude, "automated" or similar** in titles, descriptions, tags or on-screen text.
4. **Own look only:** use the channel's own characters, palette, locations and props in `pipeline/cine/` (the 3D style). Do not copy other channels' assets, characters or layouts. Our general approach (2D cartoon characters in detailed 3D worlds) is fine. Never copy assets, characters, layouts or style of other channels. No real logos: company names may appear as plain text on signs/cards only.
5. All uploads **public**, English only, **one upload slot per day at 14:00** (Timon 2026-12-09). **Wednesday and Sunday:** the 14:00 slot is a ~10-minute landscape video (section L) **plus teaser Shorts 1 and 2 for it** (also 14:00) instead of the normal Short; no other Short that day. **Thursday and Monday:** 14:00 = the normal Short **plus teaser 3** of the previous day's long video (Timon 2026-12-03: 3 teasers per long video). Other days: one normal Short at 14:00.
6. Do not repeat a story already in `log/topics.md`.
7. **Audience: kids from about 10 AND adults** (Timon 2026-12-03). Pick topics that are fun and exciting for kids (toys, games, food, animals, sports, inventions, famous brands kids know, space, records, funny flops), told so a 10-year-old understands everything: short simple sentences, explain every hard word or number in plain terms ("that's more than all the people in Germany"). Still witty enough for adults. No business jargon without an explanation.
8. **New look = 3D style "cine"** (Timon 2026-12-03, approved): every Short and long video is rendered with `"style": "cine"` (see `pipeline/cine/README.md`). **Reuse first** (Timon 2026-12-09: "mach nicht immer neue Requisiten"): use the existing props, objects, presets and locations whenever something close enough exists (a generic can, box, paper, sign:<TEXT>, cheque:<TEXT> …). Build something new in `pipeline/cine/` (kit.js / locs.js / toon.js) **only when the story's key object is really missing** (the one thing the story is about and that must be in someone's hand); at most 1–2 new items per story, check them in a preview and commit them. Only if that is really necessary may a video be late.

## Story format (arc + LENGTH ROTATION + outro)
**Length: every normal Short is MEDIUM, 35–50 s (~80–115 spoken words)** (Timon 2026-12-09: "whatever worked best so far"). The length test 2026-12-01…09 showed: medium Shorts had the most views (Ø ~1,500 vs. ~1,100 short 20–35 s and ~1,150 long 50–70 s; best: Super Mario 38 s 2,216, Harry Potter 41 s 1,672) at a good % viewed. The old rotation (short/medium/long by day) is finished.
| day | 14:00 |
|---|---|
| Mon–Sat except Wed | **medium** Short 35–50 s |
| Wed/Sun | 10-min video + **teasers 1+2** 30–45 s (section L) |
| Thu/Mon | medium Short + **teaser 3** from yesterday's long run |
Word counts are spoken words (the Shorts outro is silent, see below). The voice runs ~2.5–2.9 words/s.
Put `"length": "medium"` (or `"teaser"`) into the hand-off JSON.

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
**3D style:** the full beat format (locations, `at: [x, z]` positions, `enter`/`move` paths, `cam` shots with moves and focus, `cams` re-framings, `vehicles`, 24 `emo` expressions, extra poses like `shrug clap cross hips thumbs scared excited wink proud confused surprised run`) is in `pipeline/cine/README.md`. Model stories: `stories/2026-12-03_blockbuster_cine_test.json` (approved by Timon) and **`stories/2026-12-09_test_playdoh_wall_cleaner.json`** (approved 2026-12-09 "nice alles so": picture matches every sentence, existing props reused, 2 new props only for the key object, no LVL badge, silent outro, 38 s). The Play-Doh story was only a test and is NOT in `log/topics.md`, so it can still become a real Short. Use **several different locations per Short** (3–6), a camera move in every beat, vehicles/extras where they fit. The older 2D-style fields below (`set`, `shot`, `x`, `cuts`) do not apply to the 3D style.
**Asset library (2026-12-03):** 28 location types (incl. airport, stadium, newsroom, lab, factory, school, diner, park, beach, harbour, station, desert, snowvillage, castle, museum, concert, supermarket, garage, launchpad, courtroom), 156 objects you can drop into any location via `loc.props`, and 100 ready-made characters via `"cast": {"id": {"preset": "chef1"}}` (list in `pipeline/cine/README.md`). Use several different locations per story and give every character a role preset that fits (then tweak colors so the main characters stand out). Prefer presets over hand-made looks.
**More effort, more motion (Timon 2026-12-09: "bissi mehr Mühe geben" – characters must move and USE things).** Since there is only one video per day now, take the time to make it good. Hard minimums for every Short (teasers too) and for every chapter of a long video:
- **Every beat:** every character in frame does something that fits the narration (an action pose, a `then` pose change, walking, handling a prop). Nobody just stands and talks for a whole beat; never more than ~3 s without visible motion.
- **Props in hand:** in at least **half of the beats** a character holds and uses a prop that belongs to the story (shows it with `present`, types on it, counts it, throws/swings it, reads it, eats it …). The story's key object (the toy, the gadget, the food, the contract, the cheque) must be **in someone's hand** at least in the hook and the payoff. Also dress the locations with matching objects via `loc.props`.
- **Movement:** `enter`/`move` (walking in, walking to someone, running away, chasing) in **at least 3–4 beats per Short**, plus reactions with the whole body (`fall`, `jump`/`cheer`, `slam`, `dance`, `run`, `scared`).
- **Interaction:** characters face and react to each other (one shows something, the other is shocked/laughs/grabs it); the mocker visibly mocks, then visibly loses.
- **Missing object or action?** First use an existing prop/object/pose that is close enough; build a new one only for the story's key object (hard rule 8, reuse first). Never leave a beat empty.
- **Check before the full render:** look at the preview contact sheet beat by beat and fix every beat where nobody moves or no prop is visible. Note in the commit message which props/actions you used.
**Picture = words (Timon 2026-12-09):** what you SEE must match what the narrator SAYS at that moment. Talking about coal → show a fire/fireplace and a sooty wall; talking about a TV show → a TV studio; talking about money → money in hand. No random props (e.g. a sheet of paper while the narrator talks about coal) and no location that has nothing to do with the sentence (e.g. a snowy street for "homes burned coal"). A prop must be the thing the sentence is about, or it stays out. Check this beat by beat on the preview contact sheet.
**No "LVL" badge:** the `level` field no longer shows a badge in the corner (switched off in the renderer, Timon 2026-12-09); keep `level` in the JSON for the arc only.

The narrator stays; the characters **play what is narrated** in every beat:
- **Actions/poses:** `phone` (on the phone), `write` (signs a contract), `count` (counts money), `type` (laptop), `present` (shows the held prop), `wave`, `angry`, `slam` (bangs the table), `fall` (falls over, dizzy stars), `dance`, `cry`, `sleep`, plus `idle talk pitch point laugh smug shock sad cheer think facepalm nervous`. Change poses inside a beat with `then: [pose, word, …]` (at least one change in most beats).
- **Props** (`cast[].prop`): `phone money contract paper cheque:<TEXT> sign:<TEXT> mic trophy briefcase coffee ball book bag clapper pen tablet laptop guitar popcorn burger`, new: `potato` (with plastic face; `potato:plain` without), `cereal[:color]` (cereal box with PRIZE), `remote[:color]` (white motion game controller, swings; 2026-12-05). Keep sign/cheque text ≤ 14 chars.
- **Movement:** `enter: ±1` (walks in from the side), `move: [[word, x], …]` (walks to x at that word). Use it in at least 3–4 beats per Short (see the minimums above).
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


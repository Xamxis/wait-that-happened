> Read together with `RUNBOOK_core.md` (hard rules, story format, acting, setup). Index of all sections: `RUNBOOK.md`.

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


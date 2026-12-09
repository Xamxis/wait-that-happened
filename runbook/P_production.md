> Read together with `RUNBOOK_core.md` (hard rules, story format, acting, setup). Index of all sections: `RUNBOOK.md`.

## P. Production run (Mon, Tue, Thu, Fri, Sat ~12:25 → online 14:00; one Short per day since 2026-12-10)
**Wednesday and Sunday (Europe/Vienna): slot 1 is a ~10-minute LONG video (section L) made by its own early run.** A Short production run on Wed/Sun does nothing and stops silently. There is no slot 2 any more (Timon 2026-12-09).
Slot is always 1. Job dir `/home/claude/jobs/<DATE>-1/`, hand-off `<DATE>_1_<slug>.*`. Length: **medium** 35–50 s (see core). Effort and motion: follow the **"More effort, more motion"** minimums in the Acting section of `RUNBOOK_core.md`.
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


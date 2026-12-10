# Cinematic 3D style ("cine")

2D cartoon characters in detailed, sun-lit 3D worlds: real shadows, depth of field with focus pulls,
ambient occlusion, bloom, color grade, continuous camera moves, many locations per story, moving vehicles.
Everything is drawn by code (three.js + canvas), no image assets. Same voice/caption/mix pipeline as before.

Enable it per story with `"style": "cine"` in `story.json` (render.js then serves `pipeline/cine/` instead of `pipeline/scene/`).
Render time: ~1.2 s per frame on 4 cores → render in 3 parallel parts (`render.js --part i/3`), like long videos.

## Beat format
```json
{"part": "mock", "say": "...",
 "loc": {"type": "boardroom", "sign": "BLOCKBUSTER"},
 "cam": {"shot": "ots", "on": "boss", "yaw": 62, "dist": 8.6, "focus": "boss", "move": "in"},
 "cams": [["struggling", {"shot": "close", "on": "boss", "move": "in", "yaw": 20}]],
 "cast": [{"id": "boss", "at": [-5.4, -3.4], "pose": "cross", "then": ["laugh", "struggling"], "prop": "money"}],
 "vehicles": [{"id": "car1", "type": "car", "col": "#2f6fd8", "from": [-45, 4], "to": [45, 4], "dur": 7, "cruise": true}],
 "card": {"big": "$50 MILLION", "sub": "...", "at": "fifty", "until": "laughed", "color": "lemon"}, "level": 1, "fx": "shake"}
```
- **loc types** (`locs.js`): `town` (main street; `sign`, `window`, `night`, `closed`, `light` red|amber|green, `golden`), `videostore` (`sign`, `poster`, `poster2`),
  `startup` (`sign`, `board`), `boardroom` (glass tower top floor, golden hour; `sign`, `screen`), `hq` (glass tower plaza; `sign`), `living` (`screen`, `night`), `skyflight`.
- **more loc types** (`locs2.js`, all take `night`/`golden` where it makes sense, most take `sign`):
  `airport` (gate + jet; `dest`, `planeCol`, `tail`), `stadium` (`score`), `newsroom` (TV studio; `screen`, `screenBg`), `lab` (`board`, `robot`), `factory` (`col`, `text`),
  `school` (classroom; `board`), `diner`, `park`, `beach`, `harbour` (`shipCol`), `station` (train platform; `trainCol`), `desert`, `snowvillage`, `castle` (`flag`),
  `museum` (`paintings`), `concert` (night stage; `screen`), `supermarket`, `garage` (garage workshop; `carCol`), `launchpad` (rocket; `rocketCol`), `courtroom`, `lot` (empty plaza).
- **props in a location**: `"loc": {"type": "park", "props": [{"type": "rocket", "at": [6, -8], "ry": 0.5, "s": 1.5, "mark": "rocket"}]}` – any object from `objects.js`
  (`OBJECT_NAMES`, new 2026-12-05: `potatoHead` (`hat: false`), `potatoes`, `cerealBox` (`col`); food, home, office/tech, sports, vehicles, nature, town, industry, science/history, music/party/money, beach/camping …). `mark` makes it usable as `cam.on`.
  Marks per location (`door`, `curb`, `counter`, `desk`, `entrance`, `fountain`, `sofa` …) can be used as `cam.on`.
- **ready-made characters** (`people.js`, 100 presets, 2 per role: ceo, investor, banker, lawyer, judge, police, detective, firefighter, doctor, nurse, scientist, inventor, teacher, student, chef, waiter, farmer, builder, mechanic, pilot, flightcrew, astronaut, captain, soccer, basketball, coach, referee, reporter, cameraman, host, rockstar, popstar, dj, artist, gamer, founder, coder, clerk, delivery, mail, king, queen, wizard, cowboy, explorer, guard, tourist, grandpa, grandma, conductor → ids `ceo1`, `ceo2`, …):
  `"cast": {"boss": {"preset": "ceo1"}}`; extra fields override the preset. Outfits: dress skirt labcoat trench robe jersey apron uniform hoodie overalls stripes spacesuit, `cape`;
  hats: cap top chef beanie cowboy hardhat crown beret party headset helmet police pilot captain straw grad wizard bubble bow bandana.
- **cast**: `at: [x, z]` (meters; characters stand around z = 0, camera yaw 0 looks from +z), `enter: [x, z]` (walks in from there, `enterAt` word, `run`),
  `move: [[word, [x, z]], …]`, `pose`, `then: [pose, word, …]`, `emo` (face override), `prop`, `face` ±1, `y` (stand on something), `ride: <vehicle id>` (legs hidden), `legs: false`.
- **poses**: idle talk point laugh smug shock sad cheer think facepalm nervous pitch phone write count type present wave angry slam fall dance cry sleep
  shrug clap cross hips thumbs scared bored excited dizzy wink suspicious determined proud confused embarrassed disgust surprised drive sit run.
- **expressions** (`emo`): smile talk grin laugh smug shock sad think nervous angry cry sleep surprised scared bored suspicious excited dizzy wink proud confused embarrassed disgust determined.
- **cam.shot**: extreme close mid full wide low high aerial establish ots insert; `on` = cast id(s), a mark, a vehicle id or `[x, z]`; `yaw` (deg around the subject),
  `move`: in out push orbitL orbitR rise drop truckL truckR crane none (`amt` scales it); optional `dist`, `h`, `lookH`, `fov`, `focus` (focus pull target), `ap` (blur strength).
  Several subjects are kept in frame automatically. `cams` blends to new framings at words (no hard cuts). Same location in the next beat → the camera glides on;
  a new location → fast whip-pan transition.

## Tips from runs
- 2026-12-06 (first cine LONG video, Monopoly): 86 beats / 1739 words → 10:11; 3 parts on 4 cores ran at ~2.2 s/frame per part (~3.7 h).
- `living`: the TV stands at [0, 1.2] facing the sofa. With cast at [-0.6, -2.8] / [0.7, -3.7] use only `mid`/`close` shots with yaw ≈ -25…-35;
  `wide`/`insert`/`establish` (or cast near z = 0) put the camera behind the TV or the wall → black frames. Vertical Shorts may instead shoot from yaw ~175 (see the Wii story).
- `school`: desks/chairs stand between camera and cast at z ≈ -1 in wide shots – prefer `mid`.
- Preview one frame per beat (`t0 + 0.7·(t1 - t0)` from timing.json) and put them on contact sheets; frames right at a beat start are whip-pan blur (normal).
- New 2026-12-06: objects `boardGame` (`size`), `gameBoxStack` (`n`, `text`); held prop `gamebox[:color]`. `thumb.js` now resolves `preset` looks (before, preset characters came out with wrong colors).
- The end card text comes from the OUTRO BEAT's `endcard` field (not a story-level field).
- New 2026-12-06 (Post-it story): objects `stickyBoard` (whiteboard covered with sticky notes; `n`, `cols`, `seed`) and `notePads` (desk stack of pads; `n`, `cols`); held props `notes[:color]` (sticky note pad, top sheet flutters) and `hymnal[:color]` (song book with a yellow note sticking out).
- New 2026-12-07 (Twister story): objects `dotMat` (floor mat with 4 rows of colored dots; `w`, `l`) and `spinnerBoard` (`size`, `spin`); held prop `spinner` (spinner card, arrow turns).
- New 2026-12-07 (Green Eggs story): held prop `greeneggs` (plate with two green fried eggs + ham slice, steam). `school` chalkboard: cast at [0.25, -4.5] + cam `{shot: wide, on: board, yaw: 0, h: 2.2}` shows board + character; `lab` whiteboard is hard to frame. `newsroom` screen works well for a big text wall.
- New 2026-12-08 (Super Soaker story): location `bathroom` (vanity sink + mirror, bathtub, towels, washer; `spray: true` = water jet from the sink across the room + puddle; marks `sink`, `tub`, `mirror`, `puddle`), held props `soaker[:color]` (pump water blaster with bottle tank) and `soakerfire[:color]` (same, shooting an animated water jet forward; use pose `point` so it aims at someone).
- New 2026-12-09 (PlayStation story): held props `gamepad[:color]` (grey dog-bone game controller with colored buttons, wiggles), `disc` (shiny rainbow CD, spins), `console[:color]` (grey game console with CD lid). Note: `"hat": None` in a cast override is dropped by the builders' None filter, so presets with hats (investor*) keep them – pick a hatless preset instead.
- New 2026-12-09 (Bubble Wrap story): location `wallshop` (wallpaper store: sample panels on the back wall, center = bubble wallpaper with `sign`; marks `wall`, `counter`, `roll`), objects `bubbleWall` (`w`, `h`, `text`), `bubbleRoll`, `greenhouse` (`wrap: true` = bubble panels; put it at z ≈ -10 behind the cast), `mainframe` (1960s room computer, `wrap: true`), `wallRoll`; held prop `bubblewrap[:color]` (sheet, bubbles pop one by one).
- New 2026-12-09 (Play-Doh test Short, not uploaded): held props `dough[:color]` (yellow modeling-dough can with a colored dough dome, label DOUGH, squishes) and `putty[:color]` (off-white wall-cleaner putty lump with soot spots, squishes). Story: `stories/2026-12-09_test_playdoh_wall_cleaner.json`.
- 2026-12-09: `living` takes `tv: false` (old-time room without the TV, so wide shots from the front work) and `wall` (e.g. `#77726b` = sooty wall, `#f4efe2` = clean). Fireplace as `loc.props` at [-5.2, -5.6] with `s: 1.5`, cast at [-3.4, -3.9], cam yaw 10–20 shows fire + character. The LVL badge is switched off (only shown with `levelBadge: true`).
- New 2026-12-10 (Vorrat long videos): vehicle types `sports` (low wedge supercar, `col`) and `tractor` (moving tractor, uses the `tractor` object; `s`); a parked car = vehicle with `from` = `to` and `ry`. Held props `clutch[:color]` (clutch disc), `shoe[:color|studs]` (sneaker / football boot with studs, no brand marks), `bird[:color]` (round angry bird), `pig[:color]` (round green pig). Long renders: `/home/claude/bin/queue.py`-style chunked rendering (`--frames a-b`, OUT=chunk_X.mp4, ~480 frames each) survives container sleeps – a whole-part render lost 30 min of work on 2026-12-10.

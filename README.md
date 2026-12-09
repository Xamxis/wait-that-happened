# Wait, That Happened?

Cartoon Shorts about funny true stories and mishaps (English, 55–80 s, 1080×1920).

Pipeline (`pipeline/`):
1. `story.json` per video (script, cast, sets, cards) – see `pipeline/example_story.json`
2. `tts.py` – Kokoro narration + word timings → 1–2 word captions
3. `render.js` + `scene/` – three.js sets (toon shading) + 2D characters, rendered headless
4. `mix.py` – own music bed + SFX, loudness −14 LUFS → `final.mp4`

```sh
sh pipeline/setup.sh
WORK=/path/to/job sh pipeline/make.sh
```
Uploaded videos are handed off via `out/pending/` (raw URLs).

GitHub Actions for uploads and statistics exist (schedules switched off, uploads run as Claude tasks) (`.github/workflows/upload.yml`, `stats.yml`, `tools/`), via the Zapier MCP server in the secret `ZAPIER_MCP_TOKEN`. Runbook index: `RUNBOOK.md`.

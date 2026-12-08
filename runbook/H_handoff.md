> Read together with `RUNBOOK_core.md` (hard rules, story format, acting, setup). Index of all sections: `RUNBOOK.md`.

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


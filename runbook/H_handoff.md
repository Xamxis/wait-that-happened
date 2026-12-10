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
**Drive copy (Timon 2026-12-10):** after the raw URL returns 200, put a copy into the Drive **Reserve** folder (Drive connection `023541ec-96a4-8486-a264-17a674fdf589`): `google_drive_upload_file`, `file` = raw URL, `new_name` = `drive_name` (without ".mp4"), `folder` = Reserve/Shorts `1GlGei9nr3OgQn_KxE0hBGY_Vj6Y1FBKQ` (normal Short), Reserve/Lange Videos `1vv67l8oJHD4qnTblCRaecf5rykiIv8bs` (long video) or Reserve/Teaser `1Ig-cZxMSFK9VdfurVqFTp5uxFW82riTT` (teaser). Skip it if a file with that name is already there. The upload run later moves it to "Hochgeladen" (see `U_upload.md`). If Drive fails, keep going (the upload run uploads it then).

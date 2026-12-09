# Wait, That Happened? – Runbook (index)

All times Europe/Vienna. **One video per day at 14:00** (since 2026-12-10). Every Claude run reads **`RUNBOOK_core.md`** (hard rules, story format, retention rules, acting, setup) plus **only the file(s) of its task**:

| Section | File | Who |
|---|---|---|
| P. Production run (one Short ~12:25 → online 14:00; Mon, Tue, Thu, Fri, Sat) | `runbook/P_production.md` (+ `runbook/H_handoff.md`) | Claude production run "Produktion Short 1" (Short 2 switched off 2026-12-09) |
| L. Long video + 3 teasers (Wed + Sun, ~05:37 → online 14:00; teaser 3 next day 14:00) | `runbook/L_long.md` (+ `runbook/H_handoff.md`) | Claude run "Produktion 10-Min-Video + 3 Teaser" |
| H. Hand-off format (production → upload) | `runbook/H_handoff.md` | every production run (P, L) |
| U. Upload (daily 13:57 → 14:00, one slot per day) | `runbook/U_upload.md` | Claude task "Upload 14 Uhr" |
| S. Statistics sheet "Wait That Happened Statistiken" (every 2nd day 0:00) | `runbook/S_stats.md` | Claude task "Statistik-Update" |

The GitHub Actions (schedules switched off since 2026-12-09, can be started by hand) need the repository secret `ZAPIER_MCP_TOKEN` (connection token of the Zapier MCP server "GitHub WTH": YouTube actions on the channel "Wait, That happened?", Drive actions on xamxis12). Never write that token into files, logs or commits.

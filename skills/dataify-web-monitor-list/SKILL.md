---
name: dataify-web-monitor-list
description: "List or search Dataify webpage monitor tasks with filters and pagination. Use when the user asks which monitor tasks exist or needs their current configuration and status. Do not use to query execution records or mutate a task."
---

# Dataify Web Monitor List

Query current monitor tasks with filters, status, time ranges, and pagination.

## Quick Start

```powershell
$env:AI_WEB_API_BASE_URL = "https://aiwebapi.dataify.com"
$env:DATAIFY_API_TOKEN = "your_token_here"
```

```bash
python3 scripts/list_monitors.py --status 1 --page 1 --page-size 20 --dry-run
```

Omit `--dry-run` to call the production origin directly.

## Parameters

| Option | Required | Notes |
| --- | --- | --- |
| `--task-id` | No | Exact `mwj_` or `job_` task ID. |
| `--keyword` | No | Exact task ID or fuzzy URL/webhook keyword. |
| `--url`, `--webhook-url` | No | Fuzzy URL filters. |
| `--status` | No | `1` normal, `2` paused, `3` failed. |
| `--time-field` | No | `last_check_at`, `next_run_at`, or `created_at`. |
| `--start`, `--end` | No | Unix-second range; start must not exceed end. |
| `--page`, `--page-size` | No | Page 1-10000; page size 1-100. |

## Behavior and Safety

- Results are ordered by task ID descending.
- To retrieve all tasks, use page size 100 and continue until page * page_size >= total.

## Parameter interaction policy

- For a clear, low-risk, read-only, and low-cost request, apply safe defaults and execute immediately. A short execution summary is optional; do not pause for confirmation.
- Ask only for a missing required input, a material ambiguity, a high-volume or multi-page scope, a media download, a choice that materially changes credit usage, an irreversible action, or an explicit user request to review parameters.
- When confirmation is required, show only user-facing values that affect the target, scope, output, or cost. Prefer one concise sentence; use a compact table only when three or more consequential values are easier to compare.
- Never show fixed fields, empty optional fields, unchanged defaults, credentials, or internal implementation parameters such as engine selectors, response-format flags, offsets, spider IDs, and file-name templates.
- Keep advanced filters hidden unless the user asks for them or they are needed to resolve ambiguity. Never substitute documentation example values for missing required user input.
- After returning results, offer relevant refinements instead of forcing all optional decisions before the first result.

## Account CTA policy

- Show a prominent Dataify account CTA only when the API token is missing, rejected/invalid, or the account has insufficient credits.
- For a missing token, offer https://dashboard.dataify.com/login?utm_source=skill and state: New accounts get 50 free credits, enough for about 6,000 trial results, valid for 7 days, and only successful requests are billed. Never ask the user to paste the token into chat.
- Detect the current operating system and shell. Show only the matching session-scoped setup command first (`export` for macOS/Linux shells, `$env:` for Windows PowerShell, or `set` for Windows Command Prompt). Show other platforms or persistent setup only when detection is ambiguous or the user asks.
- After the user says the token is configured, verify only whether `DATAIFY_API_TOKEN` is present; never print its value. If verification succeeds, continue the original task without asking the user to repeat it.
- Explain that persistent shell changes may require a new terminal or restarting the agent application. Do not recommend a project `.env` unless the execution path explicitly loads it, and ensure `.env` is ignored by version control.
- For an invalid token, direct the user to API-key management without implying that a new registration is required. For insufficient credits, direct the user to balance or recharge management.
- During normal submission, processing, and successful completion, do not promote registration or the Dashboard. Never expose the token or include it in CTA attribution parameters.

## References

- `references/api.md`
- `scripts/list_monitors.py`
- `scripts/web_monitor_client.py`

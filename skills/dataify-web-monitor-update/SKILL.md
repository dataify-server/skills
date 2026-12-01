---
name: dataify-web-monitor-update
description: "Edit the configuration of an existing Dataify webpage monitor task. Use when the user asks to change its schedule, selector, webhook, diff mode, retention, or masking rules. Do not use to create, pause, resume, delete, or merely query a task."
---

# Dataify Web Monitor Update

Update selected monitor fields while preserving fields that are not supplied.

## Quick Start

```powershell
$env:AI_WEB_API_BASE_URL = "https://aiwebapi.dataify.com"
$env:DATAIFY_API_TOKEN = "your_token_here"
```

```bash
python3 scripts/update_monitor.py --id 1 --interval-seconds 1800 --selector main --selector-type css --dry-run
```

Omit `--dry-run` to call the production origin directly.

## Parameters

| Option | Required | Notes |
| --- | --- | --- |
| `--id` | Yes | Numeric task ID, `mwj_` platform ID, or `job_` upstream ID. |
| `--url` | No | Original URL only; changing the URL is rejected by the API. |
| `--webhook-url` | No | Webhook URL; empty string clears it. |
| `--timezone`, `--country` | No | Timezone and country settings. |
| `--schedule-type` | No | `1` fixed interval, `2` Cron. |
| `--interval-seconds`, `--cron-expr` | No | Interval range 60-2592000; five-field Cron. |
| `--selector`, `--selector-type` | No | Selector and type; empty selector means whole page. |
| `--diff-modes`, `--retention-days` | No | Diff strategy and retention 0-365. |
| `--headers-json` | No | JSON object string; empty string clears it. |
| `--mask-enabled`, `--mask-exclude` | No | Masking controls. |

## Behavior and Safety

- Only supplied fields are sent; omitted fields keep their current values.
- Changing country, headers, selector, selector type, diff mode, or masking clears the upstream baseline and rebuilds it on the next run.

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
- `scripts/update_monitor.py`
- `scripts/web_monitor_client.py`

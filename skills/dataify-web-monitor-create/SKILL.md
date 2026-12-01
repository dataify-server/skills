---
name: dataify-web-monitor-create
description: "Create a scheduled Dataify webpage monitor and establish its first baseline. Use when a user wants to watch a public URL for changes. Do not use to edit, pause, resume, delete, or list monitor tasks."
---

# Dataify Web Monitor Create

Create a webpage monitoring task and immediately establish a baseline snapshot.

## Quick Start

```powershell
$env:AI_WEB_API_BASE_URL = "https://aiwebapi.dataify.com"
$env:DATAIFY_API_TOKEN = "your_token_here"
```

```bash
python3 scripts/create_monitor.py --url "https://example.com/pricing" --schedule-type 1 --interval-seconds 3600 --country US --diff-modes auto --dry-run
```

Remove `--dry-run` to call `https://aiwebapi.dataify.com` directly.

## Parameters

| Option | Required | Notes |
| --- | --- | --- |
| `--url` | Yes | Public HTTP(S) URL to monitor. |
| `--schedule-type` | Yes | `1` fixed interval, `2` Cron. |
| `--interval-seconds` | Conditional | Required for schedule type 1; 60 to 2592000. |
| `--cron-expr` | Conditional | Required for schedule type 2; five-field Cron. |
| `--webhook-url` | No | Public HTTP(S) change-notification URL. |
| `--timezone` | No | IANA timezone; default UTC. |
| `--country` | No | Two-letter country code; default US. |
| `--selector`, `--selector-type` | No | CSS/XPath selector and type; omit for whole page. |
| `--diff-modes` | No | `auto`, `text`, or `json`. |
| `--retention-days` | No | 0 to 365; `0` keeps content permanently. |
| `--headers-json` | No | JSON object string for target request headers; `Host` is rejected. |
| `--mask-enabled`, `--mask-exclude` | No | Dynamic-value masking controls. |

## Behavior and Safety

- The first collection establishes the baseline and is billed normally.
- Creating a task requires an explicit target URL and schedule.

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
- `scripts/create_monitor.py`
- `scripts/web_monitor_client.py`

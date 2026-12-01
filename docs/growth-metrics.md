# Growth Metrics

This document defines the repository-level and product-level signals used to measure whether Dataify Skills is discoverable, installable, and useful.

> The automated GitHub snapshot does not collect user telemetry. It reads repository metadata and GitHub's own traffic API only. Any product funnel events must be implemented separately with explicit consent and privacy review.

## North Star

**A new user completes one successful Dataify request after installing the skills.**

Stars are a useful discovery signal, but installation success and first successful use are the leading indicators that the project is actually useful.

## Metric Layers

| Layer | Metric | Source | Why it matters |
|---|---|---|---|
| Acquisition | Stars | GitHub API | Social proof and discovery |
| Acquisition | Forks | GitHub API | Reuse and contribution intent |
| Acquisition | Repository views / unique visitors | GitHub traffic API | Whether README and release changes create attention |
| Acquisition | Clones | GitHub traffic API | Install intent, not just browsing |
| Acquisition | Referrers | GitHub traffic API | Which channels actually send qualified visitors |
| Activation | Install completed | Product event | Whether users get a working local skill set |
| Activation | `--dry-run` succeeded | Product event | Whether files and token resolution work |
| Activation | First live request succeeded | Product event | First real value moment |
| Activation | MCP configured | Product event | Successful alternate onboarding path |
| Retention | 7-day repeat request | Product event | Whether the skill is used after the first trial |
| Retention | Weekly active users / agents | Product event | Ongoing usefulness |
| Conversion | Token missing / invalid | Product event | Friction in the access funnel |
| Conversion | Signup after install | Product analytics | Whether GitHub attention becomes product usage |

## Event Taxonomy

Use stable event names if product instrumentation is added later:

| Event | Suggested properties |
|---|---|
| `skill_install_started` | `client`, `os`, `version` |
| `skill_install_completed` | `client`, `os`, `version`, `skill_count` |
| `skill_discovery_loaded` | `client`, `skills_loaded` |
| `skill_invoked` | `skill_name`, `mode`, `source` |
| `skill_invocation_succeeded` | `skill_name`, `latency_ms`, `result_count` |
| `skill_invocation_failed` | `skill_name`, `error_code`, `retryable` |
| `token_missing` | `skill_name`, `client` |
| `token_invalid` | `skill_name`, `client` |
| `mcp_configured` | `client`, `tool_count` |

Do not send tokens, URLs containing credentials, private page content, or free-form user prompts to analytics.

## UTM Convention

Use consistent UTM parameters on Dataify links:

```text
utm_source=github
utm_medium=readme|docs|release
utm_campaign=skills
utm_content=<section-or-skill>
```

Example:

```text
https://dashboard.dataify.com/login?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=quick-start
```

## Automated Snapshot

Run locally:

```bash
GITHUB_TOKEN="$GITHUB_TOKEN" python3 scripts/github_growth_snapshot.py --output growth-snapshot.json
```

The GitHub Actions workflow `.github/workflows/growth-snapshot.yml` runs weekly and uploads the JSON as a build artifact. The traffic endpoints may return an error when the token lacks push/admin access; those limitations are recorded in the snapshot instead of failing the whole run.

## Baseline

Baseline captured on **2026-12-01**:

| Metric | Value |
|---|---:|
| Stars | 0 |
| Forks | 0 |
| Open issues | 1 |
| Releases | 1 |
| Repository views, last 14 days | 26 |
| Unique visitors, last 14 days | 11 |

The baseline is a starting point, not a target. Review it weekly against the leading indicators above.

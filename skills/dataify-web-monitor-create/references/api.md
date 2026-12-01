# Web Monitor Create API

- Endpoint: `POST https://aiwebapi.dataify.com/watch/jobs/create`
- Authorization: `Bearer <DATAIFY_API_TOKEN>`
- Content-Type: `application/json`

## Body

### Required

- `url` string: public HTTP(S) URL, maximum 2048 characters, ports 80/443 only, no credentials.
- `schedule_type` integer: `1` fixed interval or `2` Cron.

### Conditional

- `interval_seconds` integer: required when `schedule_type=1`, range 60 to 2592000.
- `cron_expr` string: required when `schedule_type=2`, five-field Cron.

### Optional

- `webhook_url` string: public HTTP(S) URL for change notifications.
- `timezone` string: IANA timezone, default `UTC`.
- `country` string: two-letter country code, default `US`.
- `selector` string: CSS/XPath selector, maximum 4096; omit for the whole page.
- `selector_type` string: `css` or `xpath`.
- `diff_modes` string: `auto`, `text`, or `json`.
- `retention_days` integer: 0 to 365, default 30; 0 keeps content permanently.
- `headers` string: serialized JSON object, maximum 8192; `Host` is forbidden.
- `mask_enabled` integer: 0 or 1, default 1.
- `mask_exclude` string: masking exclusions, maximum 512.

## Response

`data` contains the numeric task ID, `dataify_job_id`, `jdata_job_id`, status, next run time, and creation time. The first collection establishes a baseline and is billed normally.

## Errors

- 400 `INVALID_REQUEST`
- 401 `INVALID_API_KEY`
- 402 `INSUFFICIENT_CREDITS`
- 500 `INTERNAL_ERROR`

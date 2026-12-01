# Web Monitor Update API

- Endpoint: `POST https://aiwebapi.dataify.com/watch/jobs/update`
- Authorization: `Bearer <DATAIFY_API_TOKEN>`
- Content-Type: `application/json`

## Body

- `id` required: numeric task ID, `mwj_` platform ID, or `job_` upstream ID.
- `url` optional: original URL only; changing it returns 400.
- `webhook_url` optional: public URL; empty string clears it.
- `timezone`, `country` optional.
- `schedule_type` optional: `1` fixed interval or `2` Cron.
- `interval_seconds` optional: 60 to 2592000.
- `cron_expr` optional: five-field Cron.
- `selector`, `selector_type` optional; empty selector means the whole page.
- `diff_modes` optional: `auto`, `text`, or `json`.
- `retention_days` optional: 0 to 365.
- `headers` optional: serialized JSON object; empty string clears it.
- `mask_enabled`, `mask_exclude` optional.

Only supplied fields are changed. Changing `country`, `headers`, selector settings, diff mode, or masking clears the upstream baseline; the next check rebuilds it and is billed normally.

## Response

Success returns `success`, `code`, and `message`; there is no `data` field.

## Errors

- 400 `INVALID_REQUEST`
- 401 `INVALID_API_KEY`
- 404 task missing
- 500 `INTERNAL_ERROR`
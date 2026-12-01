# Web Monitor Records API

- Endpoint: `POST https://aiwebapi.dataify.com/watch/checks/list`
- Authorization: `Bearer <DATAIFY_API_TOKEN>`
- Content-Type: `application/json`

## Body

All fields are optional; send `{}` when no filter is needed.

- `job_id` integer/string: task ID; omit to query all records in the account.
- `check_status` integer: `1` baseline, `2` changed, `3` unchanged, `4` error.
- `start`, `end` integer: Unix-second range for `checked_at`; start must not exceed end.
- `page` integer: default 1, maximum 10000.
- `page_size` integer: default 10, maximum 100.

## Response

`data.list` is ordered by `checked_at` descending. Records include trigger type, check status, baseline/changed flags, diff summary, strategy, billing, webhook status, content-expiration state, result URL, diff URL, and timestamps. `data.total` is the total matching count.

## Errors

- 400 `INVALID_REQUEST`
- 401 `INVALID_API_KEY`
- 404 task or record missing
- 500 `INTERNAL_ERROR`
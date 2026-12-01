# Web Monitor List API

- Endpoint: `POST https://aiwebapi.dataify.com/watch/jobs/list`
- Authorization: `Bearer <DATAIFY_API_TOKEN>`
- Content-Type: `application/json`

## Body

All fields are optional; send `{}` when no filter is needed.

- `task_id` string: exact `mwj_` or `job_` ID.
- `keyword` string: exact task ID or fuzzy URL/webhook match.
- `url` string: fuzzy monitored URL filter.
- `webhook_url` string: fuzzy webhook filter.
- `status` integer: `1` normal, `2` paused, `3` failed.
- `time_field` string: `last_check_at`, `next_run_at`, or `created_at`. Default `created_at`.
- `start`, `end` integer: Unix seconds; start must not exceed end.
- `page` integer: default 1, maximum 10000.
- `page_size` integer: default 10, maximum 100.

## Response

`data.list` contains task configuration, status, last/next check times, errors, failure count, and accumulated point/credit costs. `data.total` is the total matching count. Results are ordered by task ID descending.

## Errors

- 400 `INVALID_REQUEST`
- 401 `INVALID_API_KEY`
- 500 `INTERNAL_ERROR`
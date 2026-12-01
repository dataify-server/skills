# Web Monitor Delete API

- Endpoint: `POST https://aiwebapi.dataify.com/watch/jobs/delete`
- Authorization: `Bearer <DATAIFY_API_TOKEN>`
- Content-Type: `application/json`

## Body

- `id` integer/string: required numeric task ID, `mwj_` platform ID, or `job_` upstream ID.

## Response

Success returns `success`, `code`, and `message`; there is no `data` field. Deletion is soft and historical records remain available.

## Errors

- 400 `INVALID_REQUEST`
- 401 `INVALID_API_KEY`
- 404 task missing or already deleted
- 409 `CHECK_OVERLAP` when a manual check is running
- 500 `INTERNAL_ERROR`

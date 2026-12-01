# Web Monitor Pause API

- Endpoint: `POST https://aiwebapi.dataify.com/watch/jobs/pause`
- Authorization: `Bearer <DATAIFY_API_TOKEN>`
- Content-Type: `application/json`

## Body

- `id` integer/string: required numeric task ID, `mwj_` platform ID, or `job_` upstream ID.

## Behavior

- Pauses the task with user-paused reason.
- The task does not resume automatically after account recharge.
- History and configuration are preserved.
- Pause/resume operations are limited to one change every three seconds per task.

## Errors

- 400 `INVALID_REQUEST`
- 401 `INVALID_API_KEY`
- 404 task missing or already deleted
- 429 `TOO_MANY_REQUESTS`
- 500 `INTERNAL_ERROR`

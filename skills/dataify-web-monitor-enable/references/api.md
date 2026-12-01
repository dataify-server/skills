# Web Monitor Enable API

- Endpoint: `POST https://aiwebapi.dataify.com/watch/jobs/resume`
- Authorization: `Bearer <DATAIFY_API_TOKEN>`
- Content-Type: `application/json`

## Body

- `id` integer/string: required numeric task ID, `mwj_` platform ID, or `job_` upstream ID.

## Behavior

- Resumes paused or failed tasks.
- Checks available balance before enabling.
- Sets status to normal and clears consecutive failures.
- Recalculates the next run without backfilling missed checks.
- Pause/resume operations are limited to one change every three seconds per task.

## Errors

- 400 `INVALID_REQUEST`
- 401 `INVALID_API_KEY`
- 402 `INSUFFICIENT_CREDITS`
- 404 task missing or already deleted
- 429 `TOO_MANY_REQUESTS`
- 500 `INTERNAL_ERROR`

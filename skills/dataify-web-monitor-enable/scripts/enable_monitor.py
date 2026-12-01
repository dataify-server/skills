#!/usr/bin/env python3
"""Resume a paused or failed Dataify web monitor task."""

from __future__ import annotations

import argparse
import sys

from web_monitor_client import (
    DEFAULT_REQUEST_TIMEOUT,
    emit_dry_run,
    normalize_job_id,
    post_json,
    resolve_base_url,
    resolve_token,
)

ENDPOINT = "/watch/jobs/resume"


def build_parser():
    parser = argparse.ArgumentParser(description="Resume a paused or failed Dataify web monitor task.")
    parser.add_argument("--id", required=True, help="Monitor task ID: numeric ID, mwj_ ID, or job_ ID.")
    parser.add_argument("--base-url", help="Gateway origin. Defaults to https://aiwebapi.dataify.com.")
    parser.add_argument("--request-timeout", type=int, default=DEFAULT_REQUEST_TIMEOUT)
    parser.add_argument("--dry-run", action="store_true", help="Print the request without sending it.")
    return parser


def build_payload(args):
    return {"id": normalize_job_id(args.id)}


def main():
    parser = build_parser()
    args = parser.parse_args()
    try:
        payload = build_payload(args)
        base_url = resolve_base_url(args.base_url, required=not args.dry_run)
        token = resolve_token()
        if args.dry_run:
            emit_dry_run(ENDPOINT, payload, base_url, token)
            return 0
        if not token:
            print("DATAIFY_API_TOKEN is not set. Configure it before calling the web monitor API.", file=sys.stderr)
            return 1
        return post_json(ENDPOINT, payload, base_url, token, args.request_timeout)
    except ValueError as exc:
        parser.error(str(exc))
    return 2


def _configure_utf8_output():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (AttributeError, ValueError):
                pass


if __name__ == "__main__":
    _configure_utf8_output()
    raise SystemExit(main())

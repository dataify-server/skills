#!/usr/bin/env python3
"""List Dataify web monitor tasks."""

from __future__ import annotations

import argparse
import sys

from web_monitor_client import (
    DEFAULT_REQUEST_TIMEOUT,
    emit_dry_run,
    post_json,
    resolve_base_url,
    resolve_token,
    validate_int_range,
)

ENDPOINT = "/watch/jobs/list"


def build_parser():
    parser = argparse.ArgumentParser(description="List Dataify web monitor tasks.")
    parser.add_argument("--task-id", help="Exact mwj_ or job_ task ID.")
    parser.add_argument("--keyword", help="Task ID or fuzzy URL/webhook keyword.")
    parser.add_argument("--url", help="Fuzzy monitored URL filter.")
    parser.add_argument("--webhook-url", help="Fuzzy webhook URL filter.")
    parser.add_argument("--status", type=int, choices=(1, 2, 3), help="1 normal, 2 paused, 3 failed.")
    parser.add_argument("--time-field", choices=("last_check_at", "next_run_at", "created_at"))
    parser.add_argument("--start", type=int, help="Unix seconds lower bound.")
    parser.add_argument("--end", type=int, help="Unix seconds upper bound.")
    parser.add_argument("--page", type=int, help="Page number, 1 to 10000.")
    parser.add_argument("--page-size", type=int, help="Page size, 1 to 100.")
    parser.add_argument("--base-url", help="Gateway origin. Defaults to https://aiwebapi.dataify.com.")
    parser.add_argument("--request-timeout", type=int, default=DEFAULT_REQUEST_TIMEOUT)
    parser.add_argument("--dry-run", action="store_true", help="Print the request without sending it.")
    return parser


def build_payload(args):
    validate_int_range("page", args.page, 1, 10000)
    validate_int_range("page_size", args.page_size, 1, 100)
    if args.start is not None and args.end is not None and args.start > args.end:
        raise ValueError("start must be less than or equal to end.")
    payload = {}
    for key in ("task_id", "keyword", "url", "webhook_url", "status", "time_field", "start", "end", "page", "page_size"):
        value = getattr(args, key)
        if value is not None:
            payload[key] = value
    return payload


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

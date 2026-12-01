#!/usr/bin/env python3
"""List Dataify web monitor execution records."""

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
    validate_int_range,
)

ENDPOINT = "/watch/checks/list"


def build_parser():
    parser = argparse.ArgumentParser(description="List Dataify web monitor execution records.")
    parser.add_argument("--job-id", help="Optional monitor task ID; omit to query all account records.")
    parser.add_argument("--check-status", type=int, choices=(1, 2, 3, 4), help="1 baseline, 2 changed, 3 unchanged, 4 error.")
    parser.add_argument("--start", type=int, help="Unix seconds lower bound for checked_at.")
    parser.add_argument("--end", type=int, help="Unix seconds upper bound for checked_at.")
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
    if args.job_id:
        payload["job_id"] = normalize_job_id(args.job_id)
    for key in ("check_status", "start", "end", "page", "page_size"):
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

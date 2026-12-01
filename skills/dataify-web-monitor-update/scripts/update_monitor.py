#!/usr/bin/env python3
"""Update a Dataify web monitor task."""

from __future__ import annotations

import argparse
import sys

from web_monitor_client import (
    DEFAULT_REQUEST_TIMEOUT,
    emit_dry_run,
    normalize_job_id,
    normalize_public_url,
    parse_headers_json,
    post_json,
    resolve_base_url,
    resolve_token,
    validate_country,
    validate_cron,
    validate_int_range,
)

ENDPOINT = "/watch/jobs/update"


def build_parser():
    parser = argparse.ArgumentParser(description="Update a Dataify web monitor task.")
    parser.add_argument("--id", required=True, help="Monitor task ID: numeric ID, mwj_ ID, or job_ ID.")
    parser.add_argument("--url", help="Original monitored URL. The API rejects changing it.")
    parser.add_argument("--webhook-url", help="Webhook URL; pass an empty string to clear it.")
    parser.add_argument("--timezone", help="IANA timezone.")
    parser.add_argument("--country", help="Two-letter country code.")
    parser.add_argument("--schedule-type", type=int, choices=(1, 2), help="1 fixed interval, 2 Cron.")
    parser.add_argument("--interval-seconds", type=int, help="60 to 2592000.")
    parser.add_argument("--cron-expr", help="Five-field Cron expression.")
    parser.add_argument("--selector", help="CSS or XPath selector; pass an empty string for the whole page.")
    parser.add_argument("--selector-type", choices=("css", "xpath"))
    parser.add_argument("--diff-modes", choices=("auto", "text", "json"))
    parser.add_argument("--retention-days", type=int, help="0 to 365.")
    parser.add_argument("--headers-json", help="JSON object string; pass an empty string to clear it.")
    parser.add_argument("--mask-enabled", type=int, choices=(0, 1))
    parser.add_argument("--mask-exclude", help="Masking exclusions; pass an empty string to clear it.")
    parser.add_argument("--base-url", help="Gateway origin. Defaults to https://aiwebapi.dataify.com.")
    parser.add_argument("--request-timeout", type=int, default=DEFAULT_REQUEST_TIMEOUT)
    parser.add_argument("--dry-run", action="store_true", help="Print the request without sending it.")
    return parser


def build_payload(args):
    validate_int_range("interval_seconds", args.interval_seconds, 60, 2592000)
    validate_int_range("retention_days", args.retention_days, 0, 365)
    payload = {"id": normalize_job_id(args.id)}
    if args.url is not None:
        payload["url"] = normalize_public_url(args.url)
    if args.webhook_url is not None:
        payload["webhook_url"] = normalize_public_url(args.webhook_url, allow_empty=True)
    if args.timezone is not None:
        payload["timezone"] = args.timezone.strip()
    country = validate_country(args.country)
    if country is not None:
        payload["country"] = country
    if args.schedule_type is not None:
        payload["schedule_type"] = args.schedule_type
    if args.interval_seconds is not None:
        payload["interval_seconds"] = args.interval_seconds
    if args.cron_expr is not None:
        payload["cron_expr"] = validate_cron(args.cron_expr)
    if args.selector is not None:
        payload["selector"] = args.selector
    if args.selector_type is not None:
        payload["selector_type"] = args.selector_type
    if args.diff_modes is not None:
        payload["diff_modes"] = args.diff_modes
    if args.retention_days is not None:
        payload["retention_days"] = args.retention_days
    headers = parse_headers_json(args.headers_json)
    if headers is not None:
        payload["headers"] = headers
    if args.mask_enabled is not None:
        payload["mask_enabled"] = args.mask_enabled
    if args.mask_exclude is not None:
        payload["mask_exclude"] = args.mask_exclude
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

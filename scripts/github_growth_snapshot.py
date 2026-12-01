#!/usr/bin/env python3
"""Collect a privacy-safe GitHub growth snapshot for Dataify Skills."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


API_ROOT = "https://api.github.com"


def api_get(path: str, token: str) -> tuple[object | None, str | None]:
    request = urllib.request.Request(
        API_ROOT + path,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "dataify-skills-growth-snapshot",
            **({"Authorization": f"Bearer {token}"} if token else {}),
        },
    )
    last_error = ""
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                return json.loads(response.read().decode("utf-8")), None
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")[:300]
            if exc.code < 500 or attempt == 1:
                return None, f"HTTP {exc.code}: {body}"
            last_error = f"HTTP {exc.code}: {body}"
        except (urllib.error.URLError, TimeoutError, ValueError) as exc:
            last_error = str(exc)
            if attempt == 1:
                break
        time.sleep(1)
    return None, last_error

def collect(repo: str, token: str) -> dict:
    repo_q = urllib.parse.quote(repo, safe="/")
    snapshot: dict = {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "repository": repo,
        "metrics": {},
        "traffic": {},
        "errors": [],
    }

    repo_data, error = api_get(f"/repos/{repo_q}", token)
    if error:
        snapshot["errors"].append({"metric": "repository", "error": error})
    else:
        snapshot["metrics"]["public"] = {
            "stars": repo_data.get("stargazers_count", 0),
            "forks": repo_data.get("forks_count", 0),
            "watchers": repo_data.get("subscribers_count", 0),
            "open_issues": repo_data.get("open_issues_count", 0),
            "size_kb": repo_data.get("size", 0),
            "default_branch": repo_data.get("default_branch"),
        }

    releases, error = api_get(f"/repos/{repo_q}/releases?per_page=100", token)
    if error:
        snapshot["errors"].append({"metric": "releases", "error": error})
    else:
        snapshot["metrics"]["releases"] = {
            "count": len(releases),
            "latest": releases[0].get("tag_name") if releases else None,
            "latest_published_at": releases[0].get("published_at") if releases else None,
        }

    tags, error = api_get(f"/repos/{repo_q}/tags?per_page=100", token)
    if error:
        snapshot["errors"].append({"metric": "tags", "error": error})
    else:
        snapshot["metrics"]["tags"] = {"count": len(tags)}

    contributors, error = api_get(f"/repos/{repo_q}/contributors?per_page=100", token)
    if error:
        snapshot["errors"].append({"metric": "contributors", "error": error})
    else:
        snapshot["metrics"]["contributors"] = {
            "count": len(contributors),
            "logins": [item.get("login") for item in contributors[:20]],
        }

    traffic_endpoints = {
        "views": f"/repos/{repo_q}/traffic/views?per=day",
        "clones": f"/repos/{repo_q}/traffic/clones?per=day",
        "referrers": f"/repos/{repo_q}/traffic/referrers",
        "popular_paths": f"/repos/{repo_q}/traffic/popular/paths",
    }
    for name, endpoint in traffic_endpoints.items():
        data, error = api_get(endpoint, token)
        if error:
            snapshot["errors"].append({"metric": name, "error": error})
        else:
            snapshot["traffic"][name] = data

    return snapshot


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "dataify-server/skills"))
    parser.add_argument("--output", type=Path, default=Path("growth-snapshot.json"))
    parser.add_argument("--token-env", default="GITHUB_TOKEN")
    args = parser.parse_args()

    token = os.environ.get(args.token_env, "").strip()
    snapshot = collect(args.repo, token)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    metrics = snapshot.get("metrics", {})
    public = metrics.get("public", {})
    print(
        "wrote {output} | stars={stars} forks={forks} releases={releases} contributors={contributors}".format(
            output=args.output,
            stars=public.get("stars", "?"),
            forks=public.get("forks", "?"),
            releases=metrics.get("releases", {}).get("count", "?"),
            contributors=metrics.get("contributors", {}).get("count", "?"),
        )
    )
    if snapshot["errors"]:
        print(f"recorded {len(snapshot['errors'])} API limitations; see the JSON for details", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
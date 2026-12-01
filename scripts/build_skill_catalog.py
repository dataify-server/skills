#!/usr/bin/env python3
"""Build the machine-readable skill catalog and human-readable skill index."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
CATALOG_PATH = ROOT / "config" / "skill-catalog.json"
INDEX_PATH = ROOT / "docs" / "skill-index.md"

CATEGORY_ORDER = [
    "AI Web",
    "Business Intelligence",
    "Web Monitoring",
    "Dataify Workflows",
    "Platform Scrapers",
    "SERP",
    "Other",
]

RECOMMENDED = [
    ("dataify-router", "Start here when a request mixes search, scraping, monitoring, or structured data."),
    ("ai-web-search", "Search the web, news, shopping, and scholarly sources in one agent-native interface."),
    ("ai-web-extract", "Turn a known public page into Markdown, HTML, clean HTML, or links."),
    ("scraper-amazon-product", "Collect structured Amazon product data by ASIN, URL, keyword, or category."),
    ("dataify-competitive-intelligence", "Turn multi-source evidence into a competitor comparison or battlecard."),
    ("dataify-web-monitor-create", "Create recurring page or brand monitoring jobs with change detection."),
]

BUSINESS_INTELLIGENCE = {
    "dataify-brand-monitoring",
    "dataify-competitive-intelligence",
    "dataify-lead-intelligence",
    "dataify-live-research",
    "dataify-price-intelligence",
    "dataify-review-intelligence",
    "dataify-seo-audit",
}


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.DOTALL)
    if not match:
        return {}
    frontmatter = match.group(1)
    result: dict[str, str] = {}
    for key in ("name", "description"):
        value_match = re.search(rf"^{re.escape(key)}:\s*(.*)$", frontmatter, re.MULTILINE)
        if not value_match:
            continue
        value = value_match.group(1).strip()
        if value in {"|", ">"}:
            start = value_match.end()
            continuation = frontmatter[start:].splitlines()
            parts: list[str] = []
            for line in continuation:
                if line.strip() and not line.startswith((" ", "\t")):
                    break
                parts.append(line.strip())
            value = " ".join(part for part in parts if part)
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        result[key] = value.strip()
    return result


def category_for(folder: str) -> str:
    if folder.startswith("ai-web-"):
        return "AI Web"
    if folder.startswith("dataify-web-monitor-"):
        return "Web Monitoring"
    if folder in BUSINESS_INTELLIGENCE:
        return "Business Intelligence"
    if folder.startswith("dataify-"):
        return "Dataify Workflows"
    if folder.startswith("scraper-"):
        return "Platform Scrapers"
    if folder.startswith("serp-"):
        return "SERP"
    return "Other"


def build_catalog() -> dict:
    skills = []
    seen_names: dict[str, str] = {}
    for skill_dir in sorted((ROOT / "skills").iterdir()):
        skill_file = skill_dir / "SKILL.md"
        if not skill_dir.is_dir() or not skill_file.exists():
            continue
        frontmatter = parse_frontmatter(skill_file.read_text(encoding="utf-8-sig"))
        name = frontmatter.get("name", "").strip()
        description = frontmatter.get("description", "").strip()
        if not name:
            raise ValueError(f"{skill_file}: missing frontmatter name")
        if name in seen_names:
            raise ValueError(f"{skill_file}: duplicate skill name also used by {seen_names[name]}")
        seen_names[name] = str(skill_file.relative_to(ROOT))
        scripts_dir = skill_dir / "scripts"
        skills.append(
            {
                "name": name,
                "folder": skill_dir.name,
                "category": category_for(skill_dir.name),
                "description": description,
                "path": skill_file.relative_to(ROOT).as_posix(),
                "has_chinese": (skill_dir / "SKILL.zh-CN.md").exists(),
                "has_scripts": scripts_dir.is_dir(),
                "script_count": len(list(scripts_dir.glob("*.py"))) if scripts_dir.is_dir() else 0,
                "has_agent_config": (skill_dir / "agents" / "openai.yaml").exists(),
            }
        )

    skills.sort(key=lambda item: (CATEGORY_ORDER.index(item["category"]), item["name"]))
    category_counts: dict[str, int] = {}
    for skill in skills:
        category_counts[skill["category"]] = category_counts.get(skill["category"], 0) + 1
    return {
        "schema_version": 1,
        "generated_by": "scripts/build_skill_catalog.py",
        "skill_count": len(skills),
        "categories": [
            {"name": category, "count": category_counts[category]}
            for category in CATEGORY_ORDER
            if category_counts.get(category)
        ],
        "skills": skills,
    }


def escape_table(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def render_index(catalog: dict) -> str:
    lines = [
        "# Dataify Skill Index",
        "",
        "> Generated from `skills/*/SKILL.md` by `python3 scripts/build_skill_catalog.py`.",
        "> Do not edit this file manually; run the generator after changing a skill description.",
        "",
        f"**{catalog['skill_count']} skills** across **{len(catalog['categories'])} categories**.",
        "",
        "[English README](../README.md) | [中文 README](../README.zh-CN.md)",
        "",
        "## Categories",
        "",
        "| Category | Skills |",
        "|---|---:|",
    ]
    for category in catalog["categories"]:
        lines.append(f"| {category['name']} | {category['count']} |")

    lines += [
        "",
        "## Recommended starting points",
        "",
        "| Skill | Use it for |",
        "|---|---|",
    ]
    for name, reason in RECOMMENDED:
        lines.append(f"| [`{name}`](../skills/{name}) | {escape_table(reason)} |")

    for category in CATEGORY_ORDER:
        group = [skill for skill in catalog["skills"] if skill["category"] == category]
        if not group:
            continue
        lines += [
            "",
            f"## {category}",
            "",
            "| Skill | Description | Docs |",
            "|---|---|---|",
        ]
        for skill in group:
            docs = f"[EN](../{skill['path']})"
            if skill["has_chinese"]:
                zh_path = skill["path"].replace("SKILL.md", "SKILL.zh-CN.md")
                docs += f" · [中文](../{zh_path})"
            lines.append(
                f"| [`{skill['name']}`](../skills/{skill['folder']}) | "
                f"{escape_table(skill['description'])} | {docs} |"
            )

    lines += [
        "",
        "## Maintenance",
        "",
        "```bash",
        "python3 scripts/build_skill_catalog.py",
        "python3 scripts/build_skill_catalog.py --check",
        "```",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated files are stale.")
    args = parser.parse_args()

    catalog = build_catalog()
    catalog_text = json.dumps(catalog, ensure_ascii=False, indent=2) + "\n"
    index_text = render_index(catalog)

    if args.check:
        stale = []
        if not CATALOG_PATH.exists() or CATALOG_PATH.read_text(encoding="utf-8") != catalog_text:
            stale.append(CATALOG_PATH.relative_to(ROOT).as_posix())
        if not INDEX_PATH.exists() or INDEX_PATH.read_text(encoding="utf-8") != index_text:
            stale.append(INDEX_PATH.relative_to(ROOT).as_posix())
        if stale:
            print("ERROR stale generated files: " + ", ".join(stale), file=sys.stderr)
            print("Run: python3 scripts/build_skill_catalog.py", file=sys.stderr)
            return 1
        print(f"OK: skill catalog is current ({catalog['skill_count']} skills)")
        return 0

    CATALOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    CATALOG_PATH.write_text(catalog_text, encoding="utf-8", newline="\n")
    INDEX_PATH.write_text(index_text, encoding="utf-8", newline="\n")
    print(f"Wrote {CATALOG_PATH.relative_to(ROOT)} and {INDEX_PATH.relative_to(ROOT)} ({catalog['skill_count']} skills)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
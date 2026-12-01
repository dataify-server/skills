# Dataify Skills for AI Agents

**Give Claude Code, Codex, Cursor, and other AI agents reliable web search, scraping, monitoring, and structured data extraction.**

[English](README.md) | [简体中文](README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/Skills-89-brightgreen.svg)](docs/skill-index.md)
[![Providers](https://img.shields.io/badge/Providers-25+-orange.svg)](#whats-inside)
[![MCP Tools](https://img.shields.io/badge/MCP_Tools-25+-purple.svg)](#mcp-server)
[![Release](https://img.shields.io/github/v/release/dataify-server/skills?display_name=tag&sort=semver)](https://github.com/dataify-server/skills/releases)
[![Skill validation](https://github.com/dataify-server/skills/actions/workflows/skill-validation.yml/badge.svg)](https://github.com/dataify-server/skills/actions/workflows/skill-validation.yml)

[Quick Start](#quick-start) | [Use Cases](#use-cases) | [Skill Index](docs/skill-index.md) | [MCP Server](#mcp-server) | [Agent Onboarding](#agent-onboarding) | [Documentation](#documentation)

## What This Is

Dataify Skills is a collection of **89 agent-ready skills** that connect AI agents to the web:

- Search Google, Bing, Yandex, DuckDuckGo, news, shopping, and scholarly sources.
- Extract clean Markdown, HTML, or links from public pages.
- Scrape structured data from Amazon, LinkedIn, Instagram, TikTok, YouTube, X, Reddit, and more.
- Monitor pages, brands, prices, reviews, and competitors over time.
- Orchestrate the same capabilities through Dataify's MCP server.

It works as a skill bundle for Claude Code, Codex, Cursor, and other MCP-compatible agents.

## Use Cases

### 1. Research a market or competitor

```text
Compare Notion and Coda pricing, reviews, and recent positioning.
Create a cited battlecard with the strongest evidence and open questions.
```

The agent routes to `dataify-router`, gathers search and page evidence, then uses `dataify-competitive-intelligence` to produce the brief.

### 2. Collect structured data

```text
Collect Amazon product details for these ASINs and return a normalized JSON table.
```

Use `scraper-amazon-product` for structured collection and `dataify-task-operations` for asynchronous task monitoring.

### 3. Monitor changes over time

```text
Watch this pricing page daily and tell me when the public offer changes.
```

Use `dataify-web-monitor-create` to create the monitor and `dataify-web-monitor-records` to inspect change history.

## Quick Start

### macOS / Linux

```bash
curl -fsSL https://raw.githubusercontent.com/dataify-server/skills/main/install.sh | bash
```

The installer clones the repository, sets `DATAIFY_SKILLS_DIR`, and optionally stores your API token.

### Windows PowerShell

```powershell
$SkillRoot = Join-Path $HOME ".dataify\skills"
git clone https://github.com/dataify-server/skills.git $SkillRoot
$env:DATAIFY_SKILLS_DIR = $SkillRoot
```

For repeated installs, keep `DATAIFY_SKILLS_DIR` set to the stable install location and update the clone with `git -C $SkillRoot pull --ff-only`.

### Set Your API Token

Create or copy a token from the [Dataify Dashboard](https://dashboard.dataify.com/login?utm_source=github&utm_medium=readme&utm_campaign=skills).

```bash
export DATAIFY_API_TOKEN="your-api-token"
export AI_WEB_API_BASE_URL="https://aiwebapi.dataify.com"  # optional; this is the default
```

```powershell
$env:DATAIFY_API_TOKEN = "your-api-token"
$env:AI_WEB_API_BASE_URL = "https://aiwebapi.dataify.com"  # optional; this is the default
```

New accounts receive **50 free credits**, enough for about **6,000 trial results**, valid for **7 days**. Only successful requests are billed.

### Verify Without Spending Credits

```bash
python3 "$DATAIFY_SKILLS_DIR/skills/ai-web-search/scripts/search.py" \
  news --query "OpenAI" --max-results 1 --dry-run
```

If the dry run prints a request payload with `Bearer <redacted>`, the skill is installed and can see your token.

## Works With

| Client | Skill files | MCP server | Notes |
|---|---:|---:|---|
| Claude Code | Yes | Yes | Use `DATAIFY_SKILLS_DIR` or register the three AI Web skills. |
| Codex | Yes | Yes | Install at a stable path and restart the agent. |
| Cursor | Yes | Yes | Use the MCP setup script or configure the endpoint manually. |
| Windsurf | Yes | Yes | Use the MCP setup script or configure the endpoint manually. |
| Other MCP clients | Yes | Yes | Point the client at the Dataify MCP endpoint. |

## Popular Starting Points

| Need | Start with |
|---|---|
| Route a broad data-collection request | [`dataify-router`](skills/dataify-router/SKILL.md) |
| Search web, news, shopping, or scholar | [`ai-web-search`](skills/ai-web-search/SKILL.md) |
| Extract a known page | [`ai-web-extract`](skills/ai-web-extract/SKILL.md) |
| Collect Amazon product data | [`scraper-amazon-product`](skills/scraper-amazon-product/SKILL.md) |
| Build a competitor battlecard | [`dataify-competitive-intelligence`](skills/dataify-competitive-intelligence/SKILL.md) |
| Create a recurring web monitor | [`dataify-web-monitor-create`](skills/dataify-web-monitor-create/SKILL.md) |

See the full generated catalog: **[Skill Index](docs/skill-index.md)**.

## What's Inside

| Area | Skills | Examples |
|---|---:|---|
| AI Web | 3 | Search, extract, map |
| Business Intelligence | 7 | Competitive, price, review, lead, brand, SEO, live research |
| Web Monitoring | 7 | Create, list, update, pause, enable, delete, records |
| Dataify Workflows | 9 | Routing, task operations, MCP, onboarding, best practices |
| Platform Scrapers | 38 | Amazon, LinkedIn, Instagram, TikTok, YouTube, X, Reddit, eBay, Walmart |
| SERP | 25 | Google, Bing, Yandex, DuckDuckGo and vertical search |

## Documentation

- [Skill Index](docs/skill-index.md) — every skill, grouped by category
- [Install Guide](INSTALL.md) | [安装指南](INSTALL.zh-CN.md)
- [MCP Server](#mcp-server) — endpoint, presets, and manual configuration
- [API Documentation](https://doc.dataify.com?utm_source=github&utm_medium=readme&utm_campaign=skills) — full Dataify reference
- [Growth Metrics](docs/growth-metrics.md) — how maintainers track discovery, installation, and activation

If this project saves you time, consider starring the repository so more agents and builders can find it.

## Agent Onboarding

When an AI agent first interacts with Dataify Skills, follow this routing to find the right path:

For outcome-level requests that do not name a specific API, start with `dataify-router`. For asynchronous Builder task IDs, continue with `dataify-task-operations` instead of treating submission as completed delivery.

For a guided first run, use [dataify-agent-onboarding](skills/dataify-agent-onboarding/). It detects the current platform, checks token presence without printing it, recommends one integration path, and preserves the user's original goal.

### Path A: MCP Server (Recommended)

For AI agents using Claude Desktop, Cursor, Windsurf, or any MCP-compatible client — connect via the MCP Server for the most seamless experience.

> Jump to [MCP Server](#mcp-server)

### Path B: Script Execution

For direct script execution and automation — use the Python scripts in each skill directory.

> Jump to [Quick Start](#quick-start)

### Path C: Skills Reference

For browsing available capabilities and finding the right skill for your task.

> Jump to [Skill Catalog](#skill-catalog)

### Path D: REST API

For no-install, direct API integration — call Dataify APIs directly.

> Visit [API Documentation](https://doc.dataify.com?utm_source=github)

## MCP Server

Dataify provides a native **MCP (Model Context Protocol)** server, allowing AI agents like Claude, Cursor, Windsurf, and other MCP-compatible clients to directly call Dataify tools.

### MCP Endpoint

```
https://mcp.dataify.com/mcp?token=YOUR_API_TOKEN&tools=TOOL_LIST
```

### Supported MCP Tools (25)

| Category | Tools | Description |
|----------|-------|-------------|
| **Account** | `user_info` | Query account info and API usage |
| **Web Unlocker** | `web_unlocker` | Scrape any URL as clean content, bypass bot detection |
| **SERP** | `google_serp`, `bing_serp`, `yandex_serp`, `duckduckgo_serp` | Structured search engine results across 4 engines |
| **E-Commerce** | `amazon`, `ebay`, `walmart` | Product data, pricing, reviews, seller info |
| **Social Media** | `facebook`, `instagram`, `tiktok`, `twitter`, `linkedin`, `reddit` | Profiles, posts, comments, followers |
| **Video** | `youtube` | Videos, channels, comments, transcripts, downloads |
| **Search & Maps** | `google` | Google Maps details, reviews, shopping |
| **Travel** | `booking`, `airbnb` | Hotel listings, property data |
| **Jobs & Business** | `indeed`, `glassdoor`, `crunchbase` | Job listings, company profiles, funding data |
| **Developer** | `github`, `google_play_store` | Repository info, app store reviews |
| **Real Estate** | `zillow` | Property listings and data |

### One-line Setup (Recommended)

```bash
curl -fsSL https://raw.githubusercontent.com/dataify-server/skills/main/setup-mcp.sh | bash
```

The script will:
1. Prompt for your API token
2. Let you choose a tool preset (All / Lightweight / Social Media / E-Commerce / Research / Custom)
3. Auto-detect your AI client (Claude Desktop / Cursor / Windsurf)
4. Write the MCP config automatically

You can also select the client and tools non-interactively. Set the token in the environment so it is not exposed in shell history or the process list:

```bash
# macOS / Linux
DATAIFY_API_TOKEN="$DATAIFY_API_TOKEN" bash setup-mcp.sh --client claude

# Load only specific tools
bash setup-mcp.sh --tools "google_serp,amazon,youtube"
```

### Manual Setup

#### Configure in Claude Desktop

Add to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "dataify": {
      "url": "https://mcp.dataify.com/mcp?token=YOUR_API_TOKEN&tools=user_info,web_unlocker,google_serp,yandex_serp,duckduckgo_serp,bing_serp,amazon,youtube,facebook,instagram,reddit,walmart,google,booking,indeed,airbnb,google_play_store,github,tiktok,linkedin,glassdoor,twitter,crunchbase,zillow,ebay"
    }
  }
}
```

#### Configure in Cursor / Windsurf

Go to **Settings > MCP**, click **Add new MCP server**, select type **sse**, and enter the URL above.

### Selective Tool Loading

Load only the tools you need by customizing the `tools` parameter:

```bash
# Only SERP tools
https://mcp.dataify.com/mcp?token=YOUR_API_TOKEN&tools=google_serp,bing_serp,yandex_serp,duckduckgo_serp

# Only social media tools
https://mcp.dataify.com/mcp?token=YOUR_API_TOKEN&tools=facebook,instagram,tiktok,twitter,linkedin,reddit

# Only e-commerce tools
https://mcp.dataify.com/mcp?token=YOUR_API_TOKEN&tools=amazon,ebay,walmart

# Web Unlocker + SERP (lightweight)
https://mcp.dataify.com/mcp?token=YOUR_API_TOKEN&tools=web_unlocker,google_serp
```

## Data Sources

Dataify provides pre-built data extraction for 25+ platforms, accessible via MCP tools, Python scripts, or REST API.

### E-Commerce

| Platform | Data Types | Access |
|----------|-----------|--------|
| **Amazon** | Products, reviews, sellers, global products, product lists | MCP + Scripts |
| **eBay** | Product listings | MCP + Scripts |
| **Walmart** | Product listings | MCP + Scripts |

### Social Media

| Platform | Data Types | Access |
|----------|-----------|--------|
| **Instagram** | Profiles, comments, Reels | MCP + Scripts |
| **Facebook** | Posts, comments, profiles, events | MCP + Scripts |
| **TikTok** | Comments | MCP + Scripts |
| **Twitter/X** | Profiles | MCP + Scripts |
| **LinkedIn** | Company information | MCP + Scripts |
| **Reddit** | Posts, comments | MCP + Scripts |

### Search Engines (SERP)

| Engine | Verticals | Access |
|--------|----------|--------|
| **Google** | Web, AI Mode, Images, Videos, News, Maps, Shopping, Scholar, Finance, Flights, Hotels, Jobs, Lens, Local, Patents, Play, Trends (17) | MCP + Scripts |
| **Bing** | Web, Images, Videos, News, Shopping, Maps (6) | MCP + Scripts |
| **DuckDuckGo** | Web search | MCP + Scripts |
| **Yandex** | Web search | MCP + Scripts |

### Video

| Platform | Data Types | Access |
|----------|-----------|--------|
| **YouTube** | Videos, comments, profiles, transcripts, video download, audio download, video info | MCP + Scripts |

### Travel & Hospitality

| Platform | Data Types | Access |
|----------|-----------|--------|
| **Booking.com** | Hotel listings | MCP + Scripts |
| **Airbnb** | Property listings by search URL | MCP + Scripts |

### Jobs & Business

| Platform | Data Types | Access |
|----------|-----------|--------|
| **Indeed** | Job listings, company info | MCP + Scripts |
| **Glassdoor** | Company profiles | MCP + Scripts |
| **Crunchbase** | Company profiles | MCP + Scripts |

### Developer & Apps

| Platform | Data Types | Access |
|----------|-----------|--------|
| **GitHub** | Repository information | MCP + Scripts |
| **Google Play Store** | App reviews | MCP + Scripts |

### Real Estate

| Platform | Data Types | Access |
|----------|-----------|--------|
| **Zillow** | Property data | MCP |

### Maps & Local

| Platform | Data Types | Access |
|----------|-----------|--------|
| **Google Maps** | Place details, reviews | Scripts |
| **Google Shopping** | Product search by keyword | Scripts |

## Business Intelligence

Use business-level Skills when the requested deliverable is an analysis or decision rather than one platform's raw records:

| Business outcome | Skill | Example request |
| --- | --- | --- |
| Competitor strategy | `dataify-competitive-intelligence` | Compare Dataify and Bright Data and recommend priorities. |
| Price decision | `dataify-price-intelligence` | Compare the same headphones across marketplaces and flag price anomalies. |
| Voice of customer | `dataify-review-intelligence` | Find repeated complaints across reviews and prioritize product fixes. |
| Prospect companies | `dataify-lead-intelligence` | Find US AI startups hiring data engineers and rank ICP fit. |
| Brand reputation | `dataify-brand-monitoring` | Monitor recent Dataify mentions and surface material reputation risks. |

### Competitive Intelligence

Use the independent [dataify-competitive-intelligence](skills/dataify-competitive-intelligence/) workflow to turn a business question into a scoped, sourced comparison. It discovers and classifies sources, routes them to search, Web Unlocker, or dedicated scrapers, preserves resumable evidence, and produces evidence-linked Markdown, JSON, and CSV outputs. It also supports bounded incremental snapshot comparison for recurring monitoring.

Quick request:

```text
Compare Dataify with Bright Data for an engineering team choosing a web-data provider. Cover product scope, developer workflow, public pricing, and review themes from the last 12 months. Cite current evidence and recommend the top three actions.
```

The lower-level examples below remain useful when you want to run an individual collection step directly.

## Agent and Developer Workflows

| Outcome | Skill | What it delivers |
| --- | --- | --- |
| First successful Dataify action | [dataify-agent-onboarding](skills/dataify-agent-onboarding/) | Platform-aware setup, safe token verification, and path selection |
| MCP client setup or repair | [dataify-mcp](skills/dataify-mcp/) | Minimal presets and non-destructive configuration merge |
| Current multi-source brief | [dataify-live-research](skills/dataify-live-research/) | Bounded discovery, evidence capture, citations, and resumable state |
| Technical/on-page SEO audit | [dataify-seo-audit](skills/dataify-seo-audit/) | Crawl and page findings with evidence and prioritized fixes |
| Custom public-page extraction | [dataify-scraper-builder](skills/dataify-scraper-builder/) | Prebuilt routing check, site profile, extraction spec, and runnable starter |
| Integration implementation review | [dataify-api-best-practices](skills/dataify-api-best-practices/) | Auth, retry, task lifecycle, output, and safety audit |

### Competitor Snapshot

Combine multiple skills to build a comprehensive competitor profile:

```bash
# 1. Search for competitor information
python3 skills/serp-google-search/scripts/google_search.py \
  --params-json '{"q":"competitor_name site:crunchbase.com OR site:linkedin.com"}'

# 2. Scrape their website for positioning and pricing
python3 skills/dataify-web-unlocker/scripts/invoke-dataify-web-unlocker.py \
  --url "https://competitor.com/pricing"

# 3. Collect their product reviews on Amazon
python3 skills/scraper-amazon-comment/scripts/submit_amazon_comment.py \
  --asin "B0XXXXXXXX"
```

### Analysis Modules

| Module | Skills Used | Output |
|--------|------------|--------|
| **Competitor Profiling** | Google SERP + Web Unlocker + Crunchbase | Company overview, funding, team, positioning |
| **Price Monitoring** | Amazon + eBay + Walmart + Google Shopping | Cross-platform price comparison |
| **Review Mining** | Amazon Comments + Google Maps Reviews + Instagram | Customer sentiment analysis |
| **Hiring Signal Analysis** | Indeed + Glassdoor + LinkedIn | Strategic intent from job postings |
| **Content & SEO** | Google SERP + Web Unlocker | Search positioning, content strategy |
| **Market Landscape** | Google SERP + Crunchbase | Discover and categorize market players |

### MCP-Powered Analysis

With the MCP Server, AI agents can autonomously chain these tools:

```
User: "Analyze the competitive landscape for [product category]"

Agent workflow:
1. google_serp → Find top competitors
2. web_unlocker → Scrape competitor websites for features & pricing
3. amazon → Collect product data and reviews
4. indeed → Check hiring patterns for strategic signals
5. Synthesize → Generate competitive analysis report
```

## Skill Catalog

The complete catalog is generated from each `SKILL.md` and grouped by category:

- **[Full Skill Index](docs/skill-index.md)** — all 89 skills with descriptions and documentation links
- **[Machine-readable catalog](config/skill-catalog.json)** — metadata for tooling and routing

The index is regenerated with:

```bash
python3 scripts/build_skill_catalog.py
python3 scripts/build_skill_catalog.py --check
```

## Best Practices

### Web Unlocker

Use the Web Unlocker for any URL that isn't covered by a dedicated skill:

```python
# Scrape any webpage as clean content
python3 skills/dataify-web-unlocker/scripts/invoke-dataify-web-unlocker.py \
  --url "https://example.com/page"
```

**When to use:**
- Target site has no dedicated skill
- You need raw HTML or rendered content
- Site uses JavaScript rendering, CAPTCHAs, or bot detection

### SERP API

Use SERP skills for search engine results with structured JSON output:

```python
# Google search with location targeting
python3 skills/serp-google-search/scripts/google_search.py \
  --params-json '{"q":"AI trends","gl":"us","hl":"en","num":20}'
```

**Best practices:**
- Use `gl` (country) and `hl` (language) for geo-targeted results
- Use `num` to control result count
- Combine with Web Unlocker to scrape the actual pages from search results

### Scraper API

Use Scraper skills for structured data extraction with async task management:

```python
# Submit a batch task; Dataify Skills then monitor it and return the final result
python3 skills/scraper-amazon-product/scripts/submit_amazon_product.py \
  --keyword "wireless headphones" --count 100
```

**Best practices:**
- Submit once, monitor the returned task ID, and download the final result automatically
- Use submission-only or `--no-wait` behavior only when you explicitly need the task ID without waiting
- Default monitoring waits up to 10 minutes; media and clearly high-volume tasks use a 30-minute profile
- A local monitoring timeout never resubmits or cancels the remote task; resume with the same task ID
- Use for bulk data collection (100+ items)
- Results are delivered as structured JSON

### Skill Selection Guide

| I want to... | Use this |
|--------------|----------|
| Scrape any webpage | `dataify-web-unlocker` |
| Search Google/Bing/etc. | `serp-google-search` / `serp-bing-search` |
| Get Amazon products | `scraper-amazon-product` or MCP `amazon` tool |
| Collect social media data | `scraper-instagram-*` / `scraper-facebook-*` or MCP tool |
| Build a custom scraper | [dataify-scraper-builder](skills/dataify-scraper-builder/) after checking for a prebuilt Skill |
| Run current multi-source research | [dataify-live-research](skills/dataify-live-research/) |
| Audit a website's SEO | [dataify-seo-audit](skills/dataify-seo-audit/) |
| Configure Dataify MCP | [dataify-mcp](skills/dataify-mcp/) |
| Review Dataify API code | [dataify-api-best-practices](skills/dataify-api-best-practices/) |
| Run competitive analysis | Use [dataify-competitive-intelligence](skills/dataify-competitive-intelligence/) |
| Download YouTube videos | `scraper-youtube-video-by-url` / `scraper-youtube-audio-by-url` |

## Settings

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `DATAIFY_API_TOKEN` | Yes | Your Dataify API token ([get one here](https://dashboard.dataify.com?utm_source=github)) |
| `DATAIFY_SKILLS_DIR` | No | Custom install directory (default: `~/.dataify/skills`) |

### API Token Resolution

Skills resolve the API token in this order:

1. Read `DATAIFY_API_TOKEN` from the environment without displaying it.
2. If it is missing, show setup instructions for the current operating system and shell.
3. After configuration, verify only that the variable exists and continue the original task.

Skills do not accept public command-line token arguments or ask users to paste tokens into chat. Run `skills/dataify-task-operations/scripts/token_setup.py` for safe platform-specific setup guidance.

### Skill Structure

Each skill follows a standard layout:

```
skill-name/
├── SKILL.md              # Skill documentation (required)
├── SKILL.zh-CN.md        # Chinese documentation (optional)
├── agents/
│   └── openai.yaml       # OpenAI agent configuration
├── scripts/
│   └── main_script.py    # Execution script
└── references/
    └── api.md            # API reference (optional)
```

## Repository Structure

```
dataify_skills/
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── install.sh
├── setup-mcp.sh
│
└── skills/
    ├── dataify-agent-onboarding/                     # First-run setup
    ├── dataify-mcp/                                  # MCP configuration
    ├── dataify-live-research/                        # Multi-source research
    ├── dataify-seo-audit/                            # SEO audit
    ├── dataify-scraper-builder/                      # Custom extraction design
    ├── dataify-api-best-practices/                   # Integration guidance
    ├── dataify-web-unlocker/                          # Web Unlocker
    │
    ├── serp-google-search/                            # SERP — Google (17 verticals)
    ├── serp-google-ai-mode/
    ├── serp-google-images/
    ├── serp-google-videos/
    ├── serp-google-news/
    ├── serp-google-maps/
    ├── serp-google-shopping/
    ├── serp-google-scholar/
    ├── serp-google-finance/
    ├── serp-google-flights/
    ├── serp-google-hotels/
    ├── serp-google-jobs/
    ├── serp-google-lens/
    ├── serp-google-local/
    ├── serp-google-patents/
    ├── serp-google-play/
    ├── serp-google-trends/
    ├── serp-bing-search/                              # SERP — Bing (6 verticals)
    ├── serp-bing-images/
    ├── serp-bing-videos/
    ├── serp-bing-news/
    ├── serp-bing-shopping/
    ├── serp-bing-maps/
    ├── serp-duckduckgo-search/                        # SERP — DuckDuckGo
    ├── serp-yandex-search/                            # SERP — Yandex
    │
    ├── scraper-amazon-product/                        # Scraper — Amazon (5)
    ├── scraper-amazon-comment/
    ├── scraper-amazon-global-product/
    ├── scraper-amazon-product-list/
    ├── scraper-amazon-seller/
    ├── scraper-youtube-video-post/                    # Scraper — YouTube (7)
    ├── scraper-youtube-product-by-id/
    ├── scraper-youtube-comment-by-id/
    ├── scraper-youtube-profiles/
    ├── scraper-youtube-transcript-by-id/
    ├── scraper-youtube-video-by-url/
    ├── scraper-youtube-audio-by-url/
    ├── scraper-facebook-post-by-url/                  # Scraper — Facebook (4)
    ├── scraper-facebook-comment-by-url/
    ├── scraper-facebook-profile-by-url/
    ├── scraper-facebook-events/
    ├── scraper-instagram-profiles/                    # Scraper — Instagram (3)
    ├── scraper-instagram-comment-by-posturl/
    ├── scraper-instagram-reels/
    ├── scraper-google-map-details/                    # Scraper — Google Maps & Shopping (3)
    ├── scraper-google-maps-reviews/
    ├── scraper-google-shopping-keywords/
    ├── scraper-reddit-posts/                          # Scraper — Reddit (2)
    ├── scraper-reddit-comment-by-url/
    ├── scraper-indeed-job-listings/                   # Scraper — Indeed (2)
    ├── scraper-indeed-companies-info/
    ├── scraper-ebay-products/                         # Scraper — eBay (1)
    ├── scraper-walmart-products/                      # Scraper — Walmart (1)
    ├── scraper-booking-hotellist/                     # Scraper — Booking.com (1)
    ├── scraper-crunchbase-company-by-url/             # Scraper — Business & Jobs (3)
    ├── scraper-glassdoor-company-by-url/
    ├── scraper-linkedin-company-information-by-url/
    ├── scraper-tiktok-comment-by-url/                 # Scraper — Social Media (2)
    ├── scraper-twitter-profile-by-profileurl/
    ├── scraper-github-repository-by-repo-url/         # Scraper — Developer & Apps (2)
    ├── scraper-google-play-store-reviews-by-url/
    ├── scraper-airbnb-product-by-searchurl/           # Scraper — Real Estate (1)
    └── scraper-chatgpt-answer/                        # Scraper — AI Answers (1)
```

## Examples

### Example 1: E-commerce Price Comparison

```bash
# Collect product data from multiple platforms
python3 skills/scraper-amazon-product/scripts/submit_amazon_product.py \
  --keyword "wireless earbuds"

python3 skills/scraper-ebay-products/scripts/submit_ebay_products.py \
  --keyword "wireless earbuds"

python3 skills/scraper-walmart-products/scripts/submit_walmart_products.py \
  --keyword "wireless earbuds"
```

### Example 2: Social Media Monitoring

```bash
# Monitor a brand across social platforms
python3 skills/scraper-instagram-profiles/scripts/submit_instagram_profiles.py \
  --url "https://instagram.com/brand_name"

python3 skills/scraper-youtube-profiles/scripts/submit_youtube_profiles.py \
  --url "https://youtube.com/@brand_name"

python3 skills/scraper-reddit-posts/scripts/submit_reddit_posts.py \
  --keyword "brand_name"
```

### Example 3: Job Market Analysis

```bash
# Analyze job market for a specific role
python3 skills/serp-google-jobs/scripts/google_jobs.py \
  --params-json '{"q":"senior AI engineer","gl":"us"}'

python3 skills/scraper-indeed-job-listings/scripts/submit_indeed_job_listings.py \
  --keyword "senior AI engineer"
```

### Example 4: MCP-Powered Research (Claude Desktop)

Once configured, ask Claude directly:

```
"Search Google for the top 10 AI startups in 2025, then scrape each website
 for their product features and pricing. Compile the results into a comparison table."

"Collect all reviews for [product ASIN] on Amazon, analyze sentiment,
 and identify the top 5 customer complaints."

"Find all job postings from [company] on Indeed and LinkedIn,
 then analyze their hiring trends."
```

## Adding a New Skill

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines on:

- Skill directory structure and naming conventions
- Writing `SKILL.md` documentation
- Creating `agents/openai.yaml` configurations
- Implementing Python scripts
- Testing and submitting PRs

## License

This project is licensed under the [MIT License](LICENSE).

## Links

- [Dataify Dashboard](https://dashboard.dataify.com?utm_source=github) — Get your API token
- [API Documentation](https://doc.dataify.com?utm_source=github) — Full API reference
- [MCP Server](https://mcp.dataify.com) — Model Context Protocol endpoint for AI agents

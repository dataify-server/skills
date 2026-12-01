# Dataify Skills for AI Agents

**给 Claude Code、Codex、Cursor 和其他 AI Agent 提供可靠的网页搜索、抓取、监控和结构化数据能力。**

[English](README.md) | [简体中文](README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/Skills-89-brightgreen.svg)](docs/skill-index.md)
[![Providers](https://img.shields.io/badge/Providers-25+-orange.svg)](#包含什么)
[![MCP Tools](https://img.shields.io/badge/MCP_Tools-25+-purple.svg)](#mcp-server)
[![Release](https://img.shields.io/github/v/release/dataify-server/skills?display_name=tag&sort=semver)](https://github.com/dataify-server/skills/releases)
[![Skill validation](https://github.com/dataify-server/skills/actions/workflows/skill-validation.yml/badge.svg)](https://github.com/dataify-server/skills/actions/workflows/skill-validation.yml)

[快速开始](#快速开始) | [使用场景](#使用场景) | [Skill 索引](docs/skill-index.md) | [MCP Server](#mcp-server) | [完整文档](#完整文档)

## 这是什么

Dataify Skills 是一个面向 AI Agent 的 Skill 集合，包含 **89 个可调用 skill**，覆盖：

- Google、Bing、Yandex、DuckDuckGo、新闻、购物和学术搜索
- 公开网页正文提取：Markdown、HTML、links
- Amazon、LinkedIn、Instagram、TikTok、YouTube、X、Reddit 等平台结构化数据
- 网页、品牌、价格、评论和竞争对手的持续监控
- 通过 Dataify MCP Server 在多种客户端中调用同一组能力

支持 Claude Code、Codex、Cursor 以及其他兼容 MCP 的 Agent。

## 使用场景

### 1. 竞品和市场研究

```text
对比 Notion 和 Coda 的定价、用户评价和近期定位，
生成一份带来源证据的竞品 battlecard。
```

推荐路径：

```text
dataify-router
  → ai-web-search / ai-web-extract
  → dataify-competitive-intelligence
```

### 2. 采集结构化数据

```text
帮我把这些 ASIN 对应的 Amazon 商品信息整理成统一 JSON 表格。
```

推荐路径：

```text
scraper-amazon-product
  → dataify-task-operations
  → dataify-task-result
```

### 3. 持续监控网页变化

```text
每天监控这个价格页面，公开价格变化时告诉我。
```

推荐路径：

```text
dataify-web-monitor-create
  → dataify-web-monitor-records
```

## 快速开始

### macOS / Linux

```bash
curl -fsSL https://raw.githubusercontent.com/dataify-server/skills/main/install.sh | bash
```

安装脚本会克隆仓库、配置 `DATAIFY_SKILLS_DIR`，并可选配置 API Token。

### Windows PowerShell

```powershell
$SkillRoot = Join-Path $HOME ".dataify\skills"
git clone https://github.com/dataify-server/skills.git $SkillRoot
$env:DATAIFY_SKILLS_DIR = $SkillRoot
```

重复安装或升级时，保持 `DATAIFY_SKILLS_DIR` 指向稳定目录，然后执行：

```powershell
git -C $SkillRoot pull --ff-only
```

### 配置 API Token

在 [Dataify 控制台](https://dashboard.dataify.com/login?utm_source=github&utm_medium=readme&utm_campaign=skills) 创建或复制 Token。

```bash
export DATAIFY_API_TOKEN="your-api-token"
export AI_WEB_API_BASE_URL="https://aiwebapi.dataify.com"  # 可选，默认就是这个地址
```

```powershell
$env:DATAIFY_API_TOKEN = "your-api-token"
$env:AI_WEB_API_BASE_URL = "https://aiwebapi.dataify.com"  # 可选，默认就是这个地址
```

新账号注册即得 **50 免费积分**，约可获得 **6000 条试用结果**，7 天有效，仅成功请求计费。

### 不消耗积分先验证

```bash
python3 "$DATAIFY_SKILLS_DIR/skills/ai-web-search/scripts/search.py" \
  news --query "OpenAI" --max-results 1 --dry-run
```

如果输出中包含 `Bearer <redacted>`，说明 skill 已安装并能读取 Token。

## 支持客户端

| 客户端 | Skill 文件 | MCP | 说明 |
|---|---:|---:|---|
| Claude Code | 支持 | 支持 | 使用 `DATAIFY_SKILLS_DIR` 或注册三个 AI Web skill |
| Codex | 支持 | 支持 | 安装到稳定目录后重启 Agent |
| Cursor | 支持 | 支持 | 使用 MCP 安装脚本或手动配置 endpoint |
| Windsurf | 支持 | 支持 | 使用 MCP 安装脚本或手动配置 endpoint |
| 其他 MCP 客户端 | 支持 | 支持 | 配置 Dataify MCP endpoint |

## 推荐入口

| 需求 | 推荐 Skill |
|---|---|
| 把宽泛的数据采集需求路由到正确能力 | [`dataify-router`](skills/dataify-router/SKILL.md) |
| Web、新闻、购物、学术搜索 | [`ai-web-search`](skills/ai-web-search/SKILL.md) |
| 提取指定网页正文 | [`ai-web-extract`](skills/ai-web-extract/SKILL.md) |
| Amazon 商品数据 | [`scraper-amazon-product`](skills/scraper-amazon-product/SKILL.md) |
| 竞品 battlecard | [`dataify-competitive-intelligence`](skills/dataify-competitive-intelligence/SKILL.md) |
| 创建网页监控 | [`dataify-web-monitor-create`](skills/dataify-web-monitor-create/SKILL.md) |

完整清单：[Skill 索引](docs/skill-index.md)

## MCP Server

Dataify 提供原生 MCP Server，可供 Claude Desktop、Codex、Cursor、Windsurf 和其他 MCP 客户端调用。

```text
https://mcp.dataify.com/mcp?token=YOUR_API_TOKEN&tools=TOOL_LIST
```

一键配置：

```bash
curl -fsSL https://raw.githubusercontent.com/dataify-server/skills/main/setup-mcp.sh | bash
```

也可以只加载需要的工具：

```bash
DATAIFY_API_TOKEN="$DATAIFY_API_TOKEN" bash setup-mcp.sh --tools "google_serp,amazon,youtube"
```
## 包含什么

| 分类 | Skill 数 | 说明 |
|---|---:|---|
| AI Web | 3 | Search、Extract、Map |
| Business Intelligence | 7 | 竞品、价格、评论、线索、品牌、SEO、实时研究 |
| Web Monitoring | 7 | 创建、列表、更新、暂停、启用、删除、记录 |
| Dataify Workflows | 9 | 路由、任务操作、MCP、Onboarding、最佳实践 |
| Platform Scrapers | 38 | Amazon、LinkedIn、Instagram、TikTok、YouTube、X、Reddit、eBay、Walmart 等 |
| SERP | 25 | Google、Bing、Yandex、DuckDuckGo 及垂直搜索 |

## 安全说明

- 不要把 `DATAIFY_API_TOKEN` 粘贴到聊天、Issue、日志或提交记录中。
- 不要把 Token 写入仓库文件。
- 运行脚本时通过环境变量读取 Token。
- 大批量、媒体下载、高成本请求应先确认范围。

## 完整文档

- [Skill 索引](docs/skill-index.md)
- [英文安装文档](INSTALL.md) | [中文安装文档](INSTALL.zh-CN.md)
- [MCP Server](#mcp-server)
- [Dataify API 文档](https://doc.dataify.com?utm_source=github&utm_medium=readme&utm_campaign=skills)
- [增长指标说明](docs/growth-metrics.md)

如果这个项目对你有帮助，欢迎给仓库点一个 Star，让更多 Agent 开发者找到它。


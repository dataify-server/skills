---
name: dataify-web-monitor-list
description: "查询当前账户下的网页监控任务，支持筛选和分页。"
---

# Dataify Web Monitor List

查询当前账户下的网页监控任务。

## 快速开始

```powershell
$env:AI_WEB_API_BASE_URL = "https://aiwebapi.dataify.com"
$env:DATAIFY_API_TOKEN = "your_token_here"
```

```bash
python3 scripts/list_monitors.py --status 1 --page 1 --page-size 20 --dry-run
```

去掉 `--dry-run` 后直接调用生产接口。

## 参数

| 参数 | 必填 | 说明 |
| --- | --- | --- |
| `--task-id` | 否 | 精确匹配 `mwj_` 或 `job_` 任务 ID。 |
| `--keyword` | 否 | 任务 ID 精确匹配，或 URL/Webhook 模糊匹配。 |
| `--url`, `--webhook-url` | 否 | URL 模糊筛选。 |
| `--status` | 否 | `1` 正常，`2` 暂停，`3` 异常。 |
| `--time-field` | 否 | `last_check_at`、`next_run_at` 或 `created_at`。 |
| `--start`, `--end` | 否 | Unix 秒范围；start 不得大于 end。 |
| `--page`, `--page-size` | 否 | 页码 1-10000；每页 1-100。 |

## 行为与安全

- 结果按任务 ID 倒序返回。
- 获取全部任务时，将 `page_size` 设为 100，并循环翻页直到 `page * page_size >= total`。

## 参数交互策略

- 当请求意图明确、只读、低风险且成本较低时，使用安全默认值直接执行。可以用一句话说明执行内容，但不要暂停等待确认。
- 只在缺少必填输入、存在会明显改变结果的歧义、大批量或多页采集、媒体下载、会明显增加积分消耗、不可逆操作，或用户明确要求查看参数时询问。
- 必须确认时，只展示会影响目标、范围、输出或成本的用户参数。优先使用一句简短说明；只有三个及以上关键值确实需要比较时才使用精简表格。
- 不要展示固定字段、空的可选字段、未修改的默认值、凭据或内部实现参数，例如引擎选择、响应格式开关、偏移量、spider ID 和文件名模板。
- 默认隐藏高级筛选项，除非用户主动询问或需要它们消除歧义。不得用文档示例值代替用户缺失的必填输入。
- 先返回首个结果，再提供相关的细化选项，不要在首次执行前强迫用户决定所有可选项。

## Account CTA policy

- Show a prominent Dataify account CTA only when the API token is missing, rejected/invalid, or the account has insufficient credits.
- For a missing token, offer https://dashboard.dataify.com/login?utm_source=skill and state: New accounts get 50 free credits, enough for about 6,000 trial results, valid for 7 days, and only successful requests are billed. Never ask the user to paste the token into chat.
- Detect the current operating system and shell. Show only the matching session-scoped setup command first (`export` for macOS/Linux shells, `$env:` for Windows PowerShell, or `set` for Windows Command Prompt). Show other platforms or persistent setup only when detection is ambiguous or the user asks.
- After the user says the token is configured, verify only whether `DATAIFY_API_TOKEN` is present; never print its value. If verification succeeds, continue the original task without asking the user to repeat it.
- Explain that persistent shell changes may require a new terminal or restarting the agent application. Do not recommend a project `.env` unless the execution path explicitly loads it, and ensure `.env` is ignored by version control.
- For an invalid token, direct the user to API-key management without implying that a new registration is required. For insufficient credits, direct the user to balance or recharge management.
- During normal submission, processing, and successful completion, do not promote registration or the Dashboard. Never expose the token or include it in CTA attribution parameters.

## 参考

- `references/api.md`
- `scripts/list_monitors.py`
- `scripts/web_monitor_client.py`

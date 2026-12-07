# 自动更新配置

## 首次上线

1. 在 GitHub 创建课题组或个人拥有的仓库。将本项目文件推送到默认分支，保留 `.github/workflows/collect-papers.yml`。仓库首页直接展示 README。
2. 在 **Settings → Actions → General** 确认策略允许 GitHub Actions 和本工作流引用的官方 Actions。工作流中的更新作业请求 `contents: write`，`actions/checkout` 使用该作业自动签发的 `GITHUB_TOKEN`。无需创建个人令牌，也无需为了这一项把仓库所有 Actions 的默认权限调为可写。
3. 默认分支的保护规则或组织策略可能禁止机器人直接推送。若禁止，更新作业会在推送步骤失败，远端内容保持在当前提交。用 **Actions → Update Awesome paper catalog** 下载报告、按仓库策略处理更新，或由管理员决定是否允许该工作流写入。
4. 首次在 **Actions → Update Awesome paper catalog → Run workflow** 选择默认分支并勾选 `dry_run`。确认来源状态和候选判断后，再运行一次发布，可查看默认分支的文件差异。Fork 中若工作流处于停用状态，先在 Actions 启用。 [GitHub Actions 令牌](https://docs.github.com/en/actions/concepts/security/github_token) · [工作流权限](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions)

## 频率与手动运行

定时检查每天 UTC 01:23 触发，即北京时间 09:23。更新步骤将 UTC 日序号按间隔取模，默认每 **2 天**执行一次采集，跨月时也保持同一周期。在 **Settings → Secrets and variables → Actions → Variables** 设置 `PAPER_UPDATE_INTERVAL_DAYS` 可调整为 1–30 天。修改工作流中的 `cron` 可改运行时刻。

手动运行可指定检索窗口 `lookback_days`，默认 21 天。手动触发不受周期限制。勾选 `dry_run` 会执行检索、分类、去重和发布校验，结果只写入运行报告。GitHub 定时任务只在默认分支运行，繁忙时可能延迟，部分排队任务可能被丢弃。公开仓库连续 60 天无活动时，GitHub 可能停用定时工作流。 [GitHub schedule 文档](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

## API Key

| 配置 | 存放位置 | 用途 |
| --- | --- | --- |
| `OPENAI_API_KEY` | Actions **Secrets** | 可选。启用模型筛选、分类与中文简介 |
| `PAPER_MODEL` | Actions **Variables** | 与上项一起设置。选择兼容 Chat Completions JSON 模式的模型 |
| `PAPER_MODEL_BASE_URL` | Actions **Variables** | 可选。可信兼容服务的 HTTPS API 基址，默认使用 OpenAI |
| `OPENALEX_API_KEY` | Actions **Secrets** | 推荐。用个人配额替代匿名共享预算 |
| `SEMANTIC_SCHOLAR_API_KEY` | Actions **Secrets** | 推荐。匿名调用可能返回 429 |
| `CROSSREF_MAILTO` | Actions **Variables** | 可选。Crossref 礼貌访问池的联系邮箱 |

无模型密钥时会继续检索、按摘要规则分类并生成保守的中文简介。Secrets 用于对应的接口请求。公开 Git 提交和报告只保存允许展示的元数据、原始链接、中文简介和状态。 [OpenAlex 认证](https://help.openalex.org/api/authentication/) · [Semantic Scholar API](https://www.semanticscholar.org/product/api)

## 运行结果与失败处理

- **Actions 运行详情**显示各来源成功、失败或跳过的查询数、原始结果及新增条目数。下载 30 天有效的 `paper-update-report` 查看纳入原因和新增论文。实际推送状态以提交步骤和 Git 历史为准。
- **README 最近更新时间**随公开库内容核验日期变化。`data/papers.json` 和 `review/pending.json` 的 Git 历史可追踪正式收录与待审记录。
- 429 和部分服务端错误会退避重试。来源部分失败时保留成功查询的候选，全部失败时退出并保留旧库。报告给出来源级异常。可配置密钥或调大检索窗口后手动重跑。
- 文件没有实际变化时跳过提交。若同时有人推送，Git 会拒绝非快进更新。重新在最新默认分支运行工作流即可重新去重并生成差异。

## GitHub Actions 与 Dots

| 方案 | 优点 | 本项目的取舍 |
| --- | --- | --- |
| GitHub Actions | 云端运行。调度、代码、差异、权限和日志都与仓库在一起。可以用作业的短期令牌完成提交和推送。 | 主方案。需维护仓库运行权限和 API 配额，并接受定时可能延迟。 |
| OpenAI Dots / Codex Cloud | 可在云端跟踪论文主题、生成调研摘要或协助审核。连接仓库并完成授权后，Codex Cloud 可从任务创建 PR。 | 作为可选审核助手。Dots 的账号可用性和 app 授权需在实际账号确认。ChatGPT 的 GitHub 文档将该连接描述为读取授权仓库，本项目未确认 Dots 有目标仓库写权限。 |

GitHub Actions 启用后可在电脑关闭时更新。若以后实际启用 Dots，可把“检查待审论文、审查 arXiv 与正式版关系、提出 PR”作为独立委托。 [Dots 设置](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) · [GitHub 连接](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt) · [Codex Cloud](https://learn.chatgpt.com/docs/cloud)


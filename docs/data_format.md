# 论文库与 Markdown

`data/papers.json` 是正式库，日期为 `YYYY-MM-DD`。以下字段沿用已有论文记录。

| 字段 | 说明 |
| --- | --- |
| `id` | 稳定的小写 ASCII ID，对应 README 中的条目标记 |
| `title`、`authors` | 原文正式标题和按署名顺序排列的作者数组 |
| `year`、`venue` | 已确认的发表年份和出处。按预印本收录时写 `arXiv`，出处未知时使用 `null` |
| `category`、`tags` | 一个启用的主方向和若干交叉标签 |
| `doi`、`arxiv_id` | 裸 DOI、无版本 arXiv ID，可为空 |
| `title_aliases`、`arxiv_aliases` | 可选。已确认的其他标题或 ID 用于匹配版本 |
| `links`、`sources` | 论文、代码、项目和数据链接及其核验依据。每个展示链接都要在 `sources` 中有对应记录 |
| `summary_zh` | 基于摘要或论文撰写的中文简介 |
| `added_at`、`verified_at` | 入库与核验日期 |
| `summary_origin`、`summary_source` | 新条目可标明模型、规则或后续复核及其公开摘要链接 |
| `resource_hints`、`verification_notes` | 可选。待核的资源线索或版本说明 |
| `survey_reference` | 可选。综述引文序号，与 `review/survey-references.json` 中的核对记录对应 |

`review/pending.json` 保存 `candidates` 数组。候选的 `paper` 是可编辑的草稿。`reason`、`duplicate_matches`、`abstract_source` 和 `resource_candidates` 帮助维护者审核。拒绝项保留在队列历史中用于阻止同一候选反复入队。

`data/catalog.json` 的 `repository` 用于生成 GitHub 徽章链接。迁移仓库后编辑该字段并运行 `python scripts/render_readme.py`。

README 的分类和论文条目以 HTML 注释标记边界。新增论文只插入缺失的论文块，统计、目录和分类介绍在相应区块更新。请在分类介绍标记外写维护备注。已有论文块及其他手写内容由自动更新原样保留。手动改稿可直接编辑 Markdown，或修改 JSON 后执行 `python scripts/render_readme.py --refresh PAPER_ID` 显式重绘该条目并在需要时移动年份或分类。删除论文时同步删除完整条目块和数据记录。


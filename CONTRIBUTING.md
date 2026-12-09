# 提交与审核论文

欢迎通过 PR 添加自动驾驶与物理 AI 的论文、数据集、评测资源及基础资料。先用标题、作者、DOI 或 arXiv ID 检查重复。若已有预印本，优先在同一记录上补充正式出版信息与版本别名。

## 手动新增

1. 在 `data/papers.json` 加入记录。提供原文、核验日期、一个主方向和帮助检索的标签。中文简介基于论文摘要或正文。代码、项目与数据链接以作者或正式页面为依据，缺少证据时留空。
2. 运行 `python scripts/render_readme.py` 将新记录插入对应的子方向表格。更改已有记录的展示内容时，运行 `python scripts/render_readme.py --refresh PAPER_ID`。请将维护备注放在表格区块之外。
3. 运行 `python scripts/render_readme.py --check` 与 `python -m unittest discover -s scripts -p "test_*.py"`。检查数据和 README 的差异后提交 PR。

## 审核自动发现的候选

从 `review/pending.json` 复制需要处理的候选到本地 `review/decisions.json`，保留 `{"candidates": [...]}` 结构。根据原始出处核验标题、署名、年份、出处、原文和配套资源。编写或校正中文简介、主方向、标签和 `verified_at`，设置 `reviewed_by`。

- 新记录设置 `status: "approve"`。
- 更新已有论文时在 `paper.id` 使用原 ID，设置 `status: "update"`，并在候选对象填写 `expected_sha256`。值由 `python scripts/update_database.py --fingerprint PAPER_ID` 获取，用于检测审核期间的并发修改。
- 拒绝时填写 `status: "reject"`。已保存的拒绝决定会用于去重。

```sh
python scripts/update_database.py review/decisions.json --dry-run
python scripts/update_database.py review/decisions.json
```

导入会同时整理公开库、相应 README 条目与待审队列。维护者检查差异后提交 PR。[完整数据字段](docs/data_format.md) · [自动更新配置](docs/automation.md)


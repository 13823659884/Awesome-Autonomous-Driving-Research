# 数据来源和质量控制

## 来源

| 来源 | 访问方式 |
| --- | --- |
| arXiv | 官方 Atom API，以摘要布尔查询和提交日期为主。展示前核验原始摘要页，保留无版本 ID。 |
| OpenAlex | Works API，检索标题和摘要，解析倒排摘要和 DOI 等标识。 |
| Semantic Scholar | Academic Graph API，按研究主题和日期检索，解析作者、摘要和外部标识。 |
| Crossref | Works API，提供出版社提交的 DOI、发表信息与可用摘要。IEEE、ACM、Springer 等已登记记录可从此发现。 |
| OpenReview | API v2 的 Notes 搜索，过滤公开论坛主条目及日期。仅凭投稿记录无法确认会议接收。 |
| CVF Open Access | 从 CVPR、ICCV、WACV 官方论文集索引定位候选，再读取对应的公开摘要页。 |
| 其他顶会论文集 | NeurIPS 主会索引和 PMLR 卷页。默认跟踪 ICML 2026 的 PMLR 第 306 卷，可增加后续卷。 |

官方来源可能缺席、晚发、限流或缺少摘要。论文集索引以届次为单位滚动发现，论文是否首次入库由库内标识决定。跨来源检索用于扩展发现范围，目录标题匹配只是获取原文摘要页的前置步骤。Google Scholar 抓取不在工作流中。 [arXiv API](https://info.arxiv.org/help/api/user-manual.html) · [Crossref Works](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) · [OpenReview API](https://docs.openreview.net/reference/api-v2/openapi-definition) · [CVF 论文集](https://openaccess.thecvf.com/) · [NeurIPS 论文集](https://proceedings.neurips.cc/) · [PMLR](https://proceedings.mlr.press/)

## 收录判断

1. 按 DOI、无版本 arXiv ID 和规范化标题对候选聚类。同首位作者的相近标题也进入重复复核。可能关联到已收录论文的正式版本带匹配提示进入队列，维护者在原 ID 下补充版本。
2. 摘要规则联合检查驾驶研究问题、作者陈述的主要方法和任务证据，产生一个主要方向与多个标签。只有标题命中的记录无权自动发布。配置模型后，它还会检查摘要并给出带证据的相关性判断和中文简介。规则与模型判断冲突，或已启用的模型请求失败时，候选进入待审。
3. 自动发布使用 arXiv 原始摘要页、官方论文集或出版社提交的 Crossref DOI 记录核实作者、年份、出处和摘要。Crossref 记录须按 DOI 复查，且提供一致的标题、明确的正式版本和摘要。出处不足、摘要不足、撤回指示、可能重复或分类不确定都会送审。现有记录的修正由维护者审核。
4. 自动简介来自摘要。无模型时按已识别的问题、方法和贡献类型生成中文简介，精度有限，便于后续人工细化。系统不生成成绩、作者、会议或资源链接。可能的作者代码和项目链接作为线索保存，核实后才添加 README 入口。
5. 正式库与运行报告保存公开书目、原始链接和中文简介。论文摘要供运行时检查，公开待审队列保留其出处。论文全文不进入仓库或工作流附件。

## 本地运行

项目使用 Python 3.10+ 标准库。以下命令从项目根目录执行。

```sh
python scripts/auto_update.py --dry-run
python scripts/auto_update.py --days 45 --limit 12
python -m unittest discover -s scripts -p "test_*.py"
python scripts/render_readme.py --check
```

`--source` 可重复指定 `arxiv`、`openalex`、`semantic-scholar`、`crossref`、`openreview`、`cvf` 或 `proceedings`。`--model-limit 0` 强制使用规则。`--max-add 0` 只收集待审候选。`.runs/latest.json` 保存本地运行报告。若需要复现一次调试，可用 `--snapshot .runs/metadata.json` 暂存原始公开元数据，再用 `--input .runs/metadata.json` 重放。该快照包含源摘要，留在本地忽略目录。

## 修改分类和查询

主分类对应工作的主要贡献。车辆状态估计和传统动力学建模归入 **Vehicle State Estimation and Dynamics**。物理模型、方程或约束融入可训练方法，并构成主要创新时，归入 **Physics-Informed and Hybrid Learning**。预测或生成驾驶环境的工作归入 **World Models for Autonomous Driving**。其中将运动学、车辆动力学或物理一致性机制明确纳入模型的工作可加 `Physics-Aware World Models` 标签。

以规划器或控制策略为主要贡献的工作归入 **Planning, Decision-Making and Control**。以持续学习、车辆间迁移或在线适应为主要贡献的工作归入 **Closed-Loop Learning and Adaptation**。以数据、仿真工具或评测协议为主要贡献的工作归入 **Datasets, Simulation and Benchmarks**。

- `data/keywords.json` 保存各来源的查询和标签词表，语法按各自接口。收紧查询能降低噪声，规则仍以摘要为准。
- `data/relevance_rules.json` 保存规则分类所需的驾驶问题、方法和任务模式，以及回退简介的中文字段。调整规则后先干跑检查。
- `data/categories.json` 保存主方向。将新方向设为 `active` 并填写 `id`、`name`、`short`、`description`，运行 `python scripts/render_readme.py` 可追加分类与目录入口。自动纳入新方向需要为该 ID 添加摘要规则。
- 配套的正式入库、合并版本与拒绝候选见 [CONTRIBUTING.md](../CONTRIBUTING.md)。


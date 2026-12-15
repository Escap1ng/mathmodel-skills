<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/banner.png">
  <img src="assets/banner.png" alt="Math Modeling Skills">
</picture>

# 数学建模竞赛全流程 AI 技能包

**Math Modeling Skills · V1.0.0** — 一个总入口，九个技能按需加载

[![版本](https://img.shields.io/badge/版本-V1.0.0-2563eb?style=flat-square)](#更新日志)
[![拆分自](https://img.shields.io/badge/拆分自-math--modeling--skill%20V3.4.1-7c3aed?style=flat-square)](https://github.com/Escap1ng/math-modeling-skill)
[![技能](https://img.shields.io/badge/技能-1%20总入口%20%2B%209%20子技能-0891b2?style=flat-square)](#技能地图)
[![License](https://img.shields.io/github/license/Escap1ng/mathmodel-skills?label=许可证&color=16a34a&style=flat-square)](LICENSE)
[![Stars](https://img.shields.io/github/stars/Escap1ng/mathmodel-skills?label=Stars&color=d97706?style=flat-square)](https://github.com/Escap1ng/mathmodel-skills/stargazers)
[![Last Commit](https://img.shields.io/github/last-commit/Escap1ng/mathmodel-skills?label=最近提交&color=64748b?style=flat-square)](https://github.com/Escap1ng/mathmodel-skills/commits/main)

**中文** | [English](https://github.com/Escap1ng/mathmodel-skills/blob/main/README.en.md)

[项目简介](#项目简介) · [项目关系](#项目关系) · [为什么拆分](#为什么拆分) · [技能地图](#技能地图) · [安装与使用](#安装与使用)<br>
[工作流程](#工作流程) · [核心能力速览](#核心能力速览) · [环境依赖](#环境依赖) · [目录结构](#目录结构) · [更新日志](#更新日志) · [许可证与致谢](#许可证与致谢)

</div>

## 项目简介

面向数学建模竞赛的全流程 AI 技能包：**赛题理解 → 模型构建 → 算法实现 → 论文输出 → 质量自评**。由 1 个总入口（`math-modeling-helper`）与 9 个按任务加载的子技能组成，规范覆盖八阶段闭环、精选算法库与误用防护、出版级图表、获奖级排版、PDF + Word 双格式论文交付与百分制自评。总入口先判级（A 完整建模 / B 单项服务），再只加载当前任务真正用到的子技能——轻量请求不再被迫载入整份规范。

> [!NOTE]
> **适用赛事** —— 全国大学生数学建模竞赛（高教社杯 CUMCM）、美国大学生数学建模竞赛（MCM/ICM）、中国研究生数学建模竞赛（“华为杯”）、MathorCup 大学生数学建模挑战赛、全国大学生统计建模大赛、亚太地区大学生数学建模竞赛（APMCM）等；默认按国赛规范执行。

> [!WARNING]
> **免责声明** —— 本工具生成的所有内容仅供学习参考，使用者须自行核实准确性，并严格遵守赛事学术诚信相关规定。论文排版以官方发布的最新规范为准。

## 项目关系

本仓库是 **[Escap1ng/math-modeling-skill](https://github.com/Escap1ng/math-modeling-skill)** 的多技能拆分版，两者同源同作者，均以 MIT 协议开源。上游单文件版继续独立维护；本项目只做结构化拆分与按需加载，不改变建模规范内容。

| 维度 | 上游 · 单文件版 | 本项目 · 多技能版 |
| :--- | :--- | :--- |
| 形态 | 1 份 `SKILL.md`（206,858 字节 / 2,988 行） | 1 个总入口 + 9 个子技能 + 7 个 `references/` 参考文件 |
| 加载方式 | 触发即整份进入上下文 | 先判级，再按任务加载所需子技能与参考文件 |
| 安装 | 复制单个文件即可 | 复制 `skills/` 下 10 个目录，或以插件方式安装 |
| 内容基线 | 上游 V3.4.1 | 与上游 V3.4.1 正文一致：仅做结构拆分与交叉引用改写（“第N章” → 子技能名），规范条文零删减 |
| 版本 | 3.4.1 | v1.0.0（本仓库初始版本；内容基线见上） |
| 适用 | 只支持单 `SKILL.md` 的宿主，或偏好单文件管理 | 支持多技能包、希望降低单次调用上下文开销 |

- 上游保持“单文件复制即装”的定位，适合只需要一个文件的场景；本项目面向支持多技能、关注 token 开销的场景，两者择一安装即可，不必同时装入。
- 上游 README 的完整规范说明与历史更新日志仍在原仓库可查；本仓库不复制上游更新日志，只记录拆分版自身的变更。
- 可视化方法内化自 [TingxiYu/academic-figure-skill](https://github.com/TingxiYu/academic-figure-skill)（Apache-2.0）；`assets/` 中的 `workflow` / `gates` / `gallery` 配图沿用上游资产（MIT），`banner` 与 `skills-map` 为本项目重绘。

## 为什么拆分

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/skills-map.png">
  <img src="assets/skills-map.png" alt="按需加载架构">
</picture>

原单文件 `SKILL.md` 约 202 KB、2,988 行，其中约 1/3 是 `plot_style.py`、`plot_templates.py`、LaTeX 模板、Word 后处理这类大块代码。任何一次触发（哪怕只是润色一段摘要）都会把整份文件载入上下文。拆分后，总入口只保留判级、路由与硬约束速览（10.9 KB），具体规范由子技能按需提供，大块代码放入对应技能的 `references/`，仅在真正用到时读取。

| 使用场景 | 加载的技能 | 加载量 | 相对原单文件 |
| :--- | :--- | ---: | ---: |
| 论文润色 | 总入口 + `mm-writing` + `mm-review` | 40.9 KB | 20.3% |
| 算法咨询 | 总入口 + `mm-algorithm` | 27.1 KB | 13.4% |
| 指定小问代码 | 总入口 + `mm-workflow` + `mm-algorithm` + `mm-coding` + `mm-visualization` | 86.2 KB | 42.7% |
| 完整建模（阶段零～七） | 全部 10 个 `SKILL.md`（`references/` 按需） | 144.8 KB | 71.7% |

> **口径** —— 各技能 `SKILL.md` 的 UTF-8 字节数 ÷ 1024；原单文件为 206,858 字节（202.0 KB）；不含按需读取的 `references/`（7 个文件共 71.2 KB）。完整建模全程若读遍全部参考文件，总字节量与上游单文件基本相当（216.0 KB）：拆分不减少规范总量，减少的是“轻任务被迫全量加载”。

## 技能地图

| 技能 | 定位 | 篇幅 | 参考文件（按需） |
| :--- | :--- | ---: | :--- |
| `math-modeling-helper` | **总入口**：判级（A/B）、八阶段总览、子技能路由表、按服务级别的加载路径、硬约束速览 | 10.9 KB | — |
| `mm-workflow` | 八阶段执行细则：阶段零环境预检 → 阶段七打包与匿名终检 | 16.4 KB | — |
| `mm-algorithm` | 算法库（高频 + 前沿）、11 条算法误用红线、算法选择速查、算法实现速查 | 16.2 KB | `references/last-question.md`（问题递进与最后一问方法论） |
| `mm-coding` | 代码实现规范：GA/SA 要点、数据读取模块、调参与算力预算、TimesFM 3 接口、可复现性 | 7.3 KB | — |
| `mm-writing` | 论文写作规范：结构、标题、摘要骨架、模型建立/求解/评价、公式规范、正文语言与去 AI 化 | 19.4 KB | — |
| `mm-visualization` | 出版级可视化：选图论证、反冗余审计、数据门禁、四轮质检、Nature 三色职责配色、全局视觉统一 | 35.3 KB | `plot_style.py` · `plot_templates.py` · `chart-code-templates.md` · `flowchart.md` |
| `mm-latex` | 排版规范（LaTeX）：页面设置、§5.0–§5.11 排版强制规范、Word 版式微调要点 | 11.6 KB | `paper-template.tex` · `word_postprocess.py` |
| `mm-research` | 联网检索与参考文献规范：五类检索、GB/T 7714、逐字段查证、检索记录与查证台账 | 8.8 KB | — |
| `mm-review` | 论文质量自检清单（致命 / 严重 / 中等 / 轻微）+ 常见错误速查 | 10.6 KB | — |
| `mm-scoring` | 百分制评分：五维权重与细则、可回溯性前置校验、评分模板、优化触发规则 | 8.2 KB | — |

## 安装与使用

### 方式一：复制到 agent 技能目录（通用）

```bash
git clone https://github.com/Escap1ng/mathmodel-skills.git
cp -r mathmodel-skills/skills/* ~/.claude/skills/     # Claude Code
cp -r mathmodel-skills/skills/* ~/.qoder-cn/skills/   # Qoder
```

其他 agent 的技能目录位置以其文档为准。各目录名与 `SKILL.md` 头部 `name` 一致；请**整体复制 10 个目录**（总入口依赖子技能完成路由）。更新时 `git pull` 后重新复制即可。

### 方式二：Claude Code 插件市场

```text
/plugin marketplace add Escap1ng/mathmodel-skills
/plugin install mathmodel-skills
```

### 三步开始

```text
1. 上传赛题文件（PDF / Excel / CSV / TSV / TXT）或直接粘贴赛题内容
 ↓
2. 总入口自动判级并按需加载子技能，执行八阶段工作流（阶段零～七）
 ↓
3. 获取完整项目目录：code/ + figures/ + paper/
```

> [!TIP]
> 只需其中一环时，直接说明范围即按单项服务执行（不建目录、不出论文、不评分）：

| 说法示例 | 实际执行 | 加载的技能 |
| :--- | :--- | :--- |
| “问题二用什么算法合适？给个思路就行” | 联网查前沿 → 候选比对 → 输出选型结论与理由 | 总入口 + `mm-algorithm`（+ `mm-research`） |
| “只写问题一的代码，先不用出论文” | 只检该问所需库 → 只建 code/figures → 出可运行代码与图 | 总入口 + `mm-workflow` + `mm-algorithm` + `mm-coding` + `mm-visualization` |
| “帮我润色这份论文草稿，别改模型和数值” | 按写作规范修订 → 对照自检清单 → 交付修订稿并逐条说明改动 | 总入口 + `mm-writing` + `mm-review`（涉版式时加 `mm-latex`） |

## 工作流程

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/workflow.png">
  <img src="assets/workflow.png" alt="八阶段闭环工作流">
</picture>

先判级再执行：**A · 完整建模**（默认，赛题输入到论文定稿）走阶段零～七全流程；**B · 单项服务**（算法咨询 / 指定小问代码 / 论文润色）只执行对应阶段子集，不强制环境全检、建目录与论文评分。判级规则、B 级子集与共同纪律的唯一出处为 `math-modeling-helper` 的「工作流分级」，各阶段执行细则见 `mm-workflow`。

| 阶段 | 工作内容 | 主要技能 |
| :--- | :--- | :--- |
| 阶段零 · 环境预检 | 检查 xelatex / pandoc / Python 依赖与绘图库，判定联网检索能力档位，缺失项自动安装，输出环境状态报告 | `mm-workflow`、`mm-research` |
| 阶段一 · 赛题分析 | 联网调研题目背景与全网已有思考，判定问题类型，梳理数据、约束与每问输出目标 | `mm-workflow`、`mm-research` |
| 阶段二 · 目录创建 | 按题建立 `answer/` 目录，统一 code / figures / paper 产出位置 | `mm-workflow` |
| 阶段三 · 算法选择 | 每问生成 2–3 种候选并联网补前沿，按精度、复杂度、鲁棒性、可解释性、可行性五维择优，过误用红线自查 | `mm-workflow`、`mm-algorithm`、`mm-research` |
| 阶段四 · 代码实现 | 先查成熟库与高 star 开源实现（核许可证），再写完整可运行代码；出图走样式模块并通过门禁与质检 | `mm-workflow`、`mm-coding`、`mm-algorithm`、`mm-visualization` |
| 阶段五 · 论文输出 | 按写作规范成文；xelatex 生成 PDF，pandoc 生成 Word（公式转 OMML），双格式同步交付 | `mm-writing`、`mm-latex`、`mm-research` |
| 阶段六 · 评分优化 | 百分制五维自评，低于 85 分针对性修改后重评（最多 3 轮熔断） | `mm-scoring`、`mm-review`、`mm-writing`、`mm-visualization` |
| 阶段七 · 打包与匿名终检 | 全文/文件名/图片/元数据匿名扫描，图片引用双向核对，tmp 清理，可复现性抽查，requirements.txt 与支撑材料 zip 打包 | `mm-workflow`、`mm-review` |

## 核心能力速览

### 算法库与选型防护 · `mm-algorithm`

- **精选算法库**：基础数值、经典优化、图论与网络优化、群体智能、机器学习与深度学习、统计与数据分析、异常检测与不确定性、参数反演与生存分析、文本与空间分析、超参搜索、综合评价与决策、物理与工程建模、信号处理、前沿创新方法、时序基础模型（TimesFM 3 等）。
- **11 条算法误用红线**：小样本不上深度学习；t-SNE / UMAP 只用于可视化；时序禁止随机切分；AHP 必报 CR；熵权 / CRITIC 先统一指标方向；GM(1,1) 必做级比与后验差检验；K-means 给定 k 依据；类别不平衡禁只报 accuracy；相关不等于因果；区间预测必报经验覆盖率；高成本方法先过可行性门槛。
- **分题型最低基线**：预测、优化、分类、评价排序、微分方程、聚类/异常各自给出必备基线（存于 `mm-writing`「基线对照清单」）；缺基线的提升百分比一律不成立。
- **选择 / 实现速查**：问题特征 → 推荐算法；算法类别 → 推荐库与等价替代。另有 `references/last-question.md`：多问递进与最后一问方法论（复用核对 → 8 类新增要求决策表 → 纸面先算 → 改进取舍）。

### 代码实现 · `mm-coding`

- GA / SA 关键要点、多格式数据读取模块（xls / xlsx / xlsm / csv / tsv / txt，自动识别 UTF-8(BOM) / GBK 与分隔符）
- 调参与算力预算：高成本方法先小规模验证；超参搜索先定试验上限与早停规则；失败按退化链记录
- 时序基础模型 TimesFM 3 接口与 2.5 权重回退；全局随机种子 `plot_style.SEED` 单点定义；`requirements.txt` 版本锁定

### 论文写作与排版 · `mm-writing` · `mm-latex`

- **匿名一票否决**：全文任何位置（含页眉页脚、图片、代码注释、文件名）禁止出现姓名、学校、赛区、队号、指导教师，页眉必须留空
- **双格式交付**：`.tex` 源文件 + `.pdf` 成品 + `.docx` Word（pandoc 转换，公式为 OMML 原生数学格式）
- **页面设置**：A4、四边 2.5cm；中文正文宋体小四、西文与数字 Times New Roman；页码页尾居中，摘要页即第 1 页
- **结构规范**：题目、摘要（800–1000 字）、关键词同页；模型假设用三线表（4–6 条，含合理性说明）；全文表格禁竖线
- **公式规范**：核心公式独立编号并在正文引用；推导从简；检测量公式全文仅首次定义一次
- **正文表述**：问题—回应结构，每问结尾给出明确结论段；跨问承上启下；去 AI 化句式自查
- **参考文献**：GB/T 7714 格式，5–8 篇，至少 2 篇近 5 年文献、1 篇英文文献，每条经外部检索逐字段核验

### 出版级可视化 · `mm-visualization`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/gates.png">
  <img src="assets/gates.png" alt="出图四关">
</picture>

![内置模板画廊](assets/gallery.png)

- **问题驱动选图**：画图前立图表合同（一句话核心结论 + 逐图证据链 + hero 面板），过反冗余审计（同数据两画法 / 子集重复 / 可相互推导即合并），图数由独立子问题数决定
- **数据门禁与四轮质检**：渲染前逐图校验信号强度（相关 ≥0.3、ROC 分离度 ≥0.15、组间差异等），不通过禁止硬画；渲染后按反模式 → 代码合规 → 视觉逻辑 → 产物目视四轮质检，FAIL 修复重渲
- **Nature 三色职责配色**：颜色只承担身份（主角蓝打头）、方向（红绿仅表增减并带 ↑/↓）、层级（`TONE_RAMP` 明度）三种职责，基准恒为灰；禁 jet / rainbow / 纯黑 / 脚本内硬编码色值
- **统一样式模块**：`references/plot_style.py` → 复制到 `code/plot_style.py`，色板、色图、纹理、三档尺寸、分级字号与样式助手单点定义
- **一次调用模板**：`references/plot_templates.py` 内置 11 个函数（热力图、Pareto、龙卷风、雷达、甘特、ROC、脊线、配对箱线散点、边际密度散点、瀑布、分组小提琴）
- **流程图与高频模板**：问题分析流程图代码模板（内容 dict 驱动 + 自动正交连线 + 字宽门禁）；三维曲面、拟合+残差、迭代收敛模板；英文赛标注细则与 `FIG_HALF` 半栏尺寸

### 联网检索与引用 · `mm-research`

- 五类检索用途与触发时机：题目背景、全网已有思考、高端建模方法、高水平论文、高 star GitHub 项目
- 逐字段引用查证：Crossref / DOI / 出版商官网 / CNKI 等入口逐一探测；检索返回的元数据为准；查不到即放弃引用，不凭记忆补全
- 交付检索记录与查证台账；联网不可用时走降级分支并显式标注“本次未联网查证”

### 质量闭环 · `mm-review` · `mm-scoring`

| 维度 | 分值 | 评分依据 |
| :--- | ---: | :--- |
| 摘要 | 30 | 结构完整性、数值具体性、递进关系、与正文一致性 |
| 算法 / 模型正确性 | 20 | 数学推导无误、约束完备、求解结果合理、参数依据可回溯 |
| 创新性 | 20 | 方法创新度、跨学科融合、自定义指标构建、以先验调研为据 |
| 写作能力 | 15 | 逻辑连贯、学术语态、数据支撑、无空泛表达与 AI 痕迹 |
| 排版 | 15 | 格式规范、图表完整、符号一致、匿名合规、著录格式合规 |
| **合计** | **100** | **≥ 85 分方可最终输出** |

`mm-review` 按致命 / 严重 / 中等 / 轻微四级列出检查项并指回唯一判据出处；`mm-scoring` 给出逐项扣分细则、可回溯性前置校验与评分输出模板。低于 85 分针对性修改后重评，最多 3 轮，熔断后输出当前版本并标注「需人工复核」。

## 环境依赖

以下依赖在阶段零自动预检，缺失项将自动安装或给出安装指引。

| 依赖 | 用途 | 安装方式 |
| :--- | :--- | :--- |
| TeX Live / MiKTeX（xelatex） | 编译 LaTeX 生成 PDF | 官网安装 |
| pandoc | LaTeX → Word，公式自动转 OMML | `winget install pandoc` 或官网下载 |
| Python 3.8+ | 数值计算、机器学习与绘图 | 官网安装 |
| python-docx / PyMuPDF / openpyxl / xlrd | Word 版式微调、PDF 与 Excel 数据读取 | `pip install python-docx pymupdf openpyxl xlrd` |
| numpy / pandas / scipy / matplotlib / seaborn | 数值计算、优化求解与绘图 | `pip install` |
| pulp / cvxpy / scikit-learn / xgboost / networkx / statsmodels | 规划建模、机器学习、图论、统计推断（按题选用） | `pip install` |
| graphviz / kaleido | 复杂架构图 / plotly 静态导出（可选） | 按需安装 |

```bash
pip install numpy pandas scipy matplotlib seaborn openpyxl xlrd python-docx pymupdf pulp cvxpy scikit-learn xgboost networkx statsmodels
```

按题需要另装：`lightgbm`、`ortools`、`pymoo`、`prophet`、`PyWavelets`（导入名 `pywt`）、`timesfm[torch]`（Python ≥ 3.10，权重非商业许可）、`shap`、`geopandas` / `folium`、`adjustText`、`optuna`、`catboost`、`lmfit`、`lifelines`、`filterpy`、`EMD-signal`（导入名 `PyEMD`）、`simpy` / `mesa`、`esda` / `pykrige`、`jieba`、`gplearn` / `pysr`、`dowhy` / `econml`、`torch` / `deepxde` / `stable-baselines3` + `gymnasium` / `torch-geometric` 等。

## 目录结构

**仓库文件**

```text
mathmodel-skills/
├── skills/
│   ├── math-modeling-helper/          # 总入口：判级 + 路由 + 硬约束速览
│   │   └── SKILL.md
│   ├── mm-workflow/                   # 阶段零～七执行细则
│   ├── mm-algorithm/
│   │   ├── SKILL.md
│   │   └── references/last-question.md
│   ├── mm-coding/
│   ├── mm-writing/
│   ├── mm-visualization/
│   │   ├── SKILL.md
│   │   └── references/
│   │       ├── plot_style.py          # 统一样式模块（整份复制到 code/）
│   │       ├── plot_templates.py      # 11 个一次调用图型函数
│   │       ├── chart-code-templates.md
│   │       └── flowchart.md
│   ├── mm-latex/
│   │   ├── SKILL.md
│   │   └── references/
│   │       ├── paper-template.tex     # 可编译 LaTeX 精简模板
│   │       └── word_postprocess.py    # python-docx 版式微调
│   ├── mm-research/
│   ├── mm-review/
│   └── mm-scoring/
├── .claude-plugin/                    # Claude Code 插件与市场清单
├── assets/                            # README 配图（dark/ 为深色主题）
├── LICENSE
├── README.md
└── README.en.md
```

**建模产出目录**（技能运行后生成）

```text
第X题_赛题简称/
└── answer/
    ├── requirements.txt  # 依赖版本清单（阶段四生成，随阶段七打包交付）
    ├── code/             # Python 代码（q1_*.py、q2_*.py，含 plot_style.py + plot_templates.py）
    ├── figures/
    │   ├── final/        # 交付图（语义命名，须被论文引用）
    │   └── tmp/          # 调试图（与正式版同品质，交付前整体删除）
    └── paper/            # paper.tex + paper.pdf + paper.docx
```

## 更新日志

<details open>
<summary><b>V1.0.0</b>（当前版本 · 拆分自 math-modeling-skill V3.4.1）</summary>

**架构**

- 将上游单文件 `SKILL.md`（206,858 字节 / 2,988 行）拆分为 1 个总入口 `math-modeling-helper` + 9 个子技能：`mm-workflow`、`mm-algorithm`、`mm-coding`、`mm-writing`、`mm-visualization`、`mm-latex`、`mm-research`、`mm-review`、`mm-scoring`
- 原 8 章规范正文零删减；跨章交叉引用由「第N章」改写为子技能名，`§5.N` 排版条款编号保持不变（判据仍单点定义在 `mm-latex`）
- 大块代码与模板抽入各技能 `references/` 按需读取：`plot_style.py`、`plot_templates.py`、高频图表代码模板、流程图专项规范、LaTeX 精简模板、Word 后处理脚本、最后一问方法论
- 总入口新增：A/B 服务分级与 B 级子集、八阶段总览、子技能路由表、按服务级别的加载路径、6 条硬约束速览

**文档与分发**

- 新增按需加载架构图与新版中英 banner（深浅双主题）；沿用上游 `workflow` / `gates` / `gallery` 配图
- 新增 `.claude-plugin/` 插件与市场清单，支持 Claude Code 插件方式安装
- README 实测各场景加载字节量：润色 20.3% / 算法咨询 13.4% / 单问代码 42.7% / 完整建模 71.7%（不含按需 `references/`）

**内容优化**

- 触发描述总长由 1,867 字符精简至 1,095 字符（目录常驻开销约降四成），保留赛事与任务触发词
- 总入口补充 `references/` 按需读取约定与子技能调用指引；统一交叉引用措辞与中英文标点间距
- 精简后各场景实测加载量：润色 40.9 KB / 算法咨询 27.1 KB / 单问代码 86.2 KB / 完整建模 144.8 KB

</details>

<details>
<summary><b>上游版本历史</b></summary>

内容基线为上游 [math-modeling-skill](https://github.com/Escap1ng/math-modeling-skill) **V3.4.1**；V3.1.0–V3.4.1 的新增与修正（工作流分级、阶段七终检、TimesFM 3、11 条误用红线、基线对照、出图四关、最后一问方法论等）完整继承，详见上游仓库 README 的更新日志。

</details>

## 许可证与致谢

- **License** —— [MIT](LICENSE) © 2026 Escap1ng
- **内容来源** —— 拆分自 [Escap1ng/math-modeling-skill](https://github.com/Escap1ng/math-modeling-skill)（MIT），感谢上游对建模规范、模板与配图的整理
- **可视化方法** —— 选图论证与部分图型模板内化自 [TingxiYu/academic-figure-skill](https://github.com/TingxiYu/academic-figure-skill)（Apache-2.0），视觉参数已换算到本项目 `plot_style.py` 契约
- **配图** —— `assets/` 下 `workflow` / `gates` / `gallery` 沿用上游资产；`banner` / `skills-map` 为本项目重绘

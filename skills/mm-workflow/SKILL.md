---
name: mm-workflow
description: "数学建模八阶段工作流执行细则（CUMCM/MCM/ICM/MathorCup）：阶段零环境预检、阶段一赛题分析与背景调研、阶段二工作目录创建、阶段三算法选择、阶段四代码实现、阶段五论文输出（PDF+Word）、阶段六评分与优化迭代、阶段七打包与匿名终检。执行完整建模流程、跑某个具体阶段或查阶段规范时加载（判级与子技能路由见 math-modeling-helper）。"
---

# 八阶段工作流细则（A 级完整建模，强制执行）

> 本 skill 为 math-modeling-helper 技能包的阶段执行细则；判级（A/B）、子技能路由与全局硬约束见 math-modeling-helper。各阶段配套规范按需加载：mm-research（阶段一）、mm-algorithm（阶段三）、mm-coding + mm-visualization（阶段四）、mm-writing + mm-latex（阶段五）、mm-review + mm-scoring（阶段六）。

### 阶段零：环境预检（前置检查）

**在开始建模前，必须检查以下环境依赖是否可用**：

1. **编译环境**：
   - 检查 `xelatex` 是否可用（用于生成PDF）
   - 若不可用，提示安装 TeX Live 或 MiKTeX
2. **Python依赖**：
   - 检查 `python-docx`（用于 Word 版式后处理微调）
   - 检查 `PyMuPDF`（用于读取PDF数据）
   - 检查 `openpyxl`（用于读取 .xlsx 数据）；若赛题附件含旧版 `.xls` 文件，另需 `xlrd`（openpyxl 不支持 .xls 二进制格式），缺失时安装 `pip install xlrd`
   - 若缺失，自动执行 `pip install python-docx pymupdf openpyxl`
3. **数值与绘图库（核心，无条件检查）**：
   - 检查 `numpy`、`pandas`、`scipy`、`matplotlib`、`seaborn`
   - 若缺失，自动执行 `pip install numpy pandas scipy matplotlib seaborn`
   - 若需 plotly 静态导出（桑基图等），检查 `kaleido`；缺失时安装 `pip install kaleido`
4. **Word 转换工具**：
   - 检查 `pandoc` 是否可用（LaTeX→Word 转换必需，公式自动转 OMML 原生数学格式）
   - 若缺失，提示安装 pandoc（`winget install pandoc` 或官网下载），并提醒其为系统级安装、非 pip 可装
   - 可选：`graphviz`（复杂架构图，见 mm-visualization"流程图专项规范"）
5. **算法专用库（阶段零不预装，延迟到阶段三补检）**：
   - `pulp`、`cvxpy`、`scikit-learn`、`xgboost`、`networkx`、`statsmodels`、`pymoo`、`prophet`、`PyWavelets`、`lightgbm`、`ortools`、`timesfm[torch]`（时序基础模型，Python≥3.10）、`shap`、`geopandas`、`folium`、`adjustText`、`optuna`、`catboost`、`lmfit`、`lifelines`、`filterpy`、`EMD-signal`、`simpy`、`mesa`、`esda`、`pykrige`、`jieba`、`gplearn`、`dowhy`、`econml`、`torch`、`deepxde`、`stable-baselines3`+`gymnasium`、`torch-geometric`、`pysr`（需 Julia）按题目需要才装，阶段零一律不预装
   - 阶段三选定算法后，对照「算法实现速查」表逐库检查可用性；缺失即装，安装失败则退化为该表给出的等价替代方法
6. **联网检索能力（阶段一背景调研与 mm-research 引用查证的前置依赖）**：
   - 检查当前运行环境是否具备联网检索/抓取能力：内置网页搜索或网页读取工具、浏览器类工具（导航 + 取正文），或可用的 HTTP 客户端。**不要假定工具名**，以本环境实际暴露的为准
   - 探测两件事并分别记录：① 能否用关键词搜到结果；② 能否取回指定 URL 的正文。二者可只有一个可用
   - **判定结果必须写进环境状态报告**，分三档：`可用` / `部分可用`（只能搜或只能取正文）/ `不可用`
   - **降级分支（不可用或部分不可用时强制执行）**：
     - 阶段一「背景调研」改为仅依据赛题文本与附件数据；论文"问题背景与重述"章**不得**再写"联网调研所得"，未经查证的事实性背景一律不写
     - mm-research 引用查证：只著录用户提供的或赛题附件中已给出的文献；**禁止**凭模型自身知识补全任何文献字段（作者/刊名/卷期/页码/年份/DOI 一律不得推测）
     - 参考文献凑不满 mm-research 数量建议时，如实说明"本次未联网查证，文献仅含用户提供项"，不得为凑数编造
     - 环境状态报告与最终交付说明中都必须显式标注"本次未联网查证"

**输出**：环境状态报告（哪些可用、哪些已自动安装、哪些需用户手动处理、哪些留待阶段三补检、联网检索能力属于哪一档及本次可用的检索入口清单）

### 阶段一：赛题分析与背景调研

**不输出给用户**，仅作为建模依据：

1. **联网调研**（检索入口、带回什么与纪律见 mm-research"检索用途与触发时机"；能力判定与降级分支见阶段零第 6 项）：
   - **题目背景**：赛题出处、实际应用场景、行业术语、数据含义、相关政策法规，作为建模依据与论文"问题背景与重述"章的材料来源
   - **全网已有思考**：同题或同类题的公开解析、往年思路与讨论，用于定位本题真正的难点与切入点；只看不动笔，检索式与结论记入检索记录
2. **问题本质**：核心问题是什么？属于哪类问题（优化/预测/评价/分类/微分方程）？
3. **已知条件**：可用数据、约束条件（资源/时间/物理）
4. **输出目标**：每个子问题需要什么形式的结果（数值/曲线/方案/排序）
5. **数据与问题对应关系**：逐问列出其使用的数据表/文件；若一题一个数据，则数据处理融入对应问题的分析与求解中；若所有问题共用一套数据，则论文单独设一级标题"五、数据处理"集中处理。

### 阶段二：工作目录创建

```bash
第X题_赛题简称/
└── answer/         # 所有建模产出统一存放于 answer 文件夹下
    ├── requirements.txt  # 依赖版本清单（阶段四「可复现性」生成，随阶段七打包交付）
    ├── code/           # Python代码（按问题编号：q1_*.py, q2_*.py；含 plot_style.py 统一样式模块 + plot_templates.py 简单图型函数）
    ├── figures/
    │   ├── final/      # 交付图（语义命名：fig{图号}_{题型}_{内容}.png/pdf；图号未定前一律以 figN_ 占位、插入论文时替换，分辨率按 mm-visualization 分级 DPI 策略，须被论文 .tex 引用）
    │   └── tmp/        # 调试图（与正式版同品质、同分辨率；交付/打包前整体删除）
    └── paper/          # 论文（paper.tex + paper.pdf + paper.docx）
```

### 阶段三：算法选择（A 级内部推理，不输出）

**A 级不输出给用户**，仅在内部完成并择优；B 级算法咨询时本阶段结论即交付物，须输出（见 math-modeling-helper「工作流分级」）：

1. **候选算法生成**：针对每个小问，结合问题类型、数据规模、约束条件，从 mm-algorithm 算法库中筛选 2–3 种可行算法；问题特征 → 推荐算法的映射见「算法选择速查」。
2. **联网补前沿**（见 mm-research"检索用途与触发时机"）：检索本题类型的近年新方法、交叉学科方法与综述，以及同方法或同应用域的高水平论文；把过得了下方「拟合性优先于高级性」判据的方法并入候选，检索式、命中与采纳理由记入检索记录。mm-algorithm 算法库是静态的，创新性主要靠这一步补。
3. **内部比对**：从求解精度、计算复杂度、鲁棒性、可解释性、实现可行性五个维度，对候选算法进行量化或定性评估。
4. **择优决策**：选择综合质量更优的算法作为本问的求解方案，直接进入阶段四的代码实现与论文写作。选定后按阶段零第 5 项对照「算法实现速查」补检该算法所需库。

**论文中仅呈现最终采用的算法**：在“模型建立与求解”章节说明选择理由，简要提及 1 种未采用的替代方案及其不选原因，无需输出完整对比表格。

**要求**：

- **算法选型核心原则：拟合性优先于高级性**——首选与问题结构、数据规模、约束条件最匹配的算法（保证可求解、结果可靠、可解释），再在匹配基础上考虑创新性；禁止为炫技强行引入与问题不适配的高深算法，导致求解困难或结论不可信
- **选型必过误用红线**：候选与最终方案均须逐条对照 mm-algorithm「算法误用红线」自查，命中即换方案或补做校验
- 至少 1 个候选算法具有明显创新性（可引入交叉学科方法）
- 最终方案的数学描述使用学术语态，公式独立呈现
- 形成逻辑闭环，控制字数

### 阶段四：代码实现

**技术栈（按用途分类，无先后优先级，按题目需要选用）**：

- 基础数值与可视化：numpy, scipy, pandas, matplotlib, seaborn
- 优化建模：pulp, cvxpy, scipy.optimize
- 机器学习：scikit-learn, xgboost
- 数据读取：PyMuPDF（PDF）、openpyxl（.xlsx/.xlsm）、xlrd（.xls）、pandas（CSV/TSV/TXT）

**动手前先查现成实现**（见 mm-research"检索用途与触发时机"）：按「算法实现速查」确认目标算法有无成熟库可直接调用；库覆盖不到的部分再检索高 star GitHub 项目，把仓库名、star 数、许可证与复用判断记入检索记录。许可证缺失或不允许该用途的一律不复用；附录中改写自开源项目的代码须注明来源与许可证。

**代码规范**：

- 完整可运行，保存至 `code/` 文件夹
- 使用 numpy 向量化操作
- 关键参数通过注释说明
- 输出清晰的结果摘要
- **可复现性（强制）**：含随机性的脚本一律 `from plot_style import SEED`，使用 `np.random.default_rng(SEED)`（用 random 模块时另加 `random.seed(SEED)`）；种子只在 plot_style.py 定义一处，各脚本不得另写数值；种子值记入支撑材料 README.txt
- **调参与算力预算**：超参搜索先定试验上限与早停规则，高成本方法先过小规模可行性验证（见「调参与算力预算」）
- **依赖清单**：交付前按实际用到的库生成 `answer/requirements.txt`（锁定版本号），覆盖代码全部第三方 import，随阶段七打包交付
- 可视化保存至 `figures/final/`，学术风格，分辨率按 mm-visualization 分级 DPI 策略，样式与配色遵循 mm-visualization 可视化规范，建议使用统一样式模块 `code/plot_style.py`（见 mm-visualization）；出图前先过 mm-visualization「选图论证与反冗余审计」立图表合同，渲染前过「渲染前数据门禁」，渲染后过四轮质检

### 阶段五：论文输出

**输出物（必须同时生成 PDF 与 Word）**：

- `.tex` 源文件 + `.pdf` 成品论文
- `.docx` Word 文档
- 存放至 `paper/` 文件夹
- 图片路径使用相对路径 `../figures/final/fig2_surface_obj.png`（语义命名，见阶段二目录规范）

**生成命令（PDF 与 Word 均需执行）**：

```bash
# 1. 生成 PDF
cd paper
xelatex -interaction=nonstopmode paper.tex
xelatex -interaction=nonstopmode paper.tex

# 2. 生成 Word（pandoc 将 LaTeX 转为 .docx，公式自动转为 Word 原生数学格式 OMML）
pandoc paper.tex -o paper.docx
# 若公式/表格版式需进一步微调，再用 python-docx 后处理（禁止用文本模拟公式）
```

**技术栈**：

- LaTeX：xelatex 编译
- Word：pandoc 从 LaTeX 转换生成 .docx（公式自动转为 OMML，见上方生成命令）
- Word 版式微调：python-docx 补充页眉留空/页码/字体（公式勿用 python-docx 手工插入，模块见 mm-latex"Word 文档后处理模块"）

**规范出处**：论文结构与摘要/正文写作要求见 mm-writing；LaTeX 页面设置、排版强制规范与模板见 mm-latex；联网检索用途、参考文献格式与查证见 mm-research。

### 阶段六：论文评分与优化（强制执行）

论文生成后，**必须**按百分制评分体系进行量化评估。低于 85 分须针对性优化后重新评分，**≥85 分方可最终输出**。

> **本阶段是定稿门槛（85 分）与熔断轮次（3 轮）的唯一出处**；mm-scoring 只定义分值构成与扣分细则，不复述门槛线。

**规范出处**：评分维度、权重与逐项扣分细则见 mm-scoring；扣分项的具体修复动作对照 mm-review 论文质量自检清单。

**评分流程**：

1. 逐项打分并记录扣分理由
2. 汇总总分，判定是否达标
3. 若 $S < 85$：列出具体扣分项 -> 针对性修改 -> 重新评分
4. 若 $S \geq 85$：进入阶段七打包与匿名终检，通过后输出最终交付物，附评分表

**熔断机制**（防止无限循环）：

- 最大优化轮次：**3 轮**
- 若 3 轮后仍未达标（$S < 85$）：经阶段七终检后输出当前版本论文，附评分表与剩余扣分项说明，明确标注"未达 85 分标准，需人工复核"
- 每轮优化必须有明确改进动作，禁止无实质性修改的空转

### 阶段七：打包与匿名终检（强制执行）

阶段六达标（或熔断放行）后、交付前执行终检与打包，**全部通过方可交付**。本阶段仅适用 A 级；B 级交付不打包，但匿名与种子可复现要求仍须满足（见 math-modeling-helper「工作流分级」共同纪律）。

**1. 匿名终检（一票否决，判据同 §5.0）**：

- 扫描 paper.tex / paper.docx / paper.pdf 全文：参赛者姓名、学校、赛区、队号、指导教师（含拼音与英文变体）
- 扫描全部文件名（代码、图片、支撑材料、zip 包名）与代码注释中的身份信息
- 逐张目视检查 figures/final/ 图片：不得含学校水印、名称、校徽
- 检查文档元数据：PDF 作者/制作者字段、Word 文档属性不得含身份信息；页眉留空、页脚仅页码
- 任一项命中：按 §5.0 修复后复检该项

**2. 交付完整性与可复现性**：

- paper.pdf 与 paper.docx 均存在且可正常打开、内容一致（判据同 mm-review"输出文件完整性"）
- `answer/requirements.txt` 存在，覆盖代码实际 import 的全部第三方库并锁定版本号
- figures/final/ 与 paper.tex 引用双向核对（下方自动核对代码）：无"已生成未被引用"的图，无"被引用但缺文件"的图
- figures/tmp/ 已整体删除；answer/ 下无调试残留
- 环境状态报告、检索记录、查证台账齐备（判据同阶段零与 mm-research）
- **可复现性抽查**：至少抽 1 问代码在干净目录重跑（同种子），关键数值与论文一致；不一致须排查随机性未固定/数据路径/依赖版本漂移并修复

```python
# 自动核对：figures/final 与 paper.tex 引用双向匹配（在 answer/ 下运行）
# 按去扩展名文件名比对：兼容无扩展名引用与 png/pdf 双格式同名图
import os
import re

def check_figure_refs(answer_dir='.'):
    with open(os.path.join(answer_dir, 'paper/paper.tex'), encoding='utf-8') as f:
        tex = f.read()
    refs = re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', tex)
    ref_stems = {os.path.splitext(os.path.basename(p))[0] for p in refs}
    final_dir = os.path.join(answer_dir, 'figures/final')
    file_stems = {os.path.splitext(f)[0] for f in os.listdir(final_dir)
                  if f.lower().endswith(('.png', '.pdf', '.jpg', '.jpeg'))}
    unused = file_stems - ref_stems    # 已生成但未插入论文的图：补插或删除
    broken = ref_stems - file_stems    # 论文引用但缺图文件：补生成或改路径
    return unused, broken

unused, broken = check_figure_refs()
if unused or broken:
    raise SystemExit(f'图片引用核对未通过：未引用={sorted(unused)}，缺失={sorted(broken)}')
```

**3. 支撑材料打包（zip 结构）**：

```
第X题_赛题简称_支撑材料.zip
├── paper/            # paper.pdf + paper.docx + paper.tex
├── code/             # 全部可运行代码（含 plot_style.py；注释已匿名化）
├── figures/final/    # 交付图（仅论文引用到的）
├── requirements.txt  # 依赖版本（pip install -r requirements.txt 还原环境）
└── README.txt        # 运行说明：Python 版本、安装命令、执行顺序 q1→qN、随机种子说明
```

- zip 包名与内部任何路径不得含身份信息
- 附录A 支撑材料清单与 zip 实际内容逐项一致；不一致时修正清单或包内容
- 提交形式以所报赛事官方通知为准（如国赛要求论文与支撑材料分开提交）；上述结构为支撑材料的默认组织方式

**4. 交付说明**：附评分表与环境状态报告（含联网档位）；熔断放行时另附剩余扣分项说明。

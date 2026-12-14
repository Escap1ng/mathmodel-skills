---
name: mm-coding
description: "数学建模代码实现规范：遗传算法（GA）/模拟退火（SA）实现要点、多格式数据读取模块（xls/xlsx/xlsm/csv/tsv/txt，编码与分隔符自动识别）、调参与算力预算、TimesFM 3 时序基础模型接口、随机种子可复现性与 requirements.txt 依赖锁定。编写、审查或复现建模代码时加载。"
---

# 代码实现规范

> 适用：阶段四代码实现、可复现性与依赖清单、算法专用库补检。环境预检见 mm-workflow 阶段零；算法实现选库见 mm-algorithm「算法实现速查」；出图规范见 mm-visualization。

#### 遗传算法（GA）

参数为启发式文献的经验常用范围，须按问题规模与解空间调整并在论文中说明取值依据：种群规模 100–200、最大迭代 100–200、交叉率 0.8–0.9、变异率 0.01–0.15（连续优化取低端、组合优化可取高端）、精英保留 5%–10%。

**必须包含**：智能初始化、自适应变异、重启机制、精英保留。
**输出要求**：迭代收敛曲线图、最优解决策变量表、与基准方案对比（提升百分比）。

#### 模拟退火（SA）

经验起点：初始温度 1000、终止温度 1e-8、冷却系数 0.9–0.99、每温度迭代 100 次；初始温度按目标函数量级标定，冷却系数与迭代数权衡解质量与耗时。

#### 数据读取模块

```python
import os
import fitz  # PyMuPDF
import openpyxl
import pandas as pd

def load_data(file_path):
    """统一数据加载入口：表格类返回 DataFrame，PDF 与纯文本赛题返回 str"""
    ext = os.path.splitext(file_path)[1].lower()
    if ext == '.pdf':
        return read_pdf(file_path)
    elif ext in ('.xlsx', '.xlsm', '.xls'):
        return read_excel(file_path)
    elif ext in ('.csv', '.tsv', '.txt'):
        return read_text_table(file_path)
    else:
        raise ValueError(f"不支持的数据格式: {ext}")

def read_pdf(file_path):
    """使用 PyMuPDF 读取 PDF 文本"""
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text

def read_excel(file_path):
    """使用 pandas 读取 Excel：openpyxl 仅支持 .xlsx/.xlsm，旧版 .xls 必须用 xlrd 引擎"""
    ext = os.path.splitext(file_path)[1].lower()
    if ext == '.xls':
        return pd.read_excel(file_path, engine='xlrd')   # 需 pip install xlrd
    return pd.read_excel(file_path, engine='openpyxl')

def read_text_table(file_path):
    """读取 CSV/TSV/TXT：依次尝试常见编码与分隔符；.csv/.tsv 恒返回 DataFrame，
    .txt 无法分成多列表格时返回原始文本（赛题说明类 TXT）。无需额外依赖（pandas + 内置 open）"""
    ext = os.path.splitext(file_path)[1].lower()
    seps = ('\t',) if ext == '.tsv' else (',', '\t', ';')
    for enc in ('utf-8-sig', 'gbk'):          # 国赛附件常见 UTF-8 带 BOM 与 GBK 两种编码
        decoded = False
        for sep in seps:
            try:
                df = pd.read_csv(file_path, sep=sep, encoding=enc)
            except (pd.errors.ParserError, UnicodeDecodeError, ValueError):
                continue
            decoded = True
            if df.shape[1] > 1 or ext != '.txt':
                return df
        if decoded:                            # 单列 .txt：该编码可读但分不出表格，按纯文本返回
            with open(file_path, 'r', encoding=enc, errors='replace') as f:
                return f.read()
    raise ValueError(f'无法解码文件（已尝试 utf-8/gbk）: {file_path}')
```

#### 调参与算力预算（高成本方法选用前执行）

**先过可行性门槛，再全量**：强化学习、PINN/算子学习、深度学习、时序基础模型等高成本方法，先在小规模设置下跑通（抽样数据 / 短训练步数 / 短预测步长），确认三件事再投入全量：① 能收敛或给出可用输出；② 单次运行耗时可接受；③ 优于本题基线（见「基线对照清单」）。任一不满足即按「拟合性优先于高级性」退化为轻量方法，并在环境状态报告与正文说明退化原因。

**搜索预算**：超参搜索须先定预算再开跑——试验次数上限（建议 30–100 次，按单次耗时反推）、搜索空间与取值依据、早停/剪枝规则；预算、最优参数与搜索曲线记入支撑材料，正文说明取值依据（mm-scoring"参数设置无依据"扣分项据此判定）。禁止无上限网格搜索。

**算力与依赖门槛**：无 GPU 时优先 CPU 可跑的方法；深度模型须显式声明设备与耗时。库的额外运行时依赖须在选型时确认（如 PySR 首次导入安装 Julia、时序基础模型需下载权重），不可用即按阶段零第 5 项退化。

**失败退化链**：安装失败 / 权重下载失败 / 超时 / 不收敛 → 换同表等价实现 → 仍不行则退化为轻量方法，并在检索记录与交付说明中记录退化路径，不得静默换算法。

#### 时序基础模型 TimesFM 3（前沿，选用时执行）

- **安装**：`pip install "timesfm[torch]"`（PyPI 3.0.2，2026-09；Python≥3.10，与 README 的 Python 3.8+ 底线冲突时以该库要求为准或放弃选用）。权重首运行从 HuggingFace 下载；不可用时改 ModelScope 镜像（`AI-ModelScope/timesfm-2.0-500m-pytorch` 等，仅 2.x 系），下载失败按阶段零第 5 项退化 Prophet/ARIMA/GM(1,1) 并在环境状态报告注明
- **选型纪律**：仅用于非商业学术用途（竞赛属此）；3.0 权重为 `timesfm-non-commercial-license-v1.0`（微调产物同受限制），商用/生产须换 2.5 权重（Apache-2.0）或走 Google Cloud 授权服务；论文须注明模型版本、checkpoint 与权重许可。零样本结果必须与本题基线（ARIMA/Prophet/GM(1,1)）同留出集对比 MAE/RMSE 后才可作主模型；分位数区间须报经验覆盖率，不得只报点误差
- **可复现性**：checkpoint、推理设置（device/归一化/对称平均开关）记入支撑材料 README.txt；预测为确定性推理，随机性仅来自数据划分（沿用 SEED）

```python
# TimesFM 3.0 零样本预测（单变量 / 多变量+协变量）
import numpy as np
from timesfm3 import ModelConfig, TimesFM3Evaluator

forecaster = TimesFM3Evaluator(ModelConfig(
    checkpoint_path='google/timesfm-3.0-pytorch',   # 权重非商业许可，见选型纪律
    per_core_batch_size=16,
    device='cuda' if torch.cuda.is_available() else 'cpu',   # import torch 自行补
))

# 单变量：批量传入不等长一维序列
out = list(forecaster.predict_batch([history.astype(np.float32)],
                                    horizon=H, return_quantiles=True))[0]
point, quant = out.forecast, out.quantiles        # (H,) 与 (H, 9)：0.1–0.9 分位数

# 多变量+协变量：target (n_variates, ctx)；仅过去协变量 (k, ctx)；已知未来协变量 (m, ctx+H)
out = list(forecaster.predict_batch(
    contexts=[target], horizon=H,
    past_only_covariates=[past_only], past_future_covariates=[past_future],
    return_quantiles=True))[0]                    # forecast (n_variates, H)

# 2.5 回退（Apache-2.0 权重、单变量+XReg）：接口不同，勿混用
# model = timesfm.TimesFM_2p5_200M_torch.from_pretrained('google/timesfm-2.5-200m-pytorch')
# model.compile(timesfm.ForecastConfig(max_context=1024, max_horizon=256,
#               use_continuous_quantile_head=True))
# point, quant = model.forecast(horizon=H, inputs=[history])   # quant 末维 10：均值+9 分位
```

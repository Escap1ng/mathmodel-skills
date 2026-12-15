# 高频图表代码模板

> 只保留布局/对齐易错的复杂图型代码（三维曲面、拟合+残差、迭代收敛）；简单图型一律调用 `code/plot_templates.py` 中的函数，不现场手写。**函数化建议**：复杂模板在正式项目中也可封装为参数化函数并入 `code/plot_templates.py` 复用；样式统一走 `code/plot_style.py`，模板内勿重复设置 rcParams。

**模板1：三维曲面图（定比三维框 + 独立 colorbar）**

```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from plot_style import (DIVERGENT_CMAP, FS_LABEL, FS_TICK, FS_TITLE, save_fig)
# 冷暖双极（高值珊红/低值主角蓝）；单极数据或黑白打印变体换 SEQUENTIAL_CMAP

S = 1.35   # 大幅面 3D 图（9.2×7.2 in）字号整体放大一档；仍一律由 FS_* 派生，禁裸字号

fig = plt.figure(figsize=(9.2, 7.2))               # 3D 大图需更宽画布，故不用 FIG_FULL
ax = fig.add_axes([0.11, 0.05, 0.69, 0.88], projection='3d')   # 手动留位：左侧留 z 轴标签、右侧空出 colorbar，勿用 add_subplot + colorbar(ax=ax)（会压扁曲面）

norm = Normalize(vmin=Z.min(), vmax=Z.max())      # 色带上下限锁定数据极值，颜色与高度严格对应
surf = ax.plot_surface(X, Y, Z, cmap=DIVERGENT_CMAP, norm=norm,
    linewidth=0, antialiased=True, shade=True, alpha=0.96,
    rstride=1, cstride=1)                         # 大网格提速：rstride=cstride=max(1, Z.shape[0]//80)

ax.set_xlabel('参数 α', fontsize=FS_LABEL * S, labelpad=10)   # 图内标注一律中文（依赖 plot_style 的 CJK 字体回退）
ax.set_ylabel('参数 β', fontsize=FS_LABEL * S, labelpad=10)
ax.set_zlabel('目标值', fontsize=FS_LABEL * S, labelpad=14)
ax.set_xlim(X.min(), X.max()); ax.set_ylim(Y.min(), Y.max()); ax.set_zlim(Z.min(), Z.max())
ax.set_xticks(np.linspace(X.min(), X.max(), 6))   # 刻度手动等分，避免长小数挤占版面
ax.set_yticks(np.linspace(Y.min(), Y.max(), 6))
ax.set_zticks(np.linspace(Z.min(), Z.max(), 5))
ax.tick_params(labelsize=FS_TICK * S, pad=2)      # 刻度字号小于轴标签，密集刻度仍清晰
ax.view_init(elev=31, azim=42)                    # 俯角 31°/方位 42°：起伏与遮挡最平衡
ax.set_box_aspect((1.18, 1.45, 0.72))             # 关键：三维框物理比例独立于数据量程，防曲面压扁/拉长

for axis in (ax.xaxis, ax.yaxis, ax.zaxis):        # 三面透明 + 浅灰描边：去默认灰底，黑白打印仍有层次
    axis.pane.set_facecolor((1, 1, 1, 0))
    axis.pane.set_edgecolor('#d0d0d0')             # 3D 专用描边灰，不套用 2D 的 NEUTRAL_* 体系
ax.grid(True, color=(0.72, 0.72, 0.72, 0.65), linewidth=0.6)

cax = fig.add_axes([0.84, 0.23, 0.028, 0.48])      # 独立 colorbar 轴：窄条 + 半幅高，与曲面互不侵占
cbar = fig.colorbar(surf, cax=cax)
cbar.set_label('目标值', fontsize=FS_LABEL * S, labelpad=10)
cbar.set_ticks(np.linspace(Z.min(), Z.max(), 5))
cbar.ax.tick_params(labelsize=FS_TICK * S)
cbar.outline.set_linewidth(0.75)

ax.set_title('参数响应曲面', fontsize=FS_TITLE * S, pad=18)
save_fig(fig, '../figures/final/figN_surface_param.png', vector=True, dpi=200, tight=False)   # 密度类 3D 图按分级策略取 200 DPI；tight=False 防 z 轴标签被裁
```

**热力图**：`plot_templates.heatmap_corr(corr, path)`（上三角遮罩、发散色图、白格线、格内数值、300 DPI 均已内置）；黑白打印传 `grayscale=True`。

**模板2：拟合对比图（含置信带 + 残差子图）**

```python
import numpy as np
import matplotlib.pyplot as plt
from plot_style import (COLOR_BASELINE, COLOR_MAIN, FILL_ALPHA, FIG_TALL, FS_ANNOT,
                        FS_LABEL, NEUTRAL_BG, add_panel_label, save_fig, style_axes)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=FIG_TALL,
    gridspec_kw={'height_ratios': [3, 1], 'hspace': 0.12})

# 上图：拟合曲线 + 置信带（观测灰、模型主角蓝、置信带主角蓝淡填充）
ax1.scatter(x_data, y_data, s=20, c=COLOR_BASELINE, alpha=0.6,
            edgecolors='white', linewidth=0.5, label='观测值', zorder=3)
ax1.plot(x_fit, y_fit, color=COLOR_MAIN, linewidth=2.2, label='拟合曲线', zorder=4)
ax1.fill_between(x_fit, y_lower, y_upper,
    color=COLOR_MAIN, alpha=FILL_ALPHA, label='95% 置信区间', zorder=2)
ax1.text(0.02, 0.95, f'R² = {r2:.3f}   RMSE = {rmse:.3f}   n = {len(y_data)}',
         transform=ax1.transAxes, va='top', fontsize=FS_ANNOT, color=COLOR_BASELINE,
         bbox=dict(facecolor=NEUTRAL_BG, edgecolor='none', pad=2.5))   # 检测量写在图上，正文不再重复公式
ax1.set_ylabel('因变量 y')                        # 纯文本，禁 "$y$" 与中文混排（会变方框）
style_axes(ax1, grid='y'); add_panel_label(ax1, 'a')
ax1.legend(frameon=False, loc='lower right', fontsize=FS_LABEL)

# 下图：残差图（零线取基准灰虚线，±2σ 带用主角蓝淡填充）
residuals = y_data - np.interp(x_data, x_fit, y_fit)   # 拟合值插值到观测点，长度与 x_data 对齐
ax2.scatter(x_data, residuals, s=15, c=COLOR_MAIN, alpha=0.7,
            edgecolors='white', linewidth=0.3)
ax2.axhline(y=0, color=COLOR_BASELINE, linewidth=1.2, linestyle='--')
ax2.fill_between(x_data, -2*np.std(residuals), 2*np.std(residuals),
    color=COLOR_BASELINE, alpha=0.08)
ax2.set_xlabel('自变量 x')
ax2.set_ylabel('残差')
style_axes(ax2, grid='y'); add_panel_label(ax2, 'b')

save_fig(fig, '../figures/final/figN_fit_resid.png', vector=True)
```

**模板3：迭代收敛曲线（种群适应度 + 最优/均值适应度）**

```python
import numpy as np
import matplotlib.pyplot as plt
from plot_style import (COLOR_BASELINE, COLOR_INK, COLOR_MAIN, COLOR_MAIN_PALE, FIG_FULL,
                        FS_ANNOT, delta_annotation, save_fig, style_axes)

fig, ax1 = plt.subplots(figsize=FIG_FULL)

# 所有种群适应度（浅调散点作背景）：all_fitness 为 (n_gen, n_pop) 矩阵，展平后横坐标须用
# np.repeat 逐代对齐；>1万点时子采样 + rasterized，兼顾渲染速度与矢量文件体积
n_gen, n_pop = all_fitness.shape
gen_flat = np.repeat(generations, n_pop)      # 与 all_fitness.ravel() 一一对应
flat = all_fitness.ravel()
sub = slice(None, None, 2 * n_pop)            # 每隔 1 代取一批；点数极大时改为 5 * n_pop
ax1.scatter(gen_flat[sub], flat[sub], s=5, c=COLOR_MAIN_PALE, alpha=0.5,
            label='种群个体', rasterized=True, zorder=2)
# 最优适应度（主证据：主角蓝加粗）
ax1.plot(generations, best_fitness, color=COLOR_MAIN, linewidth=2.2,
         label='最优适应度', zorder=5)
# 均值适应度（支持信息：基准灰虚线）
ax1.plot(generations, mean_fitness, color=COLOR_BASELINE, linewidth=1.5,
         linestyle='--', label='均值适应度', alpha=0.9, zorder=4)

# 收敛代数：相邻代改进不足首代的 0.1% 即视为收敛（全程未收敛则取末代）；累计变化用方向色 + ↑/↓
delta = np.abs(np.diff(best_fitness))
conv_mask = delta < 0.001 * delta[0]
conv = int(np.argmax(conv_mask)) if conv_mask.any() else len(generations) - 1
ax1.axvline(generations[conv], color=COLOR_BASELINE, linewidth=0.8, linestyle=':')
if best_fitness[0] == 0:      # 首代为 0 时百分比无定义（delta_annotation 会返回 '—'），改报绝对增量
    gain, gcolor = f'Δ={best_fitness[-1] - best_fitness[0]:+.3f}', COLOR_INK
else:
    gain, gcolor = delta_annotation(best_fitness[0], best_fitness[-1], digits=1)
dx = -10 if conv > 0.7 * (len(generations) - 1) else 8   # 收敛靠右时文字翻到竖线左侧，避开右上角图例
ax1.annotate(f'收敛于第 {generations[conv]} 代，累计 {gain}',
             xy=(generations[conv], best_fitness[conv]), xytext=(dx, -22),
             textcoords='offset points', fontsize=FS_ANNOT, color=gcolor,
             ha='right' if dx < 0 else 'left')

ax1.set_xlabel('迭代代数')
ax1.set_ylabel('适应度值')
style_axes(ax1, grid='y')
ax1.legend(frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.20),
           ncols=3)              # 图例移到轴下方，右上角留给收敛标注（与标注重叠实测 0 px²）

save_fig(fig, '../figures/final/figN_converge_ga.png', vector=True)
```

**Pareto 前沿**：`plot_templates.pareto_front(obj_all, obj_pareto, path)`（背景点云、白心前沿、L1 折中解星标与灰虚线投影均已内置）。折中方案的选取依据须在正文说明（见 mm-writing "结果验证"多目标口径）。

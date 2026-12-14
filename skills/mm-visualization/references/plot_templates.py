# code/plot_templates.py —— 简单图型一次调用模块（样式全部取自 plot_style，禁 hex 与裸字号）
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from plot_style import (ACCENT_ORANGE, COLOR_BASELINE, COLOR_INK, COLOR_MAIN,
                        DIVERGENT_CMAP, SEQUENTIAL_CMAP, FIG_FULL, FIG_SQUARE,
                        FS_ANNOT, FS_TICK, FS_TITLE, NEUTRAL_DARK, NEUTRAL_LIGHT,
                        annotate_bars, identity_color, save_fig, style_axes)

def heatmap_corr(corr, path, title='参数相关性矩阵', cbar_label='相关系数', grayscale=False):
    """相关矩阵热力图：遮罩上三角 + 格内数值 + 白格线；grayscale=True 换单色顺序系供黑白打印"""
    fig, ax = plt.subplots(figsize=FIG_SQUARE)
    sns.heatmap(corr, mask=np.triu(np.ones_like(corr, dtype=bool), k=1),
                annot=True, fmt='.2f',
                cmap=SEQUENTIAL_CMAP if grayscale else DIVERGENT_CMAP,
                center=None if grayscale else 0,
                vmin=None if grayscale else -1, vmax=None if grayscale else 1,
                square=True, linewidths=0.6, linecolor='white',
                annot_kws={'fontsize': FS_TICK},
                cbar_kws={'shrink': 0.8, 'label': cbar_label}, ax=ax)
    ax.tick_params(length=0)                      # 热图靠格线定位，刻度线是噪声
    ax.set_title(title, fontsize=FS_TITLE, fontweight='bold', pad=10)
    save_fig(fig, path, dpi=300)                  # 小格数值标注需 300 DPI

def pareto_front(obj_all, obj_pareto, path, xlabel='目标 f1', ylabel='目标 f2',
                 title='Pareto 前沿与折中解'):
    """双目标 Pareto：候选解背景点云 + 非支配前沿白心标记 + L1 折中解橙色星标与灰虚线投影"""
    fig, ax = plt.subplots(figsize=FIG_SQUARE)
    ax.scatter(*np.asarray(obj_all).T, s=15, c=NEUTRAL_LIGHT, alpha=0.6,
               edgecolors='none', label='候选解', zorder=2)
    front = sorted(map(tuple, obj_pareto))
    ax.plot([p[0] for p in front], [p[1] for p in front], color=COLOR_MAIN,
            linewidth=2, marker='o', markersize=6, markerfacecolor='white',
            markeredgewidth=1.5, label='Pareto 前沿', zorder=4)
    lo = np.min(front, axis=0)                    # 理想点 = 两目标各自最小值
    knee = min(front, key=lambda p: abs(p[0] - lo[0]) + abs(p[1] - lo[1]))
    ax.scatter(*knee, marker='*', s=220, c=ACCENT_ORANGE, edgecolors='white',
               linewidths=0.8, zorder=6, label='折中解')
    ax.axvline(knee[0], color=COLOR_BASELINE, linewidth=0.8, linestyle='--', zorder=1)
    ax.axhline(knee[1], color=COLOR_BASELINE, linewidth=0.8, linestyle='--', zorder=1)
    ax.annotate(f'折中解 ({knee[0]:.2f}, {knee[1]:.2f})', xy=knee, xytext=(10, -16),
                textcoords='offset points', fontsize=FS_ANNOT, color=ACCENT_ORANGE)
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)  # 纯文本，禁 mathtext 混排中文
    ax.set_title(title, fontsize=FS_TITLE)
    style_axes(ax, grid='both')
    ax.legend(frameon=False, loc='upper right')
    save_fig(fig, path, vector=True)

def tornado(labels, low, high, path, base=0.0, xlabel='指标值',
            title='参数敏感性分析（龙卷风图）'):
    """单因素扰动：每参数低/高两情形横条、按影响跨度降序；零基准灰虚线，条端标带符号数值"""
    low, high = np.asarray(low, float), np.asarray(high, float)
    order = np.argsort(np.abs(high - low))[::-1]
    y = np.arange(len(order))
    fig, ax = plt.subplots(figsize=FIG_FULL)
    for vals, off, name, c in ((low[order], -0.2, '低值情形', identity_color(1)),
                               (high[order], 0.2, '高值情形', identity_color(0))):
        bars = ax.barh(y + off, vals - base, height=0.36, left=base, color=c,
                       edgecolor='white', linewidth=0.8, label=name)
        annotate_bars(ax, bars, fmt='{:+.2f}', orient='h')
    ax.axvline(base, color=COLOR_BASELINE, linewidth=1.0, linestyle='--')
    ax.set_yticks(y)
    ax.set_yticklabels(np.asarray(labels)[order])
    ax.invert_yaxis()                             # 影响跨度最大者置顶（龙卷风惯例）
    ax.set_xlabel(xlabel)
    ax.set_title(title, fontsize=FS_TITLE)
    style_axes(ax, grid='x')
    ax.legend(frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.14), ncols=2)
    save_fig(fig, path, vector=True)

def radar(labels, series, path, title='多指标综合评价', ylim=(0, 1)):
    """雷达图：series={名称: 分值列表}；首系列主角蓝实线，其余身份色虚线；网格浅灰"""
    names = list(series)
    ang = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
    ang += ang[:1]                                # 闭合
    fig, ax = plt.subplots(figsize=FIG_SQUARE, subplot_kw={'polar': True})
    for i, name in enumerate(names):
        v = list(series[name]) + [series[name][0]]
        c = identity_color(i)
        ax.plot(ang, v, color=c, linewidth=2 if i == 0 else 1.5,
                linestyle='-' if i == 0 else '--', label=name)
        ax.fill(ang, v, color=c, alpha=0.2 if i == 0 else 0.1)
    ax.set_xticks(ang[:-1])
    ax.set_xticklabels(labels, fontsize=FS_TICK)
    ax.set_ylim(*ylim)
    ax.tick_params(axis='y', labelsize=FS_TICK, colors=COLOR_INK)
    ax.grid(color=NEUTRAL_LIGHT, linewidth=0.6)
    ax.spines['polar'].set_color(NEUTRAL_LIGHT)
    ax.set_title(title, fontsize=FS_TITLE, pad=18)
    ax.legend(frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.08),
              ncols=len(names))
    save_fig(fig, path, vector=True)

def gantt(tasks, path, critical=(), xlabel='时间', title='任务排程甘特图'):
    """tasks=[(名称, 开始, 工期)]，按开始排序；关键路径任务（critical 集合）橙色，其余主角蓝"""
    tasks = sorted(tasks, key=lambda t: t[1])
    fig, ax = plt.subplots(figsize=FIG_FULL)
    for i, (name, s, d) in enumerate(tasks):
        c = ACCENT_ORANGE if name in critical else COLOR_MAIN
        ax.broken_barh([(s, d)], (i - 0.3, 0.6), facecolors=c,
                       edgecolors='white', linewidth=0.8)
        ax.text(s + d, i, f' {d}', va='center', fontsize=FS_ANNOT, color=NEUTRAL_DARK)
    ax.set_yticks(range(len(tasks)))
    ax.set_yticklabels([t[0] for t in tasks], fontsize=FS_TICK)
    ax.invert_yaxis()
    ax.set_xlabel(xlabel)
    ax.set_title(title, fontsize=FS_TITLE)
    style_axes(ax, grid='x')
    save_fig(fig, path, vector=True)

# ===== 以下四模板继承自 academic-figure-skill（Apache-2.0）生产脚本的视觉参数，
#       配色/字号已换算到本模块契约；新增 import 见文件头部说明 =====
from scipy import stats
from plot_style import (COLOR_MAIN_LIGHT, COLOR_NEGATIVE, COLOR_POSITIVE,
                        FILL_ALPHA, FIG_TALL, FS_LEGEND, NEUTRAL_MID, SEED,
                        TONE_RAMP, tint)

def roc(curves, path, xlabel='假正率（FPR）', ylabel='真正率（TPR）',
        title='分类模型 ROC 对比'):
    """多模型 ROC：curves={名称: (fpr, tpr)} 或 {名称: [(fpr,tpr), ...折]}。
    传多折时画均值曲线 + 折间 ±1σ 置信带（同色 FILL_ALPHA 填充），图例 AUC 为均值；
    首条目为本文模型（主角蓝加粗）；曲线自动补 (0,0)/(1,1) 端点；
    对角参考线恒灰虚线；无网格正方形画布。
    门禁：任一曲线 max(tpr-fpr) < 0.15 时告警（贴对角线无区分度）。"""
    grid = np.linspace(0, 1, 200)
    fig, ax = plt.subplots(figsize=FIG_SQUARE)
    for i, (name, val) in enumerate(curves.items()):
        folds = val if isinstance(val, list) else [val]
        interp = []
        for fpr, tpr in folds:
            fpr, tpr = np.asarray(fpr, float), np.asarray(tpr, float)
            m = np.isfinite(fpr) & np.isfinite(tpr)      # 先滤非有限值再排序补端点
            order = np.argsort(fpr[m])
            f, t = fpr[m][order], tpr[m][order]
            f = np.r_[0, f, 1]; t = np.r_[0, t, 1]       # 补端点，AUC 口径完整
            interp.append(np.interp(grid, f, t))
        interp = np.asarray(interp)
        t_mean = interp.mean(axis=0)
        auc = np.trapezoid(t_mean, grid) if hasattr(np, 'trapezoid') else np.trapz(t_mean, grid)
        if np.max(t_mean - grid) < 0.15:
            print(f'[数据门禁·警告] {name} 曲线分离度 {np.max(t_mean - grid):.3f} < 0.15，区分度不足')
        c = identity_color(i)
        if len(interp) > 1:                             # CV 折间 ±1σ 带（上游三版均无此能力）
            sd = interp.std(axis=0)
            ax.fill_between(grid, np.clip(t_mean - sd, 0, 1),
                            np.clip(t_mean + sd, 0, 1), color=c, alpha=FILL_ALPHA,
                            zorder=2)
        ax.plot(grid, t_mean, color=c, linewidth=2.2 if i == 0 else 1.6,
                label=f'{name}（AUC={auc:.3f}）', zorder=4 - i * 0.1)
    ax.plot([0, 1], [0, 1], color=COLOR_BASELINE, linestyle='--', linewidth=1.0,
            zorder=1)                                   # 随机猜测参考线：恒灰
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=FS_TITLE)
    style_axes(ax, grid=None)                           # ROC 无网格
    ax.legend(frameon=False, loc='lower right', fontsize=FS_LEGEND)
    save_fig(fig, path, vector=True)

def ridge(groups, path, xlabel='数值', title='多组分布脊线图',
          scale=0.82, bw_adjust=1.0, rug=True):
    """山脊图：groups={组名: 观测数组}，按传入顺序自上而下层叠，首组为主组（主角蓝）。
    层叠比例 0.82、基线灰虚线、个体地毯线全量呈现、组旁 n 标注；
    填充身份色 α0.92、描边深墨细线；bw_adjust 调核密度带宽（1=Scott 规则）。"""
    names = list(groups)
    k = len(names)
    fig, ax = plt.subplots(figsize=(FIG_FULL[0], max(FIG_FULL[1], 0.62 * k + 1.2)))
    allv = np.concatenate([np.asarray(v, float) for v in groups.values()])
    xlo, xhi = allv.min(), allv.max()
    pad = (xhi - xlo) * 0.12
    xs = np.linspace(xlo - pad, xhi + pad, 400)
    for i, name in enumerate(names):
        v = np.asarray(groups[name], float)
        v = v[np.isfinite(v)]
        y0 = k - 1 - i                                  # 首组置顶
        bw = None if bw_adjust == 1.0 else bw_adjust * stats.gaussian_kde(v).factor
        dens = stats.gaussian_kde(v, bw_method=bw)(xs)
        dens = dens / dens.max() * scale                # 峰高归一到层叠比例
        c = identity_color(i)
        ax.axhline(y0, color=NEUTRAL_LIGHT, linewidth=0.65, linestyle='--', zorder=1)
        ax.fill_between(xs, y0, y0 + dens, color=c, alpha=0.92, zorder=2 + i * 0.01)
        ax.plot(xs, y0 + dens, color=COLOR_INK, linewidth=0.9, zorder=3 + i * 0.01)
        if rug:                                         # 个体观测地毯线（全量，不降采样）
            ax.vlines(v, y0 - 0.10, y0 + 0.10, color=COLOR_INK,
                      linewidth=0.22, alpha=0.85, zorder=4 + i * 0.01)
        ax.text(xlo - pad * 0.9, y0 + scale * 0.55, f'n = {len(v)}',
                fontsize=FS_ANNOT, color=NEUTRAL_DARK, ha='left', va='center')
    ax.set_yticks(range(k))
    ax.set_yticklabels(names[::-1], fontsize=FS_TICK)
    ax.set_ylim(-0.45, k - 1 + scale + 0.25)
    ax.set_xlim(xlo - pad, xhi + pad)
    ax.set_xlabel(xlabel)
    ax.set_title(title, fontsize=FS_TITLE)
    style_axes(ax, grid=None)
    ax.spines['left'].set_visible(False)                # 组名即定位，左轴是噪声
    ax.tick_params(axis='y', length=0)
    save_fig(fig, path, vector=True)

def paired_box(before, after, path, labels=('前', '后'), ylabel='指标值',
               title='配对前后对比', test='auto'):
    """配对箱线散点：同对象两条件，个体灰连线 + 浅同族填充箱体 + 全量抖动点 +
    顶部显著性括号与精确 p 值（检验名自含）。before/after 等长按对象对齐。
    test='auto'：差值近正态（n≥8 且 Shapiro p>0.05）用配对 t 检验，否则 Wilcoxon。
    返回统计摘要 dict（检验名/p/n/两组均值），供正文与统计报告引用。"""
    before, after = np.asarray(before, float), np.asarray(after, float)
    assert before.shape == after.shape and before.ndim == 1, '配对数据须等长一维'
    d = after - before
    if test == 'auto':
        normal = stats.shapiro(d).pvalue > 0.05 if len(d) >= 8 else False
        test = 't' if normal else 'wilcoxon'
    if test == 't':
        p = stats.ttest_rel(before, after).pvalue
        test_name = '配对 t 检验'
    else:
        p = stats.wilcoxon(before, after).pvalue
        test_name = 'Wilcoxon 符号秩检验'
    p_txt = 'p < 0.001' if p < 0.001 else f'p = {p:.3f}'
    rng = np.random.default_rng(SEED)
    jit = rng.uniform(-0.055, 0.055, len(before))       # 抖动幅度 ≤ 组距 12%
    fig, ax = plt.subplots(figsize=(FIG_TALL[0] * 0.62, FIG_TALL[1]))
    colors = (identity_color(0), identity_color(1))
    bp = ax.boxplot((before, after), positions=(1, 2), widths=0.48, patch_artist=True,
                    showfliers=False,                   # 离群点由全量散点承担
                    medianprops=dict(color=COLOR_INK, linewidth=2.2),
                    boxprops=dict(linewidth=0.8), whiskerprops=dict(linewidth=0.8),
                    capprops=dict(linewidth=0.8))
    for patch, c in zip(bp['boxes'], colors):
        patch.set_facecolor(tint(c, 0.82))              # 浅同族填充，白底感
        patch.set_edgecolor(COLOR_INK)
    x_pair = np.column_stack([1 + jit, 2 + jit])        # 配对连线一次性画（禁重复叠线）
    ax.plot(x_pair.T, np.column_stack([before, after]).T,
            color=NEUTRAL_MID, linewidth=0.45, alpha=0.75, zorder=2)
    for j, (v, c) in enumerate(zip((before, after), colors)):
        ax.scatter(j + 1 + jit, v, s=22, color=c, alpha=0.95, edgecolors='white',
                   linewidths=0.4, zorder=4)
    lo = min(before.min(), after.min()); hi = max(before.max(), after.max())
    span = hi - lo
    bar_y = hi + span * 0.18
    ax.plot([1, 1, 2, 2], [bar_y - span * 0.03, bar_y, bar_y, bar_y - span * 0.03],
            color=COLOR_INK, linewidth=0.65)
    ax.text(1.5, bar_y + span * 0.02, f'{test_name}，{p_txt}', ha='center',
            va='bottom', fontsize=FS_ANNOT, color=COLOR_INK)
    ax.set_xticks((1, 2)); ax.set_xticklabels(labels)
    ax.set_xlim(0.5, 2.5)
    ax.set_ylim(lo - span * 0.12, bar_y + span * 0.22)
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=FS_TITLE)
    style_axes(ax, grid='y')
    save_fig(fig, path, vector=True)
    return {'test': test_name, 'p': float(p), 'n': len(before),
            'mean_before': float(before.mean()), 'mean_after': float(after.mean())}

def scatter_marginal(x, y, path, groups=None, xlabel='变量 X', ylabel='变量 Y',
                     title='两变量关系与边际分布', fit=True):
    """散点+两侧边际密度（回归诊断/相关性论证）：主图散点 α0.5、可选线性拟合
    （主角蓝虚线 + r/p 标注），上/右边缘按组核密度填充；groups 为分组标签数组或列表，
    随缺失观测同步剔除。
    门禁：|Pearson r| < 0.15 时告警建议改画分布图；组内 n<5 不画 KDE（防假分布）。
    返回 {'r','p','n'} 供正文引用。"""
    x, y = np.asarray(x, float), np.asarray(y, float)
    m = np.isfinite(x) & np.isfinite(y)
    x, y = x[m], y[m]
    r, p_r = stats.pearsonr(x, y)
    if abs(r) < 0.15:
        print(f'[数据门禁·警告] |r|={abs(r):.3f} < 0.15，线性关系弱，建议改画分布图')
    fig = plt.figure(figsize=FIG_SQUARE)
    gs = fig.add_gridspec(2, 2, width_ratios=(4, 1), height_ratios=(1, 4),
                          wspace=0.06, hspace=0.06)
    ax = fig.add_subplot(gs[1, 0])
    axx = fig.add_subplot(gs[0, 0], sharex=ax)
    axy = fig.add_subplot(gs[1, 1], sharey=ax)
    if groups is None:
        groups = np.full(len(x), '全部样本')
    else:
        groups = np.asarray(groups)[m]      # 标签与观测用同一掩码剔除，保持等长
    names = list(dict.fromkeys(groups))
    xs = np.linspace(x.min(), x.max(), 300)
    ys = np.linspace(y.min(), y.max(), 300)
    for i, name in enumerate(names):
        sel = groups == name
        c = identity_color(i)
        n_i = int(sel.sum())
        ax.scatter(x[sel], y[sel], s=20, color=c, alpha=0.5, edgecolors='none',
                   label=f'{name}（n={n_i}）', zorder=3)
        if n_i >= 5:                                    # 样本过少不画 KDE
            dx = stats.gaussian_kde(x[sel])(xs)
            dy = stats.gaussian_kde(y[sel])(ys)
            axx.fill_between(xs, dx, color=c, alpha=FILL_ALPHA * 2, zorder=2)
            axx.plot(xs, dx, color=c, linewidth=1.0, zorder=3)
            axy.fill_betweenx(ys, dy, color=c, alpha=FILL_ALPHA * 2, zorder=2)
            axy.plot(dy, ys, color=c, linewidth=1.0, zorder=3)
    if fit:
        k, b = np.polyfit(x, y, 1)
        ax.plot(xs, k * xs + b, color=COLOR_MAIN, linestyle='--', linewidth=1.4,
                zorder=5)
        ax.text(0.03, 0.97, f'r = {r:.3f}，p = {p_r:.3g}', transform=ax.transAxes,
                fontsize=FS_ANNOT, color=NEUTRAL_DARK, va='top')
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)
    style_axes(ax, grid='both')
    for a in (axx, axy):
        a.set_xticks([]); a.set_yticks([])
        for s in a.spines.values():
            s.set_visible(False)
    axx.set_title(title, fontsize=FS_TITLE)
    if len(names) > 1:
        ax.legend(frameon=False, loc='best', fontsize=FS_LEGEND)
    save_fig(fig, path, vector=True)
    return {'r': float(r), 'p': float(p_r), 'n': len(x)}

def waterfall(labels, deltas, path, start=0.0, start_label='期初', end_label='合计',
              ylabel='数值', title='累计增减分解（瀑布图）'):
    """瀑布图：labels/deltas 为各环节名称与增减量，start 为期初值。
    增绿降红只表方向（方向色职责，带 +/− 号冗余编码）；期初/合计走 TONE_RAMP 深浅；
    环节间灰虚线连接累计位；柱端标注带符号数值。返回 {'start','end','total_delta'}。"""
    labels, deltas = list(labels), np.asarray(deltas, float)
    assert len(labels) == len(deltas), '名称与增减量须等长'
    cum = np.r_[start, start + np.cumsum(deltas)]       # 各环节起止累计位
    fig, ax = plt.subplots(figsize=FIG_FULL)
    xs = np.arange(len(deltas) + 2)
    ax.bar(0, start, width=0.6, color=TONE_RAMP[0], edgecolor='white', linewidth=0.8)
    ax.text(0, start, f'{start:g}', ha='center', va='bottom',
            fontsize=FS_ANNOT, color=NEUTRAL_DARK)
    for i, d in enumerate(deltas):
        c = COLOR_POSITIVE if d >= 0 else COLOR_NEGATIVE
        bottom = min(cum[i], cum[i + 1])
        ax.bar(i + 1, abs(d), bottom=bottom, width=0.6, color=c,
               edgecolor='white', linewidth=0.8)
        top = max(cum[i], cum[i + 1])
        ax.text(i + 1, top, f'{d:+g}', ha='center', va='bottom',
                fontsize=FS_ANNOT, color=NEUTRAL_DARK)
        ax.plot([i + 0.3, i + 1.7], [cum[i + 1], cum[i + 1]],
                color=COLOR_BASELINE, linewidth=0.6, linestyle='--', zorder=1)
    ax.bar(len(deltas) + 1, cum[-1], width=0.6, color=TONE_RAMP[2],
           edgecolor='white', linewidth=0.8)
    ax.text(len(deltas) + 1, cum[-1], f'{cum[-1]:g}', ha='center', va='bottom',
            fontsize=FS_ANNOT, color=NEUTRAL_DARK)
    ax.set_xticks(xs)
    ax.set_xticklabels([start_label] + labels + [end_label], fontsize=FS_TICK)
    lo = min(0, cum.min()); hi = cum.max()
    ax.set_ylim(lo - (hi - lo) * 0.05, hi + (hi - lo) * 0.12)
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=FS_TITLE)
    style_axes(ax, grid='y')
    save_fig(fig, path, vector=True)
    return {'start': float(start), 'end': float(cum[-1]),
            'total_delta': float(deltas.sum())}

def violin_groups(groups, path, ylabel='数值', title='多组分布对比（小提琴+散点）',
                  pairs='auto', alpha=0.05):
    """分组小提琴：groups={组名: 观测数组}，首组主角蓝。白底浅填箱体口径的小提琴版：
    身份色浅填 α0.5 + 深墨描边 + 全量抖动散点（seed 统一、jitter_sd=0.06）；
    组间 Mann-Whitney U 双侧检验 + Bonferroni 校正，仅显著对画括号（精确 p 值，
    括号自动抬升防重叠——吸收自上游 GroupedViolin）。pairs='auto' 为全部两两组合，
    或传 [(组名1, 组名2), ...]。返回检验摘要列表供正文引用。"""
    names = list(groups)
    data = [np.asarray(groups[k], float)[np.isfinite(groups[k])] for k in names]
    if pairs == 'auto':
        from itertools import combinations
        pairs = list(combinations(range(len(names)), 2))
    else:
        pairs = [(names.index(a), names.index(b)) for a, b in pairs]
    results = []
    for i, j in pairs:
        p_raw = stats.mannwhitneyu(data[i], data[j], alternative='two-sided').pvalue
        p_adj = min(p_raw * len(pairs), 1.0)            # Bonferroni
        results.append({'pair': (names[i], names[j]), 'p_raw': float(p_raw),
                        'p_adj': float(p_adj)})
    sig = [r for r in results if r['p_adj'] < alpha]
    rng = np.random.default_rng(SEED)
    fig, ax = plt.subplots(figsize=FIG_FULL)
    vp = ax.violinplot(data, positions=np.arange(len(names)), widths=0.85,
                       showmedians=True, showextrema=False)
    for k, body in enumerate(vp['bodies']):
        body.set_facecolor(tint(identity_color(k), 0.55))
        body.set_edgecolor(COLOR_INK); body.set_linewidth(0.8); body.set_alpha(0.9)
    vp['cmedians'].set_color(COLOR_INK); vp['cmedians'].set_linewidth(2.2)
    for k, v in enumerate(data):
        ax.scatter(k + rng.normal(0, 0.06, len(v)), v, s=10, alpha=0.6,
                   color=identity_color(k), edgecolors='white', linewidths=0.3,
                   zorder=4)
    allv = np.concatenate(data)
    lo, hi = allv.min(), allv.max()
    span = hi - lo
    step = span * 0.09
    level = hi + span * 0.10
    for r in sig:                                       # 显著对括号：跨度小者先画，防重叠抬升
        i, j = names.index(r['pair'][0]), names.index(r['pair'][1])
        ax.plot([i, i, j, j], [level - step * 0.3, level, level, level - step * 0.3],
                color=COLOR_INK, linewidth=0.65)
        p = r['p_adj']
        p_txt = 'p < 0.001' if p < 0.001 else f'p = {p:.3f}'
        ax.text((i + j) / 2, level + step * 0.1, p_txt, ha='center', va='bottom',
                fontsize=FS_ANNOT, color=COLOR_INK)
        level += step * 1.6
    ax.set_xticks(np.arange(len(names)))
    ax.set_xticklabels(names, fontsize=FS_TICK)
    ax.set_ylim(lo - span * 0.08, level + step * 0.5)
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=FS_TITLE)
    style_axes(ax, grid='y')
    save_fig(fig, path, vector=True)
    return results

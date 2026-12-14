# code/plot_style.py —— 统一样式模块（保存至 code/，绘图脚本 from plot_style import ... 复用）
# Nature 版式：颜色只承担三种职责——身份（哪个方法/系列）、方向（升还是降）、层级（主证据还是陪衬）；
# 字号、轴线、网格、面板标号、数值标注一律取自本模块常量并调用 style_axes / add_panel_label /
# annotate_bars 等助手，禁止在脚本里另行定义色值或裸字号。
import os
import warnings
import matplotlib
matplotlib.use('Agg')   # 非交互后端：无 GUI 开销，批量出图稳定（交互调试时删除本行）
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, to_hex, to_rgb

# ===== 身份色（identity）：只回答"这是哪个方法/哪条系列"，跨图含义不变 =====
COLOR_MAIN         = '#1A6FC4'   # 主角蓝：本文方法/主系列，每张图同一含义固定不变
COLOR_MAIN_LIGHT   = '#5B9BD5'   # 同族中调：主系列变体
COLOR_MAIN_PALE    = '#B4D4F0'   # 同族浅调：支持信息
ACCENT_ORANGE      = '#E28E2C'   # 次系列 1（橙）
ACCENT_PURPLE      = '#7B5FD6'   # 次系列 2（紫）
ACCENT_TEAL        = '#33B5A5'   # 次系列 3（青）
ACCENT_CORAL       = '#D9544D'   # 次系列 4（珊红）
ACCENT_LAVENDER    = '#B89BD9'   # 次系列 5（淡紫）
IDENTITY_PALETTE = (COLOR_MAIN, ACCENT_ORANGE, ACCENT_PURPLE,
                    ACCENT_TEAL, ACCENT_CORAL, ACCENT_LAVENDER)

# ===== 基准色（baseline）：对照/参考/均值一律中灰，不与主角抢身份 =====
COLOR_BASELINE      = '#767676'
COLOR_BASELINE_DARK = '#4D4D4D'

# ===== 方向色（signal）：只用于有正负之分的变化量（差值、增益、损失） =====
COLOR_POSITIVE = '#2E9E44'   # ↑ 提升
COLOR_NEGATIVE = '#E53935'   # ↓ 下降

# ===== 中性色（底色/网格/次要文字/轴线/正文）；禁纯黑 #000000，一律 COLOR_INK =====
NEUTRAL_BG    = '#F5F5F5'
NEUTRAL_LIGHT = '#D8D8D8'
NEUTRAL_MID   = '#A8A8A8'
NEUTRAL_DARK  = '#606060'
COLOR_INK     = '#333333'

TONE_RAMP = (COLOR_MAIN, COLOR_MAIN_LIGHT, COLOR_MAIN_PALE, NEUTRAL_MID)  # 深=主证据，浅=陪衬
LINE_PALETTE = [COLOR_MAIN, ACCENT_ORANGE, ACCENT_PURPLE, COLOR_BASELINE]
FILL_ALPHA = 0.15          # 置信带/填充一律淡，不遮数据
HATCH_SEQUENCE = ('', '---', '|||')   # 可选纹理：无/横线/竖线（基础图表不默认斜线圆点）
SEED = 42                  # 全局随机种子（唯一出处，见阶段四「可复现性」；一切含随机性的脚本引用它）

# ===== 色卡精修（借鉴 CNS 蓝白红发散系，职责不变）：发散中点近白，零点更干净、黑白打印明度对称 =====
DIVERGENT_CMAP = LinearSegmentedColormap.from_list(
    'academic_div', [(0.0, COLOR_MAIN), (0.5, '#F7F7F7'), (1.0, ACCENT_CORAL)])  # 负蓝→近白→珊红
SURFACE_CMAP = DIVERGENT_CMAP                        # 发散型曲面/矩阵沿用同一色图
SEQUENTIAL_CMAP = LinearSegmentedColormap.from_list(  # 单极数据与黑白打印变体（三段蓝，低值段层次更清）
    'academic_seq', [(0.0, '#F7FBFF'), (0.55, COLOR_MAIN_LIGHT), (1.0, COLOR_MAIN)])

# ===== 字号与线宽（Nature 版式：小字、细线、多留白） =====
FS_TITLE, FS_LABEL, FS_TICK, FS_LEGEND, FS_ANNOT, FS_PANEL = 10.5, 9.5, 8.5, 8.5, 8.0, 12.0
AX_LINEW, TICK_LEN, TICK_PAD = 0.7, 3.2, 3.0
GRID_LINESTYLE = (0, (4, 3))   # 浅灰细虚线，只保留数值轴方向

# ===== 标准尺寸（A4 版心 16cm ≈ 6.3in；Nature 单栏 89mm ≈ 3.5in） =====
FIG_FULL = (6.3, 4.0)     # 整版宽图（折线、柱状、条形）
FIG_TALL = (6.3, 5.5)     # 双子图竖版（拟合+残差等）
FIG_SQUARE = (5.6, 4.6)   # 近方形（热图、环图、散点方阵、等高线）
FIG_HALF = (3.1, 2.6)     # 半栏紧凑图（美赛英文赛并排双图/小证据图；字号仍取 FS_*，禁再缩）

# ===== 字体检测回退（按安装情况过滤字体栈，缺字体环境避免静默方框与 findfont 刷屏） =====
_INSTALLED_FONTS = {f.name for f in font_manager.fontManager.ttflist}

def pick_cjk_font(candidates=('Microsoft YaHei', 'SimHei', 'Noto Sans CJK SC', 'WenQuanYi Micro Hei')):
    for name in candidates:
        if name in _INSTALLED_FONTS:
            return name
    warnings.warn('未找到任何中文字体，图中中文将显示为方框！请安装 Microsoft YaHei 或 Noto Sans CJK。')
    return 'sans-serif'

def pick_font_stack(latin=('Arial', 'Helvetica', 'Liberation Sans')):
    """西文候选只保留已安装的，再补 DejaVu Sans 兜底符号与中文字体。"""
    stack = [name for name in latin if name in _INSTALLED_FONTS]
    stack += ['DejaVu Sans', pick_cjk_font()]
    return stack

# ===== 语义取色与标注助手（脚本内不写 hex、不写裸字号，一律调这些） =====
def identity_color(i):
    """按序取身份色：第 0 个恒为主角蓝，其后橙/紫/青/珊红/淡紫，超出循环。"""
    return IDENTITY_PALETTE[i % len(IDENTITY_PALETTE)]

def tint(color, amount=0.35):
    """向白混合以降饱和/体现层级（0 原色，1 纯白）；同族明度阶梯用它，不要另立色板。"""
    r, g, b = to_rgb(color)
    return to_hex((r + (1 - r) * amount, g + (1 - g) * amount, b + (1 - b) * amount))

def delta_annotation(base, value, digits=0):
    """相对基准的有向变化 → (文本, 颜色)：↑绿 ↓红；只用于真正表达增降的场合。"""
    if base == 0:
        return '—', COLOR_BASELINE
    pct = (value - base) / abs(base) * 100
    arrow, color = (('↑', COLOR_POSITIVE) if pct > 0
                    else ('↓', COLOR_NEGATIVE) if pct < 0
                    else ('=', COLOR_BASELINE))
    return f'{arrow}{abs(pct):.{digits}f}%', color

def style_axes(ax, grid='y'):
    """Nature 式坐标框架：去上/右 spine、细轴线外伸刻度、只留单向浅灰细虚线网格（热图例外勿调）。"""
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    for side in ('left', 'bottom'):
        ax.spines[side].set_visible(True)
        ax.spines[side].set_linewidth(AX_LINEW)
        ax.spines[side].set_color(NEUTRAL_DARK)
    ax.tick_params(axis='both', which='both', direction='out', length=TICK_LEN,
                   width=AX_LINEW, color=NEUTRAL_DARK, colors=COLOR_INK,
                   labelsize=FS_TICK, pad=TICK_PAD)
    for axis in (ax.xaxis, ax.yaxis):
        axis.label.set_fontsize(FS_LABEL)
        axis.label.set_color(COLOR_INK)
    if grid in ('x', 'y', 'both'):
        ax.grid(axis=grid, color=NEUTRAL_LIGHT, linewidth=0.6, linestyle=GRID_LINESTYLE)
        ax.set_axisbelow(True)
    return ax

def add_panel_label(ax, label, x=-0.11, y=1.02, fontsize=FS_PANEL):
    """多子图面板标号（粗体小写字母，压在轴框外左上）。"""
    ax.text(x, y, label, transform=ax.transAxes, fontsize=fontsize,
            fontweight='bold', color=COLOR_INK, va='bottom', ha='left')
    return ax

def annotate_bars(ax, bars, fmt='{:.2f}', orient='v', fontsize=FS_ANNOT, color=NEUTRAL_DARK):
    """柱/条端数值标注：偏移按轴范围自适应，负值自动移到反侧，小字深灰不抢数据；
    端点坐标 = 起点 + 宽/高，兼容非零基线（left/bottom，如龙卷风的 base 基准线）。"""
    lo, hi = (ax.get_ylim() if orient == 'v' else ax.get_xlim())
    step = (hi - lo) * 0.015
    for bar in bars:
        if orient == 'v':
            value = bar.get_height()
            x = bar.get_x() + bar.get_width() / 2
            y = bar.get_y() + value + (step if value >= 0 else -step)
            ax.text(x, y, fmt.format(value), ha='center',
                    va='bottom' if value >= 0 else 'top', fontsize=fontsize, color=color)
        else:
            value = bar.get_width()
            x = bar.get_x() + value + (step if value >= 0 else -step)
            y = bar.get_y() + bar.get_height() / 2
            ax.text(x, y, fmt.format(value), va='center',
                    ha='left' if value >= 0 else 'right', fontsize=fontsize, color=color)
    return ax

def apply_style():
    # font.family 必须给"列表"：matplotlib 3.6+ 的字形回退只在 family 为多字体列表时逐字体查找，
    # 中文走 CJK 字体、缺的字形（−、₁、² 等）自动落到 DejaVu Sans；写成别名 'sans-serif' 只取
    # 列表第一个可用字体，中文缺字形直接方框。未安装候选由 pick_font_stack 先过滤，免得刷屏警告。
    sns.set_theme(style='ticks', palette=LINE_PALETTE, font_scale=1.0,
                  rc={'axes.axisbelow': True, 'axes.edgecolor': NEUTRAL_DARK,
                      'axes.labelcolor': COLOR_INK, 'axes.spines.top': False,
                      'axes.spines.right': False, 'xtick.color': COLOR_INK,
                      'ytick.color': COLOR_INK, 'figure.frameon': False})
    plt.rcParams.update({          # 覆盖顺序：set_theme 在前，微调在后
        'font.family': pick_font_stack(),
        'axes.unicode_minus': False,
        'svg.fonttype': 'none',    # SVG 里的中文保持可编辑文本
        'pdf.fonttype': 42,        # PDF 嵌 TrueType，便于排版软件编辑
        'figure.dpi': 100,         # 仅影响屏幕交互渲染速度；存图一律 savefig.dpi，与正式版同品质
        'savefig.dpi': 300,        # 输出出版级分辨率（预览与正式同品质）
        'savefig.facecolor': 'white',
        'font.size': FS_LABEL,
        'axes.titlesize': FS_TITLE,
        'axes.titleweight': 'bold',
        'axes.titlecolor': COLOR_INK,
        'axes.titlepad': 10,
        'axes.labelsize': FS_LABEL,
        'axes.linewidth': AX_LINEW,
        'xtick.labelsize': FS_TICK,
        'ytick.labelsize': FS_TICK,
        'xtick.direction': 'out',
        'ytick.direction': 'out',
        'xtick.major.size': TICK_LEN,
        'ytick.major.size': TICK_LEN,
        'legend.fontsize': FS_LEGEND,
        'legend.frameon': False,   # 图例无框；系列 ≤5 时优先直接标注取代图例
        'legend.handlelength': 1.8,
        'legend.borderaxespad': 0.4,
        'lines.markersize': 4.5,
        'patch.linewidth': 0.8,
    })

def save_fig(fig, path, vector=False, close=True, dpi=300, tight=True):
    """统一保存入口：默认位图 300DPI + 防裁切（PNG 无损压缩，体积约降 10–30%）；
    可选同步导出 PDF 矢量版；默认保存后关闭释放内存（close 后 figure 不可再编辑）。
    tight=False 用于 tight 边框算不全的对象——3D 图的 z 轴标签会被 matplotlib 排除在
    tight bbox 之外、保存时整行裁掉，此时改由 add_axes 的左侧留白保证不裁切"""
    # 目录自愈：figures/final 等输出目录不存在时自动创建，避免 FileNotFoundError
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    bbox = 'tight' if tight else None
    fig.savefig(path, dpi=dpi, bbox_inches=bbox, pad_inches=0.1,
                pil_kwargs={'optimize': True} if path.rsplit('.', 1)[-1].lower()
                in ('png', 'jpg', 'jpeg', 'gif', 'webp', 'tif', 'tiff') else None)
    if vector:
        fig.savefig(path.rsplit('.', 1)[0] + '.pdf', bbox_inches=bbox)
    if close:
        plt.close(fig)
# 分级 DPI 说明：线条/柱状类优先 vector=True（PDF 矢量，体积小）；位图密度类
# （hexbin/大规模散点/3D曲面）可传 dpi=200；仅精细细节图（热力图小格标注）保持 300

apply_style()   # import 即完成一次性初始化

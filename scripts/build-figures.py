#!/usr/bin/env python3
"""
Generate all 29 dark-terminal green-up / red-down SVG teaching figures for Market Learn.
"""
import os
import glob

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "public", "figures")

BG = "#0B111E"
CARD = "#0F172A"
GRID = "#1E293B"
BORDER = "#273449"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
UP = "#10B981"
UP_SOFT = "#34D399"
DOWN = "#F43F5E"
DOWN_SOFT = "#FB7185"
CYAN = "#22D3EE"
AMBER = "#F59E0B"
VIOLET = "#A78BFA"

FONT = "'Inter', 'PingFang SC', 'Hiragino Sans GB', 'Noto Sans CJK SC', sans-serif"


def svg_wrap(body: str, title: str, subtitle: str = "", w: int = 840, h: int = 400) -> str:
    grid_lines = []
    for y in range(76, h - 24, 48):
        grid_lines.append(f'<line x1="28" y1="{y}" x2="{w-28}" y2="{y}" stroke="{GRID}" stroke-width="1" stroke-dasharray="3 4"/>')
    header = f'''
  <rect x="0" y="0" width="{w}" height="{h}" rx="16" fill="{BG}"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="none" stroke="{BORDER}" stroke-width="1"/>
  {"".join(grid_lines)}
  <text x="28" y="34" fill="{TEXT}" font-size="16" font-weight="600" font-family="{FONT}">{title}</text>
  <text x="28" y="54" fill="{MUTED}" font-size="12" font-family="{FONT}">{subtitle}</text>
  <line x1="28" y1="64" x2="{w-28}" y2="64" stroke="{BORDER}" stroke-width="1"/>
'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">
{header}
{body}
</svg>
'''


def candle(x: float, o: float, c: float, h: float, l: float, width: float = 16) -> str:
    """Draw a candlestick where smaller y = higher price."""
    is_up = c <= o
    col = UP if is_up else DOWN
    top = min(o, c)
    bot = max(o, c)
    bh = max(bot - top, 2.5)
    return (
        f'<line x1="{x}" y1="{h}" x2="{x}" y2="{l}" stroke="{col}" stroke-width="2" stroke-linecap="round"/>'
        f'<rect x="{x - width/2}" y="{top}" width="{width}" height="{bh}" rx="2" fill="{col}"/>'
    )


def panel(x: float, y: float, w: float, h: float, title: str, accent: str = CYAN) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{CARD}" stroke="{BORDER}" stroke-width="1"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="3" rx="1.5" fill="{accent}" opacity="0.85"/>'
        f'<text x="{x+14}" y="{y+24}" fill="{TEXT}" font-size="13" font-weight="600" font-family="{FONT}">{title}</text>'
    )


def tag(x: float, y: float, text: str, color: str = CYAN, anchor: str = "middle") -> str:
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="11.5" font-weight="600" text-anchor="{anchor}" font-family="{FONT}">{text}</text>'


def note(x: float, y: float, text: str, color: str = MUTED, anchor: str = "middle") -> str:
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="11" text-anchor="{anchor}" font-family="{FONT}">{text}</text>'


def poly(pts, color=CYAN, width=2.4, dash=""):
    pstr = " ".join(f"{x},{y}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pstr}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"{d}/>'


def zone(x, y, w, h, color=CYAN, opacity=0.14):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{color}" opacity="{opacity}"/>'


def build_all():
    os.makedirs(OUT_DIR, exist_ok=True)
    for old in glob.glob(os.path.join(OUT_DIR, "*.svg")):
        os.remove(old)

    figs = {}

    # 1. s1-l1-chart-types.svg
    b = []
    b.append(panel(28, 78, 248, 294, "折线图（仅收盘价）", MUTED))
    pts = [(56, 290), (96, 250), (136, 268), (176, 210), (216, 172), (252, 195)]
    b.append(poly(pts, CYAN, 2.6))
    for px, py in pts:
        b.append(f'<circle cx="{px}" cy="{py}" r="3.5" fill="{CYAN}"/>')
    b.append(note(152, 345, "轮廓干净，但隐藏了盘中剧烈洗盘"))

    b.append(panel(296, 78, 248, 294, "柱状图（美国线 OHLC）", AMBER))
    bars = [(332, 300, 250, 236, 315), (374, 250, 272, 240, 286), (416, 270, 210, 195, 280),
            (458, 212, 170, 158, 224), (500, 174, 198, 160, 218)]
    for bx, o, c, hi, lo in bars:
        col = UP if c < o else DOWN
        b.append(f'<line x1="{bx}" y1="{hi}" x2="{bx}" y2="{lo}" stroke="{col}" stroke-width="2.2"/>')
        b.append(f'<line x1="{bx-7}" y1="{o}" x2="{bx}" y2="{o}" stroke="{col}" stroke-width="2.2"/>')
        b.append(f'<line x1="{bx}" y1="{c}" x2="{bx+7}" y2="{c}" stroke="{col}" stroke-width="2.2"/>')
    b.append(note(420, 345, "信息完整，但连续排布时辨识慢"))

    b.append(panel(564, 78, 248, 294, "蜡烛图（K 线 · 绿涨红跌）", UP))
    cs = [(600, 300, 250, 236, 315), (642, 250, 272, 240, 286), (684, 270, 210, 195, 280),
          (726, 212, 170, 158, 224), (768, 174, 198, 160, 218)]
    for cx, o, c, hi, lo in cs:
        b.append(candle(cx, o, c, hi, lo, 18))
    b.append(note(688, 345, "一眼看穿多空胜负与影线拒绝"))
    figs["s1-l1-chart-types.svg"] = svg_wrap("\n".join(b), "三种主流价格图表对比", "同样一段行情：蜡烛图在视觉效率与博弈信息密度上全面胜出")

    # 2. s1-l1-candle-anatomy.svg
    b = []
    b.append(panel(28, 78, 248, 294, "K 线 A · 光头光脚大阴线", DOWN))
    b.append(candle(152, 140, 300, 134, 306, 36))
    b.append(tag(152, 340, "卖方全程压制，空头绝对主导", DOWN_SOFT))

    b.append(panel(296, 78, 248, 294, "K 线 B · 长上影受阻线", AMBER))
    b.append(candle(420, 265, 295, 132, 305, 34))
    b.append(tag(420, 124, "上方遭遇强烈抛压拒绝", AMBER))
    b.append(tag(420, 340, "实体收低，高位出现须警惕", DOWN_SOFT))

    b.append(panel(564, 78, 248, 294, "K 线 C · 长下影承接线", UP))
    b.append(candle(688, 172, 142, 134, 306, 34))
    b.append(tag(688, 326, "下方买盘强力拉回", UP_SOFT))
    b.append(tag(688, 346, "实体收高，低位出现看承接", UP_SOFT))
    figs["s1-l1-candle-anatomy.svg"] = svg_wrap("\n".join(b), "单根 K 线解剖：实体代表共识，影线代表拒绝", "对比 A / B / C 三根 K 线，读懂盘中进攻与收盘归属")

    # 3. s1-l2-single-reversals.svg
    b = []
    b.append(panel(28, 78, 382, 294, "下跌末端 · 看涨预警（锤头 & 倒锤头）", UP))
    # downtrend + hammer
    b.append(candle(72, 130, 175, 122, 182, 14))
    b.append(candle(100, 176, 224, 170, 232, 14))
    b.append(candle(128, 250, 232, 228, 315, 16))  # hammer
    b.append(candle(158, 230, 185, 178, 238, 14))  # confirm
    b.append(tag(128, 336, "锤头线", UP_SOFT))
    b.append(note(128, 354, "下影≥2×实体"))

    b.append(candle(242, 135, 182, 128, 190, 14))
    b.append(candle(270, 184, 238, 178, 246, 14))
    b.append(candle(298, 292, 274, 198, 298, 16))  # inv hammer
    b.append(candle(328, 272, 215, 205, 278, 14))  # confirm
    b.append(tag(298, 336, "倒转锤头", UP_SOFT))
    b.append(note(298, 354, "需次根阳线确认"))

    b.append(panel(430, 78, 382, 294, "上涨末端 · 看跌预警（流星 & 吊颈）", DOWN))
    b.append(candle(474, 290, 240, 234, 296, 14))
    b.append(candle(502, 238, 190, 182, 246, 14))
    b.append(candle(530, 180, 196, 118, 202, 16))  # shooting star
    b.append(candle(560, 198, 255, 192, 265, 14))  # confirm
    b.append(tag(530, 336, "流星线", DOWN_SOFT))
    b.append(note(530, 354, "上影≥2×实体"))

    b.append(candle(644, 290, 242, 235, 296, 14))
    b.append(candle(672, 240, 192, 186, 246, 14))
    b.append(candle(700, 162, 178, 158, 256, 16))  # hanging man
    b.append(candle(730, 182, 246, 178, 254, 14))  # confirm
    b.append(tag(700, 336, "吊颈线", DOWN_SOFT))
    b.append(note(700, 354, "务必等次根阴线"))
    figs["s1-l2-single-reversals.svg"] = svg_wrap("\n".join(b), "单根反转 K 线位置对照", "形状完全对称，但前置趋势与所处位置决定了截然相反的交易方向")

    # 4. s1-l2-doji-family.svg
    b = []
    items = [
        (125, "普通十字星", "多空暂时均衡", 215, 215, 155, 275, CYAN),
        (320, "长腿十字线", "剧烈扫荡与分歧", 215, 215, 118, 312, AMBER),
        (515, "T 字线（蜻蜓）", "低位强买盘托底", 142, 142, 142, 305, UP),
        (710, "墓碑十字线", "高位冲高被砸穿", 295, 295, 128, 295, DOWN),
    ]
    for x, t, desc, o, c, hi, lo, col in items:
        b.append(panel(x - 85, 86, 170, 282, t, col))
        b.append(f'<line x1="{x}" y1="{hi}" x2="{x}" y2="{lo}" stroke="{col}" stroke-width="2.5"/>')
        b.append(f'<line x1="{x-22}" y1="{o}" x2="{x+22}" y2="{o}" stroke="{col}" stroke-width="3.5"/>')
        b.append(note(x, 344, desc, col))
    figs["s1-l2-doji-family.svg"] = svg_wrap("\n".join(b), "十字星家族四形态", "横盘中的十字星是噪音，单边趋势末端的十字星是刹车灯")

    # 5. s1-l3-engulfing-piercing.svg
    b = []
    b.append(panel(28, 78, 382, 294, "吞没形态（实体完全覆盖）", CYAN))
    b.append(candle(115, 210, 255, 200, 265, 20))
    b.append(candle(150, 268, 178, 168, 276, 24))
    b.append(tag(132, 326, "看涨吞没（底部）", UP_SOFT))

    b.append(candle(275, 245, 200, 192, 255, 20))
    b.append(candle(310, 186, 274, 178, 284, 24))
    b.append(tag(292, 326, "看跌吞没（顶部）", DOWN_SOFT))

    b.append(panel(430, 78, 382, 294, "乌云盖顶 & 刺透（50% 穿透红线）", AMBER))
    # Dark cloud
    b.append(candle(515, 275, 165, 156, 284, 22))
    b.append(f'<line x1="485" y1="220" x2="582" y2="220" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    b.append(candle(550, 152, 242, 145, 252, 22))
    b.append(tag(532, 326, "乌云盖顶（跌破 50%）", DOWN_SOFT))
    b.append(note(584, 215, "50%", AMBER, "start"))

    # Piercing
    b.append(candle(675, 165, 275, 156, 284, 22))
    b.append(f'<line x1="645" y1="220" x2="742" y2="220" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    b.append(candle(710, 286, 196, 188, 294, 22))
    b.append(tag(692, 326, "刺透形态（站上 50%）", UP_SOFT))
    b.append(note(744, 215, "50%", AMBER, "start"))
    figs["s1-l3-engulfing-piercing.svg"] = svg_wrap("\n".join(b), "双根经典反转组合：吞没、乌云盖顶与刺透", "核心区别：吞没包住全部实体，乌云盖顶与刺透要求收盘穿过前根实体 50%")

    # 6. s1-l3-morning-evening-star.svg
    b = []
    b.append(panel(28, 78, 382, 294, "启明星 · 底部三步反转（看涨）", UP))
    b.append(candle(130, 155, 265, 145, 274, 24))
    b.append(candle(195, 292, 278, 264, 308, 16))
    b.append(candle(260, 268, 178, 168, 276, 24))
    b.append(f'<line x1="100" y1="210" x2="295" y2="210" stroke="{AMBER}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    b.append(note(130, 336, "1.大阴宣泄"))
    b.append(note(195, 336, "2.星线刹车", AMBER))
    b.append(note(260, 336, "3.大阳接管", UP_SOFT))

    b.append(panel(430, 78, 382, 294, "黄昏星 · 顶部三步反转（看跌）", DOWN))
    b.append(candle(532, 275, 165, 156, 284, 24))
    b.append(candle(597, 142, 156, 126, 170, 16))
    b.append(candle(662, 166, 256, 158, 266, 24))
    b.append(f'<line x1="502" y1="220" x2="698" y2="220" stroke="{AMBER}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    b.append(note(532, 336, "1.大阳冲刺"))
    b.append(note(597, 336, "2.星线犹豫", AMBER))
    b.append(note(662, 336, "3.大阴反杀", DOWN_SOFT))
    figs["s1-l3-morning-evening-star.svg"] = svg_wrap("\n".join(b), "三根星线反转：启明星与黄昏星", "第三根反向 K 线深入第一根实体 50% 以上确认主导权彻底易手")

    # 7. s1-l4-harami-tweezers.svg
    b = []
    b.append(panel(28, 78, 248, 294, "孕线（Harami · 刹车压缩）", CYAN))
    b.append(candle(125, 145, 285, 138, 294, 26))
    b.append(candle(172, 232, 198, 188, 242, 16))
    b.append(f'<line x1="96" y1="138" x2="215" y2="138" stroke="{CYAN}" stroke-width="1.2" stroke-dasharray="3 3"/>')
    b.append(f'<line x1="96" y1="294" x2="215" y2="294" stroke="{CYAN}" stroke-width="1.2" stroke-dasharray="3 3"/>')
    b.append(note(152, 344, "等待突破母线上下边界确认"))

    b.append(panel(296, 78, 248, 294, "平头顶部 / 底部（Tweezers）", AMBER))
    b.append(f'<line x1="335" y1="148" x2="505" y2="148" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    b.append(candle(390, 265, 175, 148, 274, 22))
    b.append(candle(445, 175, 255, 148, 264, 22))
    b.append(tag(420, 138, "两根精准同高受阻", AMBER))
    b.append(note(420, 344, "关键水平位共振时极强"))

    b.append(panel(564, 78, 248, 294, "捉腰带线（开盘即表态）", UP))
    b.append(candle(650, 292, 152, 144, 292, 24))
    b.append(candle(725, 152, 292, 152, 300, 24))
    b.append(note(650, 326, "看涨捉腰带", UP_SOFT))
    b.append(note(725, 326, "看跌捉腰带", DOWN_SOFT))
    figs["s1-l4-harami-tweezers.svg"] = svg_wrap("\n".join(b), "进阶 K 线信号：孕线、平头与捉腰带", "波动率收缩与精准同价受阻，常是变盘前最精细的提示")

    # 8. s1-l4-continuation-candles.svg
    b = []
    b.append(panel(28, 78, 382, 294, "上升三法（健康顺势中继）", UP))
    b.append(candle(96, 286, 172, 166, 292, 22))
    b.append(candle(146, 182, 206, 176, 214, 14))
    b.append(candle(186, 204, 232, 198, 240, 14))
    b.append(candle(226, 230, 252, 222, 260, 14))
    b.append(candle(280, 246, 134, 126, 254, 22))
    b.append(f'<line x1="72" y1="292" x2="310" y2="292" stroke="{UP}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    b.append(tag(200, 336, "回调小阴始终不破首根大阳底", UP_SOFT))

    b.append(panel(430, 78, 382, 294, "红三兵（稳健多头推进）", CYAN))
    b.append(candle(535, 295, 240, 234, 300, 22))
    b.append(candle(605, 250, 192, 186, 258, 22))
    b.append(candle(675, 202, 142, 136, 210, 22))
    b.append(tag(615, 336, "依次抬高收盘，上影短、实体饱满", CYAN))
    figs["s1-l4-continuation-candles.svg"] = svg_wrap("\n".join(b), "持续 K 线形态：上升三法与红三兵", "区分“健康换手回调”与“真正见顶”，拿住顺势主升段")

    # 9. s2-l1-top-reversals.svg
    b = []
    b.append(panel(28, 78, 382, 294, "头肩顶（理论目标 1H – 1.5H）", DOWN))
    b.append(f'<line x1="56" y1="230" x2="386" y2="230" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 4"/>')
    b.append(poly([(60, 310), (112, 175), (146, 230), (195, 122), (242, 230), (286, 178), (324, 262), (344, 232), (382, 340)], DOWN_SOFT, 2.6))
    b.append(f'<line x1="195" y1="122" x2="195" y2="230" stroke="{CYAN}" stroke-width="1.5" stroke-dasharray="3 3"/>')
    b.append(tag(112, 165, "左肩", MUTED))
    b.append(tag(195, 114, "头部", DOWN_SOFT))
    b.append(tag(286, 168, "右肩", MUTED))
    b.append(tag(208, 178, "H", CYAN, "start"))
    b.append(tag(322, 218, "卖点1", AMBER))
    b.append(tag(356, 220, "卖点2回抽", AMBER))

    b.append(panel(430, 78, 382, 294, "双重顶 M 头（理论目标 1H）", DOWN))
    b.append(f'<line x1="458" y1="230" x2="788" y2="230" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 4"/>')
    b.append(poly([(462, 315), (530, 145), (586, 230), (646, 152), (706, 268), (730, 232), (776, 326)], DOWN_SOFT, 2.6))
    b.append(f'<line x1="530" y1="145" x2="530" y2="230" stroke="{CYAN}" stroke-width="1.5" stroke-dasharray="3 3"/>')
    b.append(f'<line x1="776" y1="230" x2="776" y2="315" stroke="{CYAN}" stroke-width="1.5" stroke-dasharray="3 3"/>')
    b.append(tag(542, 190, "H", CYAN, "start"))
    b.append(tag(764, 280, "1H", CYAN, "end"))
    b.append(tag(586, 248, "颈线位", AMBER))
    figs["s2-l1-top-reversals.svg"] = svg_wrap("\n".join(b), "经典顶部反转形态：头肩顶与双重顶（M 头）", "未破颈线前皆为震荡；破颈线（卖点1）与反抽受阻（卖点2）方为结构确认")

    # 10. s2-l2-bottom-reversals.svg
    b = []
    b.append(panel(28, 78, 382, 294, "头肩底（右肩缩量 + 突破放量）", UP))
    b.append(f'<line x1="56" y1="210" x2="386" y2="210" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 4"/>')
    b.append(poly([(60, 130), (110, 262), (146, 210), (196, 318), (244, 210), (288, 260), (326, 178), (348, 208), (384, 120)], UP_SOFT, 2.6))
    b.append(tag(110, 278, "左肩", MUTED))
    b.append(tag(196, 336, "头部", UP_SOFT))
    b.append(tag(288, 278, "右肩(缩量)", MUTED))
    b.append(tag(326, 166, "放量突破", UP_SOFT))
    b.append(tag(356, 226, "回踩买点", AMBER))

    b.append(panel(430, 78, 382, 294, "双重底 W 底（颈线确认与 1H 目标）", UP))
    b.append(f'<line x1="458" y1="216" x2="788" y2="216" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 4"/>')
    b.append(poly([(462, 132), (528, 300), (586, 216), (646, 292), (708, 176), (732, 214), (778, 130)], UP_SOFT, 2.6))
    b.append(f'<line x1="528" y1="216" x2="528" y2="300" stroke="{CYAN}" stroke-width="1.5" stroke-dasharray="3 3"/>')
    b.append(f'<line x1="778" y1="216" x2="778" y2="132" stroke="{CYAN}" stroke-width="1.5" stroke-dasharray="3 3"/>')
    b.append(tag(540, 262, "H", CYAN, "start"))
    b.append(tag(766, 175, "1H", CYAN, "end"))
    b.append(tag(586, 204, "颈线突破放量", AMBER))
    figs["s2-l2-bottom-reversals.svg"] = svg_wrap("\n".join(b), "经典底部反转形态：头肩底与双重底（W 底）", "底部突破颈线必须配合成交量放大，回踩颈线企稳是最稳健的买点")

    # 11. s2-l3-triangles-flags.svg
    b = []
    b.append(panel(28, 78, 382, 294, "上升三角形（2/3–3/4 区域放量突破）", CYAN))
    b.append(f'<line x1="88" y1="176" x2="352" y2="176" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    b.append(f'<line x1="88" y1="304" x2="352" y2="176" stroke="{UP}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    b.append(poly([(56, 336), (118, 176), (156, 268), (200, 176), (236, 230), (268, 176), (312, 118)], UP_SOFT, 2.6))
    b.append(tag(275, 162, "最佳突破区", UP_SOFT))
    b.append(note(220, 344, "低点不断抬高，上方水平阻力终被买穿"))

    b.append(panel(430, 78, 382, 294, "上升趋势中的下降旗形（旗杆等距 H）", UP))
    b.append(poly([(470, 326), (546, 170)], UP, 3.0))
    b.append(f'<line x1="546" y1="166" x2="672" y2="210" stroke="{CYAN}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    b.append(f'<line x1="546" y1="216" x2="672" y2="260" stroke="{CYAN}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    b.append(poly([(546, 170), (576, 224), (602, 188), (632, 242), (656, 204), (702, 152), (766, 108)], UP_SOFT, 2.5))
    b.append(tag(498, 245, "旗杆 H", UP_SOFT))
    b.append(tag(612, 282, "缩量反向微倾整理", CYAN))
    b.append(tag(724, 140, "突破上沿续涨", UP_SOFT))
    figs["s2-l3-triangles-flags.svg"] = svg_wrap("\n".join(b), "中继持续形态：上升三角形与下降旗形", "整理期间缩量收敛，顺主趋势放量突破后延续第二波行情")

    # 12. s2-l4-wedges-zigzag.svg
    b = []
    b.append(panel(28, 78, 248, 294, "下降楔形（偏看涨）", UP))
    b.append(f'<line x1="60" y1="162" x2="236" y2="238" stroke="{CYAN}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    b.append(f'<line x1="60" y1="224" x2="236" y2="262" stroke="{CYAN}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    b.append(poly([(46, 300), (74, 168), (110, 232), (144, 198), (176, 248), (206, 226), (252, 148)], UP_SOFT, 2.4))
    b.append(note(152, 344, "下探幅度递减，向上突破"))

    b.append(panel(296, 78, 248, 294, "上升楔形（偏看跌）", DOWN))
    b.append(f'<line x1="328" y1="224" x2="504" y2="162" stroke="{CYAN}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    b.append(f'<line x1="328" y1="286" x2="504" y2="186" stroke="{CYAN}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    b.append(poly([(314, 138), (344, 276), (380, 206), (412, 242), (446, 184), (474, 204), (518, 308)], DOWN_SOFT, 2.4))
    b.append(note(420, 344, "新高乏力，跌破下沿加速"))

    b.append(panel(564, 78, 248, 294, "ABC 之字形三波回调", AMBER))
    b.append(zone(584, 232, 208, 44, AMBER, 0.14))
    b.append(poly([(584, 318), (642, 140), (682, 222), (710, 186), (744, 258), (794, 128)], UP_SOFT, 2.5))
    b.append(tag(682, 238, "A", AMBER))
    b.append(tag(710, 176, "B", AMBER))
    b.append(tag(744, 276, "C (0.5-0.618)", AMBER))
    b.append(note(688, 344, "C 浪企稳为顺势接回区"))
    figs["s2-l4-wedges-zigzag.svg"] = svg_wrap("\n".join(b), "楔形与 ABC 之字形调整", "楔形看反方向破位，ABC 三波回调配合黄金分割 0.382–0.618 顺势接力")

    # 13. s3-l1-trend-structure.svg
    b = []
    b.append(panel(28, 78, 248, 294, "上升趋势（HH / HL）", UP))
    b.append(poly([(48, 305), (96, 225), (126, 260), (174, 175), (206, 210), (254, 125)], UP_SOFT, 2.6))
    b.append(tag(96, 214, "HH", UP_SOFT))
    b.append(tag(126, 276, "HL", CYAN))
    b.append(tag(174, 164, "HH", UP_SOFT))
    b.append(tag(206, 226, "HL", CYAN))
    b.append(tag(254, 116, "HH", UP_SOFT))
    b.append(note(152, 344, "高点与低点依次抬高"))

    b.append(panel(296, 78, 248, 294, "下降趋势（LH / LL）", DOWN))
    b.append(poly([(316, 130), (364, 215), (394, 178), (442, 265), (474, 228), (522, 315)], DOWN_SOFT, 2.6))
    b.append(tag(364, 232, "LL", DOWN_SOFT))
    b.append(tag(394, 168, "LH", AMBER))
    b.append(tag(442, 282, "LL", DOWN_SOFT))
    b.append(tag(474, 218, "LH", AMBER))
    b.append(note(420, 344, "高点与低点依次压低"))

    b.append(panel(564, 78, 248, 294, "横向震荡（无趋势区间）", AMBER))
    b.append(zone(584, 166, 208, 126, AMBER, 0.1))
    b.append(f'<line x1="584" y1="166" x2="792" y2="166" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    b.append(f'<line x1="584" y1="292" x2="792" y2="292" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    b.append(poly([(590, 265), (626, 170), (664, 286), (704, 172), (744, 288), (784, 180)], CYAN, 2.4))
    b.append(note(688, 344, "高低点水平交错，用箱体思路"))
    figs["s3-l1-trend-structure.svg"] = svg_wrap("\n".join(b), "道氏结构：三种市场环境的客观定义", "先通过高低点序列识别市场环境，再决定用趋势工具还是震荡工具")

    # 14. s3-l2-trendline-channel.svg
    b = []
    b.append(panel(28, 78, 784, 294, "有效上升趋势线（三点验证）与平行通道线", CYAN))
    b.append(f'<line x1="84" y1="336" x2="740" y2="152" stroke="{UP}" stroke-width="2.2"/>')
    b.append(f'<line x1="84" y1="246" x2="740" y2="62" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 4"/>')
    b.append(poly([(100, 330), (196, 216), (274, 282), (374, 168), (446, 234), (558, 118), (618, 186), (722, 92)], CYAN, 2.6))
    for cx, cy, lbl in [(100, 330, "点1"), (274, 282, "点2（定线）"), (446, 234, "点3（验证有效）"), (618, 186, "点4（顺势回踩）")]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="{UP}"/>')
        b.append(tag(cx + 10, cy + 20, lbl, UP_SOFT))
    b.append(tag(548, 106, "平行通道上轨（减仓/加速观察区）", AMBER))
    b.append(note(220, 358, "健康趋势线斜率通常在 30°–45°，不随意穿过 K 线实体"))
    figs["s3-l2-trendline-channel.svg"] = svg_wrap("\n".join(b), "趋势线三点验证与平行通道", "两点只能画试验线，第三点实际反弹才确认市场共识")

    # 15. s3-l2-sr-flip.svg
    b = []
    b.append(panel(28, 78, 784, 294, "水平关键带与支撑阻力角色互换（Break & Retest）", UP))
    b.append(zone(56, 208, 728, 32, AMBER, 0.16))
    b.append(f'<line x1="56" y1="208" x2="784" y2="208" stroke="{AMBER}" stroke-width="1.3" stroke-dasharray="4 3"/>')
    b.append(f'<line x1="56" y1="240" x2="784" y2="240" stroke="{AMBER}" stroke-width="1.3" stroke-dasharray="4 3"/>')
    b.append(poly([(70, 328), (165, 222), (240, 305), (330, 220), (400, 292), (495, 148), (576, 218), (745, 112)], UP_SOFT, 2.8))
    b.append(tag(165, 198, "阻力受阻 1", DOWN_SOFT))
    b.append(tag(330, 198, "阻力受阻 2", DOWN_SOFT))
    b.append(tag(486, 136, "放量有效突破", UP_SOFT))
    b.append(f'<circle cx="576" cy="218" r="6" fill="{UP}"/>')
    b.append(tag(590, 260, "旧阻力 → 新支撑（回踩确认买点）", UP_SOFT))
    figs["s3-l2-sr-flip.svg"] = svg_wrap("\n".join(b), "水平支撑阻力带与角色互换（S/R Flip）", "把支撑阻力当成一个有厚度的区域带，重点捕捉突破后的回踩确认")

    # 16. s3-l3-123-rule.svg
    b = []
    b.append(panel(28, 78, 382, 294, "1-2-3 趋势反转准则（三步确认）", DOWN))
    b.append(f'<line x1="56" y1="322" x2="270" y2="112" stroke="{UP}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    b.append(f'<line x1="172" y1="246" x2="378" y2="246" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    b.append(poly([(66, 312), (168, 128), (222, 246), (278, 174), (324, 246), (376, 336)], DOWN_SOFT, 2.6))
    b.append(tag(194, 194, "① 破趋势线", AMBER))
    b.append(tag(278, 162, "② 不再创新高", AMBER))
    b.append(tag(342, 264, "③ 破前低确认", DOWN_SOFT))

    b.append(panel(430, 78, 382, 294, "2B 假突破结构（左侧提前预警）", AMBER))
    b.append(f'<line x1="468" y1="154" x2="778" y2="154" stroke="{CYAN}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    b.append(poly([(466, 312), (558, 154), (620, 246), (674, 134), (712, 176), (776, 326)], DOWN_SOFT, 2.6))
    b.append(f'<circle cx="674" cy="134" r="5.5" fill="{AMBER}"/>')
    b.append(tag(674, 120, "刺破前高迅速跌回（2B）", AMBER))
    b.append(note(620, 344, "止损置于假突破高点外，盈亏比极高"))
    figs["s3-l3-123-rule.svg"] = svg_wrap("\n".join(b), "趋势反转判定：1-2-3 准则与 2B 假突破", "破趋势线只是刹车；不再创新高 + 跌破前低才正式确认趋势掉头")

    # 17. s3-l4-chan-structure.svg
    b = []
    b.append(panel(28, 78, 248, 294, "1. 顶分型 & 底分型", CYAN))
    b.append(candle(86, 200, 170, 160, 210, 14))
    b.append(candle(112, 172, 136, 124, 180, 14))
    b.append(candle(138, 144, 186, 140, 196, 14))
    b.append(tag(112, 114, "顶分型", DOWN_SOFT))
    b.append(candle(176, 242, 276, 236, 286, 14))
    b.append(candle(202, 274, 306, 266, 318, 14))
    b.append(candle(228, 298, 258, 250, 304, 14))
    b.append(tag(202, 336, "底分型", UP_SOFT))

    b.append(panel(296, 78, 248, 294, "2. 笔（顶底间≥1独立K）", UP))
    b.append(poly([(330, 305), (418, 145), (508, 290)], UP_SOFT, 2.8))
    b.append(f'<circle cx="330" cy="305" r="4.5" fill="{UP}"/>')
    b.append(f'<circle cx="418" cy="145" r="4.5" fill="{DOWN}"/>')
    b.append(f'<circle cx="508" cy="290" r="4.5" fill="{UP}"/>')
    b.append(tag(370, 218, "向上笔", UP_SOFT))
    b.append(tag(476, 218, "向下笔", DOWN_SOFT))
    b.append(note(420, 344, "规范化交替连接所有顶底"))

    b.append(panel(564, 78, 248, 294, "3. 线段（≥3笔且有重叠）", AMBER))
    b.append(zone(586, 188, 204, 58, CYAN, 0.14))
    b.append(poly([(592, 310), (656, 168), (696, 248), (776, 126)], MUTED, 2.0, "4 3"))
    b.append(poly([(592, 310), (776, 126)], AMBER, 3.0))
    b.append(tag(690, 218, "前三笔重叠区", CYAN))
    b.append(note(688, 344, "线段只会被另一条线段破坏"))
    figs["s3-l4-chan-structure.svg"] = svg_wrap("\n".join(b), "缠论四级几何提纯：分型 → 笔 → 线段", "先消除包含关系，再用严格几何规则把杂乱波动还原为清晰波段")

    # 18. s3-l4-chan-pivot.svg
    b = []
    b.append(panel(28, 78, 784, 294, "缠论中枢（ZG / ZD）与第一、二、三类买点", UP))
    b.append(zone(282, 198, 248, 66, CYAN, 0.16))
    b.append(f'<line x1="282" y1="198" x2="740" y2="198" stroke="{CYAN}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    b.append(f'<line x1="282" y1="264" x2="530" y2="264" stroke="{CYAN}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    b.append(poly([(64, 146), (144, 336), (218, 232), (260, 294), (324, 182), (376, 272), (432, 190), (492, 266), (596, 134), (658, 186), (766, 98)], UP_SOFT, 2.7))
    b.append(tag(542, 194, "ZG（中枢上沿）", CYAN, "start"))
    b.append(tag(542, 270, "ZD（中枢下沿）", CYAN, "start"))
    for cx, cy, lbl, col in [(144, 336, "一买（背驰低点）", AMBER), (260, 294, "二买（不破前低）", UP_SOFT), (658, 186, "三买（回踩不破 ZG）", UP)]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{col}"/>')
        b.append(tag(cx, cy + 20, lbl, col))
    figs["s3-l4-chan-pivot.svg"] = svg_wrap("\n".join(b), "缠论中枢与三类买点位置图", "一买博背驰转折，二买认低点抬高，三买抓离开中枢后回踩不进 ZG 的主升段")

    # 19. s4-l1-ma-sar.svg
    b = []
    b.append(panel(28, 78, 784, 294, "MA30 / MA60 / MA90 多头排列 + SAR 抛物线跟踪", UP))
    # MA lines
    b.append(poly([(60, 326), (220, 296), (400, 256), (580, 212), (760, 168)], VIOLET, 2.0))
    b.append(poly([(60, 306), (220, 268), (400, 222), (580, 174), (760, 128)], AMBER, 2.4))
    b.append(poly([(60, 286), (220, 240), (400, 188), (580, 140), (760, 96)], CYAN, 2.0))
    # Price
    b.append(poly([(70, 292), (160, 220), (226, 264), (340, 160), (414, 218), (545, 118), (608, 166), (750, 94)], UP_SOFT, 2.8))
    # SAR dots under swing
    for sx, sy in [(250, 286), (280, 262), (310, 232), (340, 206), (445, 244), (480, 216), (515, 182), (638, 192), (676, 162), (714, 134)]:
        b.append(f'<circle cx="{sx}" cy="{sy}" r="3.5" fill="{AMBER}"/>')
    b.append(tag(766, 98, "MA30", CYAN, "start"))
    b.append(tag(766, 132, "MA60", AMBER, "start"))
    b.append(tag(766, 172, "MA90", VIOLET, "start"))
    b.append(tag(414, 238, "回踩 MA60 支撑企稳", UP_SOFT))
    b.append(note(220, 356, "黄点为 SAR 抛物线停损轨：收盘不破 SAR 则持续持仓"))
    figs["s4-l1-ma-sar.svg"] = svg_wrap("\n".join(b), "均线多头排列（MA30/60/90）与 SAR 趋势跟踪", "MA60 锚定中期牛熊分界，SAR 提供随时间加速上移的移动止损")

    # 20. s4-l2-macd-divergence.svg
    b = []
    b.append(panel(28, 78, 784, 142, "价格走势（创出更高高点）", UP))
    b.append(poly([(70, 202), (190, 142), (280, 176), (410, 108), (510, 168), (640, 182), (750, 205)], UP_SOFT, 2.6))
    b.append(f'<line x1="190" y1="142" x2="410" y2="108" stroke="{AMBER}" stroke-width="2" stroke-dasharray="4 3"/>')
    b.append(tag(300, 114, "价格高点抬高 ↗", UP_SOFT))

    b.append(panel(28, 232, 784, 142, "MACD 指标（快线高点降低 → 形成梯形顶背离）", DOWN))
    b.append(f'<line x1="56" y1="326" x2="784" y2="326" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="4 4"/>')
    b.append(note(766, 322, "零轴", MUTED))
    # Histogram bars
    for i, bh in enumerate([16, 34, 48, 56, 38, 20, 10, 22, 32, 26, 14, -12, -26, -34]):
        bx = 100 + i * 48
        col = UP if bh > 0 else DOWN
        y0 = 326 - bh if bh > 0 else 326
        b.append(f'<rect x="{bx}" y="{y0}" width="16" height="{abs(bh)}" rx="2" fill="{col}" opacity="0.65"/>')
    b.append(poly([(100, 320), (244, 266), (340, 304), (484, 286), (620, 342), (740, 358)], CYAN, 2.4))
    b.append(f'<line x1="244" y1="266" x2="484" y2="286" stroke="{DOWN_SOFT}" stroke-width="2" stroke-dasharray="4 3"/>')
    b.append(tag(370, 268, "MACD 动能高点下降 ↘（梯形背离）", DOWN_SOFT))
    figs["s4-l2-macd-divergence.svg"] = svg_wrap("\n".join(b), "MACD 顶背离与梯形理论", "价格创新高而 MACD 高点与柱面积同步萎缩，构成经典动能衰减预警")

    # 21. s4-l3-macd-8-patterns-top.svg
    b = []
    cards_top = [
        (28, 78, "1. 佛手向上", "金叉回抽不死叉即起", [(52, 186), (104, 140), (144, 162), (196, 114)], [(52, 194), (104, 158), (144, 168), (196, 134)], 198),
        (228, 78, "2. 空中缆绳", "零轴上两线粘合再发散", [(250, 192), (300, 152), (344, 152), (394, 114)], [(250, 198), (300, 158), (344, 156), (394, 134)], 198),
        (428, 78, "3. 空中缆车", "零轴上短暂死叉再金叉", [(450, 186), (496, 134), (536, 174), (592, 114)], [(450, 192), (496, 154), (536, 162), (592, 136)], 198),
        (628, 78, "4. 漫步青云", "下穿零轴迅速站回金叉", [(650, 168), (694, 212), (736, 186), (792, 118)], [(650, 176), (694, 198), (736, 194), (792, 142)], 186),
    ]
    for x, y, title, desc, dif, dea, zy in cards_top:
        b.append(panel(x, y, 184, 294, title, UP))
        b.append(f'<line x1="{x+14}" y1="{zy+40}" x2="{x+170}" y2="{zy+40}" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="3 3"/>')
        b.append(note(x + 162, zy + 35, "0轴", MUTED, "end"))
        b.append(poly([(px, py + 40) for px, py in dea], AMBER, 2.0))
        b.append(poly([(px, py + 40) for px, py in dif], CYAN, 2.5))
        b.append(note(x + 92, 344, desc, UP_SOFT))
    figs["s4-l3-macd-8-patterns-top.svg"] = svg_wrap("\n".join(b), "MACD 八大经典形态 · 零轴上强势洗盘四式", "蓝线 DIF / 黄线 DEA：均处于多头格局中的洗盘接力，胜率最高")

    # 22. s4-l3-macd-8-patterns-bottom.svg
    b = []
    cards_bot = [
        (28, 78, "5. 天鹅展翅", "零轴下金叉回抽不死叉", [(52, 260), (104, 214), (144, 232), (196, 176)], [(52, 266), (104, 232), (144, 238), (196, 200)]),
        (228, 78, "6. 小鸭出水", "零轴下金叉→弱死叉→再金", [(250, 262), (294, 212), (336, 246), (394, 176)], [(250, 268), (294, 230), (336, 236), (394, 202)]),
        (428, 78, "7. 海底电缆", "零轴下长期粘合后发散", [(450, 246), (506, 244), (546, 244), (594, 182)], [(450, 250), (506, 248), (546, 247), (594, 206)]),
        (628, 78, "8. 海底捞月", "零轴下底背离二次金叉", [(650, 276), (692, 232), (732, 252), (792, 178)], [(650, 270), (692, 244), (732, 248), (792, 204)]),
    ]
    for x, y, title, desc, dif, dea in cards_bot:
        b.append(panel(x, y, 184, 294, title, CYAN))
        b.append(f'<line x1="{x+14}" y1="180" x2="{x+170}" y2="180" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="3 3"/>')
        b.append(note(x + 162, 174, "0轴", MUTED, "end"))
        b.append(poly([(px, py + 24) for px, py in dea], AMBER, 2.0))
        b.append(poly([(px, py + 24) for px, py in dif], CYAN, 2.5))
        b.append(note(x + 92, 344, desc, CYAN))
    figs["s4-l3-macd-8-patterns-bottom.svg"] = svg_wrap("\n".join(b), "MACD 八大经典形态 · 零轴下筑底转强四式", "抛压枯竭的底部结构，适合结合支撑位轻仓左侧观察与突破加仓")

    # 23. s4-l4-fibonacci.svg
    b = []
    b.append(panel(28, 78, 784, 294, "黄金分割回调带（0.382 / 0.5 / 0.618）与扩展目标（1.618）", AMBER))
    levels = [
        (110, "1.618 扩展目标", UP_SOFT),
        (162, "0.000 波段高点", TEXT),
        (218, "0.382 浅回调（强趋势）", CYAN),
        (246, "0.500 二分之一中轴", AMBER),
        (274, "0.618 黄金分割核心支撑", AMBER),
        (332, "1.000 波段起点", MUTED),
    ]
    b.append(zone(180, 246, 580, 28, AMBER, 0.14))
    for ly, lbl, col in levels:
        b.append(f'<line x1="80" y1="{ly}" x2="770" y2="{ly}" stroke="{col}" stroke-width="1.3" stroke-dasharray="4 3" opacity="0.8"/>')
        b.append(tag(764, ly - 5, lbl, col, "end"))
    b.append(poly([(96, 332), (240, 162), (370, 274), (560, 110)], UP_SOFT, 2.8))
    b.append(f'<circle cx="370" cy="274" r="6" fill="{AMBER}"/>')
    b.append(tag(370, 298, "黄金口袋企稳共振买点", AMBER))
    figs["s4-l4-fibonacci.svg"] = svg_wrap("\n".join(b), "黄金分割量化测算示意", "回调深度衡量趋势强弱，与水平支撑阻力共振时最具交易价值")

    # 24. s5-l1-wyckoff-cycle.svg
    b = []
    b.append(panel(28, 78, 784, 294, "威科夫市场四阶段循环（综合人资金轨迹）", VIOLET))
    b.append(zone(52, 246, 176, 84, UP, 0.12))
    b.append(zone(436, 110, 176, 84, DOWN, 0.12))
    b.append(poly([
        (60, 292), (92, 260), (124, 314), (156, 264), (190, 326), (222, 256),  # Accumulation
        (276, 212), (310, 232), (382, 148), (436, 128),  # Markup
        (468, 178), (506, 124), (542, 182), (576, 114), (608, 186),  # Distribution
        (666, 238), (698, 212), (768, 326)  # Markdown
    ], CYAN, 2.7))
    b.append(tag(140, 238, "1. 吸筹（Accumulation）", UP_SOFT))
    b.append(tag(330, 142, "2. 拉升（Markup）", UP))
    b.append(tag(524, 102, "3. 派发（Distribution）", DOWN_SOFT))
    b.append(tag(718, 254, "4. 下跌（Markdown）", DOWN))
    b.append(note(420, 356, "因果定律：底部/顶部横盘筹码换手越久（因），拉升/下跌波段越长（果）"))
    figs["s5-l1-wyckoff-cycle.svg"] = svg_wrap("\n".join(b), "威科夫市场四阶段循环", "穿透图形表象，识别主力吸筹建仓与高位派发的核心周期")

    # 25. s5-l2-wyckoff-events.svg
    b = []
    b.append(panel(28, 78, 382, 294, "吸筹核心事件（SC → Spring → SOS → LPS）", UP))
    b.append(zone(58, 214, 240, 84, UP, 0.11))
    b.append(poly([(52, 142), (88, 298), (124, 214), (162, 294), (206, 220), (242, 324), (274, 244), (318, 174), (344, 212), (386, 122)], UP_SOFT, 2.6))
    b.append(tag(88, 314, "SC", MUTED))
    b.append(tag(124, 206, "AR", MUTED))
    b.append(tag(242, 342, "Spring 弹簧", AMBER))
    b.append(tag(318, 164, "SOS 突破", UP_SOFT))
    b.append(tag(352, 228, "LPS 回踩", UP))

    b.append(panel(430, 78, 382, 294, "派发核心事件（BC → UTAD → SOW → LPSY）", DOWN))
    b.append(zone(460, 148, 240, 84, DOWN, 0.11))
    b.append(poly([(454, 306), (490, 148), (526, 232), (566, 152), (608, 228), (644, 122), (676, 204), (720, 276), (748, 234), (788, 336)], DOWN_SOFT, 2.6))
    b.append(tag(490, 140, "BC", MUTED))
    b.append(tag(644, 114, "UTAD 诱多", AMBER))
    b.append(tag(718, 294, "SOW 破冰", DOWN_SOFT))
    b.append(tag(764, 228, "LPSY", DOWN))
    figs["s5-l2-wyckoff-events.svg"] = svg_wrap("\n".join(b), "威科夫吸筹与派发关键事件对照", "Spring 与 UTAD 都是扫流动性假动作；LPS 与 LPSY 是最稳健的右侧确认点")

    # 26. s5-l3-market-psychology.svg
    b = []
    b.append(panel(28, 78, 784, 294, "主力节奏 vs 散户情绪曲线（如何跳出追涨杀跌轮回）", VIOLET))
    b.append(poly([(60, 314), (160, 278), (270, 210), (390, 118), (470, 160), (570, 246), (680, 326), (776, 286)], CYAN, 2.8))
    points = [
        (82, 308, "绝望割肉（主力吸筹）", UP_SOFT, -14),
        (184, 266, "怀疑不敢买", MUTED, -14),
        (390, 118, "狂热 FOMO 追高（主力派发）", DOWN_SOFT, -12),
        (510, 198, "侥幸硬扛不止损", AMBER, -14),
        (680, 326, "崩盘割在地板", DOWN, 20),
    ]
    for px, py, lbl, col, dy in points:
        b.append(f'<circle cx="{px}" cy="{py}" r="5.5" fill="{col}"/>')
        b.append(tag(px, py + dy, lbl, col))
    figs["s5-l3-market-psychology.svg"] = svg_wrap("\n".join(b), "金融市场情绪周期与博弈真相", "价格拐点总是对应情绪极端值：用规则清单取代盘中多巴胺决策")

    # 27. s6-l1-multi-timeframe.svg
    b = []
    b.append(panel(28, 78, 248, 294, "1. 大周期（日线）定方向", UP))
    b.append(poly([(52, 310), (112, 232), (146, 258), (212, 162), (248, 196)], UP_SOFT, 2.8))
    b.append(tag(152, 336, "明确上升趋势 → 只找做多", UP_SOFT))

    b.append(panel(296, 78, 248, 294, "2. 中周期（4H）找位置", AMBER))
    b.append(zone(320, 236, 200, 32, AMBER, 0.16))
    b.append(poly([(320, 150), (378, 246), (424, 206), (468, 252), (512, 186)], CYAN, 2.6))
    b.append(tag(420, 336, "回踩 0.618 + 水平支撑带", AMBER))

    b.append(panel(564, 78, 248, 294, "3. 小周期（1H）扣扳机", CYAN))
    b.append(candle(616, 224, 266, 218, 274, 16))
    b.append(candle(654, 272, 258, 254, 306, 16))  # hammer
    b.append(candle(692, 256, 204, 198, 262, 16))  # engulfing confirm
    b.append(candle(730, 204, 162, 154, 210, 16))
    b.append(tag(688, 336, "锤头 + 吞没收盘确认入场", UP_SOFT))
    figs["s6-l1-multi-timeframe.svg"] = svg_wrap("\n".join(b), "三层多周期联动框架（4–6 倍级差）", "大周期定顺逆、中周期画战场、小周期找精准低风险扳机")

    # 28. s6-l2-contract-liquidation.svg
    b = []
    b.append(panel(28, 78, 460, 294, "合约市场高频插针：流动性强平池清扫", DOWN))
    b.append(zone(52, 246, 412, 24, AMBER, 0.14))
    b.append(tag(260, 262, "显眼支撑位下方聚集大量高倍止损/强平单", AMBER))
    b.append(candle(110, 178, 224, 172, 236, 18))
    b.append(candle(166, 224, 240, 218, 246, 18))
    b.append(candle(222, 238, 212, 206, 336, 20))  # liquidation wick
    b.append(candle(278, 210, 166, 158, 216, 18))
    b.append(candle(334, 166, 134, 128, 174, 18))
    b.append(tag(222, 352, "瞬时插针扫爆高倍多单后拉回", DOWN_SOFT))

    b.append(panel(508, 78, 304, 294, "不同杠杆的反向爆仓容错空间", CYAN))
    bars_lev = [("2x 有效杠杆", 220, UP), ("5x 有效杠杆", 120, CYAN), ("10x 杠杆", 66, AMBER), ("25x 杠杆", 32, DOWN), ("50x 杠杆", 16, DOWN)]
    for idx, (lbl, bw, col) in enumerate(bars_lev):
        yy = 136 + idx * 44
        b.append(note(528, yy + 14, lbl, TEXT, "start"))
        b.append(f'<rect x="616" y="{yy}" width="{bw * 0.78}" height="20" rx="4" fill="{col}" opacity="0.85"/>')
    b.append(note(660, 356, "杠杆越高，容错越窄，越容易死在普通影线里"))
    figs["s6-l2-contract-liquidation.svg"] = svg_wrap("\n".join(b), "合约 K 线插针机制与杠杆爆仓空间", "方向看对但杠杆过高，一根普通插针就能把仓位清零")

    # 29. s6-l3-trading-system.svg
    b = []
    steps = [
        (46, "01 · 环境定调", "趋势结构 + 威科夫阶段", "只做顺大势与清晰阶段", CYAN),
        (240, "02 · 关键位置", "S/R 互换 + 黄金分割", "拒绝在真空中间随意开仓", AMBER),
        (434, "03 · 扳机与风控", "K线/MACD + 以损定仓", "单笔风险 ≤ 1%–2% 账户", UP),
        (628, "04 · 过程复盘", "四象限日志 + AI 复盘", "按纪律打分而非只看盈亏", VIOLET),
    ]
    for i, (x, t, sub, desc, col) in enumerate(steps):
        b.append(panel(x, 118, 166, 206, t, col))
        b.append(tag(x + 83, 190, sub, col))
        b.append(note(x + 83, 240, desc, MUTED))
        if i < 3:
            ax = x + 168
            b.append(f'<line x1="{ax}" y1="220" x2="{ax+24}" y2="220" stroke="{MUTED}" stroke-width="2"/>')
            b.append(f'<polygon points="{ax+24},215 {ax+31},220 {ax+24},225" fill="{MUTED}"/>')
    b.append(note(420, 358, "长期正期望公式：Expectancy = 胜率 × 平均盈利(R) − 败率 × 1R"))
    figs["s6-l3-trading-system.svg"] = svg_wrap("\n".join(b), "职业交易系统四步闭环", "把 22 课沉淀为可重复执行的下单检查清单与复盘迭代引擎")

    for fname, content in figs.items():
        with open(os.path.join(OUT_DIR, fname), "w", encoding="utf-8") as f:
            f.write(content)
    print(f"Generated {len(figs)} SVG figures in {OUT_DIR}")


if __name__ == "__main__":
    build_all()

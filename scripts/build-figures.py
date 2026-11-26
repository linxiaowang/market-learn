#!/usr/bin/env python3
"""Generate schematic teaching SVGs for market-learn. Run from repo root."""

from __future__ import annotations

from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "public" / "figures"

INK = "#E5E7EB"
MUTED = "#9CA3AF"
LINE = "#2A3548"
GRID = "#1A2333"
BG = "#0B0F17"
CARD = "#141B29"
BLUE = "#38BDF8"
BLUE_SOFT = "#102433"
RED = "#F43F5E"
RED_SOFT = "#3A121C"
GREEN = "#10B981"
GREEN_SOFT = "#0C2A22"
AMBER = "#F59E0B"
AMBER_SOFT = "#2A1F0A"
SLATE = "#94A3B8"
FONT = "Inter, 'Noto Sans CJK SC', 'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def text(x, y, s, size=13, fill=INK, anchor="start", weight="400", extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
        f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {extra}>'
        f"{esc(s)}</text>"
    )


def wrap(name: str, w: int, h: int, title: str, inner: str) -> None:
    svg = (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{esc(title)}">\n'
        f'<rect width="{w}" height="{h}" fill="{BG}"/>\n'
        f'<rect x="10" y="10" width="{w - 20}" height="{h - 20}" rx="10" '
        f'fill="{CARD}" stroke="{LINE}"/>\n'
        f'<rect x="10" y="10" width="{w - 20}" height="1" rx="0" fill="#38BDF8" fill-opacity="0.18"/>\n'
        f"{inner}\n</svg>\n"
    )
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(svg, encoding="utf-8")


def rect(x, y, w, h, fill, stroke=None, rx=0, opacity=1, extra=""):
    st = f' stroke="{stroke}"' if stroke else ""
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="{fill}"{st} fill-opacity="{opacity}" {extra}/>'
    )


def line(x1, y1, x2, y2, stroke=INK, width=1.5, dash=None, cap="butt"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
        f'stroke-width="{width}" stroke-linecap="{cap}"{d}/>'
    )


def path(d, stroke=INK, width=1.8, fill="none", dash=None):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
        f'stroke-linejoin="round" stroke-linecap="round"{extra}/>'
    )


def circle(x, y, r, fill=BLUE, stroke=None):
    st = f' stroke="{stroke}"' if stroke else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{st}/>'


# --- geometry helpers -------------------------------------------------

def ymap(price, pmin, pmax, top, bot):
    return top + (pmax - price) / (pmax - pmin) * (bot - top)


def candle(cx, width, o, h, l, c, pmin, pmax, top, bot):
    up = c >= o
    color = GREEN if up else RED
    y_h = ymap(h, pmin, pmax, top, bot)
    y_l = ymap(l, pmin, pmax, top, bot)
    y_o = ymap(o, pmin, pmax, top, bot)
    y_c = ymap(c, pmin, pmax, top, bot)
    body_top = min(y_o, y_c)
    body_h = max(abs(y_c - y_o), 3)
    parts = [
        line(cx, y_h, cx, y_l, color, 1.6, cap="round"),
        rect(cx - width / 2, body_top, width, body_h, color, rx=1),
    ]
    return "\n".join(parts)


def polyline(points, stroke=INK, width=2):
    pts = " ".join(f"{x},{y}" for x, y in points)
    return (
        f'<polyline points="{pts}" fill="none" stroke="{stroke}" '
        f'stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def book_panel(x, y, w, h, title, asks, bids, last=None, note=None, eat=None):
    """asks/bids: list of (price, qty) asks low-to-high already? We'll pass high-to-low for display."""
    mid_y = y + 36 + (h - 70) / 2
    parts = [
        rect(x, y, w, h, CARD, LINE, rx=8),
        text(x + 14, y + 24, title, 14, INK, weight="600"),
    ]
    row_h = 22
    # asks displayed top (highest) to bottom (lowest = 卖一)
    ay = mid_y - 10 - row_h * len(asks)
    max_qty = max([q for _, q in asks + bids] + [1])
    bar_max = w * 0.42
    for i, (price, qty) in enumerate(asks):
        yy = ay + i * row_h
        bw = bar_max * qty / max_qty
        bx = x + w - 16 - bw
        parts.append(rect(bx, yy, bw, 16, RED_SOFT, rx=2))
        parts.append(text(x + 16, yy + 13, f"{price:.2f}", 12, RED, weight="600"))
        parts.append(text(x + w - 16, yy + 13, f"{qty} 手", 11, MUTED, "end"))
    # spread gap
    parts.append(text(x + w / 2, mid_y + 4, "价差", 11, MUTED, "middle"))
    if last is not None:
        parts.append(text(x + w / 2, mid_y - 12, f"最新价 {last}", 11, INK, "middle", "600"))
    by = mid_y + 14
    for i, (price, qty) in enumerate(bids):
        yy = by + i * row_h
        bw = bar_max * qty / max_qty
        parts.append(rect(x + 16, yy, bw, 16, GREEN_SOFT, rx=2))
        parts.append(text(x + 16, yy + 13, f"{price:.2f}", 12, GREEN, weight="600"))
        parts.append(text(x + w - 16, yy + 13, f"{qty} 手", 11, MUTED, "end"))
    # side labels
    parts.append(text(x + w - 16, y + 24, "卖盘", 11, RED, "end", "600"))
    parts.append(text(x + 16, y + h - 14, "买盘", 11, GREEN, weight="600"))
    if note:
        parts.append(text(x + w / 2, y + h - 14, note, 11, BLUE, "middle", "600"))
    if eat:
        parts.append(text(x + w / 2, y + h - 14, eat, 11, AMBER, "middle", "600"))
    return "\n".join(parts)


# --- figures ----------------------------------------------------------

def fig_c1_concepts_orderbook():
    inner = [
        text(36, 46, "订单簿", 16, INK, weight="600"),
        text(36, 68, "未成交的买卖意愿按价格排队。成交发生后，才会留下最新价。", 13, MUTED),
        book_panel(
            80, 90, 420, 360,
            "",
            asks=[(100.40, 6), (100.30, 5), (100.20, 8)],
            bids=[(100.00, 7), (99.90, 9), (99.80, 6)],
            last="100.10",
        ),
        # annotations on the right
        rect(530, 140, 230, 86, BLUE_SOFT, rx=8),
        text(545, 168, "卖一  100.20", 14, INK, weight="600"),
        text(545, 190, "当前最低的卖出报价", 12, MUTED),
        rect(530, 240, 230, 70, GRID, rx=8),
        text(545, 268, "价差  0.20", 14, INK, weight="600"),
        text(545, 290, "卖一 − 买一", 12, MUTED),
        rect(530, 330, 230, 86, RED_SOFT, rx=8),
        text(545, 358, "买一  100.00", 14, INK, weight="600"),
        text(545, 380, "当前最高的买入报价", 12, MUTED),
        text(530, 440, "最新价只记录上一笔成交，", 12, MUTED),
        text(530, 458, "不等于下一笔的成交价。", 12, MUTED),
    ]
    wrap("c1-concepts-orderbook.svg", 800, 500, "订单簿的基本结构：卖盘、买盘、价差和最新价", "\n".join(inner))


def fig_c1_two_books(name, title, left_note, right_note, aria):
    inner = [
        text(36, 46, title, 16, INK, weight="600"),
        text(36, 68, "同样要市价买入 8 手。看深度，而不是只看最新价。", 13, MUTED),
        book_panel(
            40, 88, 350, 360,
            "厚簿",
            asks=[(100.30, 6), (100.20, 8), (100.10, 10)],
            bids=[(100.00, 10), (99.90, 9), (99.80, 8)],
            last="100.10",
            note=left_note,
        ),
        book_panel(
            410, 88, 350, 360,
            "薄簿",
            asks=[(100.50, 3), (100.30, 3), (100.10, 2)],
            bids=[(99.80, 2), (99.50, 3), (99.20, 2)],
            last="100.10",
            eat=right_note,
        ),
    ]
    wrap(name, 800, 500, aria, "\n".join(inner))


def fig_c1_mistakes_last_price():
    inner = [
        text(36, 46, "不要把最新价当成现在就能成交的价格", 16, INK, weight="600"),
        # ticker
        rect(80, 90, 280, 120, GRID, LINE, rx=8),
        text(220, 130, "最新价", 13, MUTED, "middle"),
        text(220, 175, "100.10", 32, INK, "middle", "700"),
        # book snapshot
        book_panel(
            400, 80, 360, 320,
            "当前买卖盘",
            asks=[(101.20, 4), (101.00, 3), (100.80, 2)],
            bids=[(99.90, 2), (99.70, 3), (99.40, 4)],
            last="100.10",
        ),
        text(80, 250, "市价买入会从卖一起：", 14, INK, weight="600"),
        text(80, 276, "100.80，而不是 100.10。", 14, AMBER, weight="600"),
        text(80, 310, "价差已经拉宽到 0.90。", 13, MUTED),
        text(80, 334, "上一笔成交，不能保证下一笔。", 13, MUTED),
    ]
    wrap("c1-mistakes-last-price.svg", 800, 460,
         "最新价停在 100.10，但卖一已经跳到 100.80", "\n".join(inner))


def fig_c2_long_short():
    # price path 100 -> 110 -> 90
    xs = [80, 200, 360, 500]
    prices = [100, 100, 110, 90]
    top, bot, pmin, pmax = 90, 300, 80, 120
    pts = [(xs[i], ymap(prices[i], pmin, pmax, top, bot)) for i in range(4)]
    inner = [
        text(36, 44, "同一段价格，多空盈亏方向相反", 16, INK, weight="600"),
        polyline(pts, BLUE, 2.4),
        circle(pts[1][0], pts[1][1], 4, BLUE),
        circle(pts[2][0], pts[2][1], 4, GREEN),
        circle(pts[3][0], pts[3][1], 4, RED),
        text(xs[1], pts[1][1] + 22, "100 开仓", 12, MUTED, "middle"),
        text(xs[2], pts[2][1] - 12, "110", 12, GREEN, "middle", "600"),
        text(xs[3], pts[3][1] + 22, "90", 12, RED, "middle", "600"),
        line(60, bot + 10, 520, bot + 10, LINE, 1),
        # tables
        rect(60, 340, 330, 130, GREEN_SOFT, rx=8),
        text(80, 368, "多头", 15, GREEN, weight="700"),
        text(80, 396, "涨到 110：赚（110−100）× 数量", 13, INK),
        text(80, 420, "跌到 90：亏（100−90）× 数量", 13, INK),
        text(80, 448, "盈亏 ≈（平仓价 − 开仓价）× 数量", 12, MUTED),
        rect(410, 340, 330, 130, RED_SOFT, rx=8),
        text(430, 368, "空头", 15, RED, weight="700"),
        text(430, 396, "涨到 110：亏（110−100）× 数量", 13, INK),
        text(430, 420, "跌到 90：赚（100−90）× 数量", 13, INK),
        text(430, 448, "盈亏 ≈（开仓价 − 平仓价）× 数量", 12, MUTED),
    ]
    wrap("c2-concepts-long-short.svg", 800, 500,
         "价格从 100 到 110 再到 90 时多头与空头的盈亏方向", "\n".join(inner))


def ledger_card(x, y, title, rows, total_label, total_value, total_color=INK):
    parts = [rect(x, y, 360, 300, CARD, LINE, rx=8), text(x + 20, y + 36, title, 15, INK, weight="600")]
    yy = y + 70
    for label, value in rows:
        parts.append(text(x + 20, yy, label, 13, MUTED))
        parts.append(text(x + 340, yy, value, 13, INK, "end", "600"))
        parts.append(line(x + 20, yy + 12, x + 340, yy + 12, LINE, 1))
        yy += 36
    parts.append(text(x + 20, yy + 10, total_label, 14, INK, weight="600"))
    parts.append(text(x + 340, yy + 10, total_value, 16, total_color, "end", "700"))
    return "\n".join(parts)


def fig_c2_ledger(name, aria, note):
    inner = [
        text(36, 44, "把一笔多单的账列全", 16, INK, weight="600"),
        text(36, 66, note, 13, MUTED),
        ledger_card(
            60, 90, "线性结算（近似）",
            [
                ("开仓价 / 平仓价", "50,000 → 51,000"),
                ("数量 / 名义价值", "0.20  /  10,000"),
                ("价差盈亏", "+200.00"),
                ("开平手续费（0.05%）", "−10.10"),
                ("资金费（+0.01%，多头付）", "−1.00"),
            ],
            "净结果", "+188.90", GREEN,
        ),
        rect(450, 110, 300, 240, GRID, rx=8),
        text(470, 150, "不要只看", 14, MUTED),
        text(470, 186, "价格涨了 1,000", 18, INK, weight="700"),
        text(470, 230, "5 倍杠杆、保证金约 2,000", 13, MUTED),
        text(470, 254, "费用会改写口袋里的数字", 13, MUTED),
        text(470, 290, "不同平台的费率会有差异，", 12, MUTED),
        text(470, 310, "重点是每一项都要列出来。", 12, MUTED),
    ]
    wrap(name, 800, 430, aria, "\n".join(inner))


def fig_c2_leverage_math():
    inner = [
        text(36, 44, "同一段 10% 的不利波动", 16, INK, weight="600"),
        text(36, 66, "分母如果是保证金，结果会和「价格跌了 10%」完全不同。", 13, MUTED),
        # left bar
        rect(80, 120, 300, 300, GRID, rx=8),
        text(230, 150, "现货 / 无杠杆", 15, INK, "middle", "600"),
        rect(140, 190, 80, 160, BLUE_SOFT, rx=4),
        rect(140, 318, 80, 32, RED_SOFT, rx=4),  # 10% of 160 is 16? 10% of 160=16, so from 334-16...
        # wait 10% of 160 = 16, red should be at bottom 16px. Let me fix: total 160, lose 10% so remaining 144, lost 16 at top? 
        # Visual: full bar = capital, red = loss from top
        # I'll redraw more clearly as two labeled bars
        text(230, 380, "相对本金约亏 10%", 13, MUTED, "middle"),
        # I'll use cleaner bars below instead - skip messy ones
    ]
    # rewrite cleaner
    inner = [
        text(36, 44, "同一段 10% 的不利波动", 16, INK, weight="600"),
        text(36, 68, "讨论盈亏时，一定要说清分母是价格、是这笔保证金，还是整个账户。", 13, MUTED),
        # two big cards
        rect(60, 100, 330, 320, CARD, LINE, rx=8),
        text(80, 140, "无杠杆现货", 16, INK, weight="700"),
        text(80, 170, "投入 10,000，价格跌 10%", 13, MUTED),
        rect(80, 200, 290, 28, BLUE_SOFT, rx=4),
        rect(80, 200, 29, 28, RED, rx=4),
        text(80, 250, "亏损约 1,000", 14, INK, weight="600"),
        text(80, 278, "相对本金 ≈ 10%", 13, MUTED),
        text(80, 314, "没有强平机制", 13, MUTED),
        text(80, 338, "（除非同时在借贷）", 13, MUTED),
        rect(410, 100, 330, 320, CARD, LINE, rx=8),
        text(430, 140, "10 倍杠杆合约", 16, INK, weight="700"),
        text(430, 170, "保证金 1,000，名义 10,000", 13, MUTED),
        rect(430, 200, 290, 28, RED, rx=4),
        text(430, 250, "亏损约 1,000", 14, RED, weight="600"),
        text(430, 278, "相对保证金 ≈ 100%", 13, MUTED),
        text(430, 314, "很可能已经接近或触发强平", 13, AMBER, weight="600"),
        text(430, 350, "还没计入费用和维持保证金。", 12, MUTED),
    ]
    wrap("c2-mistakes-leverage-math.svg", 800, 460,
         "价格下跌 10% 时，无杠杆现货与 10 倍杠杆相对保证金的结果对照", "\n".join(inner))


def fig_c3_ohlc():
    # two big candles with labels
    # yang: o=100, h=120, l=96, c=114  -> green
    # yin: o=114, h=118, l=90, c=94 -> red
    def big_candle(cx, o, h, l, c, pmin, pmax, top, bot, width=36):
        return candle(cx, width, o, h, l, c, pmin, pmax, top, bot)

    top, bot, pmin, pmax = 124, 390, 88, 124
    yh, yl, yo, yc = (
        ymap(120, pmin, pmax, top, bot),
        ymap(96, pmin, pmax, top, bot),
        ymap(100, pmin, pmax, top, bot),
        ymap(114, pmin, pmax, top, bot),
    )
    yh2, yl2, yo2, yc2 = (
        ymap(118, pmin, pmax, top, bot),
        ymap(90, pmin, pmax, top, bot),
        ymap(114, pmin, pmax, top, bot),
        ymap(94, pmin, pmax, top, bot),
    )
    inner = [
        text(36, 44, "一根 K 线的开、高、低、收", 16, INK, weight="600"),
        text(36, 66, "本站统一用绿涨红跌（国际/加密/美股习惯）。不同软件可自定义，读的是开收关系，不是配色本身。", 12, MUTED),
        big_candle(200, 100, 120, 96, 114, pmin, pmax, top, bot),
        big_candle(520, 114, 118, 90, 94, pmin, pmax, top, bot),
        text(200, 430, "阳线：收盘高于开盘", 14, GREEN, "middle", "600"),
        line(230, yh, 270, yh, MUTED, 1),
        text(276, yh + 4, "最高价", 12, MUTED),
        line(230, yc, 270, yc, GREEN, 1),
        text(276, yc + 4, "收盘价", 12, GREEN),
        line(230, yo, 270, yo, MUTED, 1),
        text(276, yo + 4, "开盘价", 12, MUTED),
        line(230, yl, 270, yl, MUTED, 1),
        text(276, yl + 4, "最低价", 12, MUTED),
        text(200, yh - 16, "上影线", 11, MUTED, "middle"),
        line(550, yh2, 590, yh2, MUTED, 1),
        text(596, yh2 + 4, "最高价", 12, MUTED),
        line(550, yo2, 590, yo2, MUTED, 1),
        text(596, yo2 + 4, "开盘价", 12, MUTED),
        line(550, yc2, 590, yc2, RED, 1),
        text(596, yc2 + 4, "收盘价", 12, RED),
        line(550, yl2, 590, yl2, MUTED, 1),
        text(596, yl2 + 4, "最低价", 12, MUTED),
        text(520, 430, "阴线：收盘低于开盘", 14, RED, "middle", "600"),
        text(36, 470, "实体是开盘到收盘；影线是曾到达、但未被收盘停留的高低点。", 12, MUTED),
    ]
    wrap("c3-concepts-ohlc.svg", 800, 510,
         "阳线和阴线的开高低收解剖图，本站采用绿涨红跌", "\n".join(inner))


def fig_c3_timeframes():
    # three panels: daily uptrend, 4h pullback, 15m pullback detail
    def panel(x, title, candles, pmin, pmax, caption):
        parts = [rect(x, 80, 230, 300, CARD, LINE, rx=8), text(x + 115, 106, title, 14, INK, "middle", "600")]
        top, bot, width = 130, 330, 12
        for i, (o, h, l, c) in enumerate(candles):
            cx = x + 28 + i * 18
            parts.append(candle(cx, width, o, h, l, c, pmin, pmax, top, bot))
        parts.append(text(x + 115, 360, caption, 11, MUTED, "middle"))
        return "\n".join(parts)

    daily = [
        (10, 14, 9, 13), (13, 16, 12, 15), (15, 17, 13, 14),
        (14, 20, 13.5, 19), (19, 22, 18, 21), (21, 24, 19, 23),
        (23, 25, 21, 22), (22, 28, 21.5, 27), (27, 30, 26, 29),
        (29, 31, 27, 30),
    ]
    h4 = [
        (28, 30, 27, 29), (29, 31, 28, 30), (30, 31, 26, 27),
        (27, 28, 24, 25), (25, 26, 22, 23), (23, 24, 21, 22),
        (22, 25, 21.5, 24), (24, 26, 23, 25), (25, 26.5, 24, 26),
        (26, 27, 25, 25.5),
    ]
    m15 = [
        (22, 23, 21.6, 22.2), (22.2, 22.5, 21.4, 21.6), (21.6, 22, 20.8, 21),
        (21, 21.4, 20.5, 20.7), (20.7, 21.8, 20.6, 21.6), (21.6, 22.4, 21.3, 22.2),
        (22.2, 23, 21.8, 22.8), (22.8, 23.2, 22.2, 22.5), (22.5, 23.4, 22.4, 23.2),
        (23.2, 23.6, 22.8, 23.4),
    ]
    inner = [
        text(36, 44, "同一段行情，三个切片", 16, INK, weight="600"),
        text(36, 66, "大周期回答环境，小周期只回答更细的位置。形状不同，并不互相否定。", 13, MUTED),
        panel(40, "日线：环境", daily, 8, 32, "上升结构仍在"),
        panel(285, "4 小时：回撤", h4, 20, 32, "大涨之后的回撤"),
        panel(530, "15 分钟：位置", m15, 20.2, 24, "回撤里更细的结构"),
        text(400, 410, "不要用 15 分钟上的一次反弹，直接改写日线的环境判断。", 13, MUTED, "middle"),
    ]
    wrap("c3-chart-timeframes.svg", 800, 440,
         "同一段价格路径分别画在日线、4 小时和 15 分钟上", "\n".join(inner))


def fig_c3_hammer(name, aria, title):
    # downtrend then hammer then continue down
    candles = [
        (80, 84, 74, 76), (76, 78, 68, 70), (70, 72, 62, 64),
        (64, 66, 58, 60), (60, 62, 48, 58),  # hammer: long lower wick, close near high of range, still down body small at top
        (58, 60, 52, 54), (54, 56, 46, 48), (48, 50, 40, 42),
    ]
    # fix hammer: o=56, h=58, l=44, c=57  yang-ish small body at top with long lower wick
    candles[4] = (56, 58, 42, 57)
    top, bot, pmin, pmax = 90, 340, 36, 88
    parts = [
        text(36, 44, title, 16, INK, weight="600"),
        text(36, 66, "长下影只说明这里曾有一次下探后的回拉，不等于趋势已经结束。", 13, MUTED),
    ]
    for i, (o, h, l, c) in enumerate(candles):
        cx = 80 + i * 80
        parts.append(candle(cx, 22, o, h, l, c, pmin, pmax, top, bot))
    # annotate hammer
    hx = 80 + 4 * 80
    parts += [
        rect(hx - 40, 70, 80, 22, AMBER_SOFT, rx=4),
        text(hx, 86, "锤头", 12, AMBER, "middle", "600"),
        text(hx, 365, "出现在下跌中", 12, MUTED, "middle"),
        text(400, 410, "随后继续创新低。单根形态不能单独作为买入信号。", 13, MUTED, "middle"),
    ]
    wrap(name, 800, 440, aria, "\n".join(parts))




def sparkline(points, color=BLUE, width=2):
    return polyline(points, color, width)


def fig_c4_environments():
    def panel(x, title, pts, labels):
        parts = [rect(x, 80, 230, 300, CARD, LINE, rx=8), text(x + 115, 108, title, 14, INK, "middle", "600")]
        # map pts in 0-100 price-like y
        mapped = [(x + 24 + px, 130 + (100 - py) * 2.0) for px, py in pts]
        parts.append(polyline(mapped, BLUE, 2.2))
        for (px, py), lab in zip(pts, labels):
            xx, yy = x + 24 + px, 130 + (100 - py) * 2.0
            parts.append(circle(xx, yy, 3.5, BLUE))
            parts.append(text(xx, yy - 8, lab, 10, MUTED, "middle"))
        return "\n".join(parts)

    up = [(0, 20), (40, 45), (70, 35), (110, 62), (140, 52), (180, 80)]
    down = [(0, 80), (40, 58), (70, 68), (110, 40), (140, 50), (180, 22)]
    rng = [(0, 40), (30, 72), (60, 38), (95, 70), (130, 42), (180, 68)]
    inner = [
        text(36, 44, "三种基本环境", 16, INK, weight="600"),
        text(36, 66, "先看高低点是否在推进，再决定现在更像趋势还是震荡。", 13, MUTED),
        panel(40, "上升趋势", up, ["HL", "HH", "HL", "HH", "HL", "HH"]),
        panel(285, "下降趋势", down, ["LH", "LL", "LH", "LL", "LH", "LL"]),
        panel(530, "震荡区间", rng, ["", "高区", "", "高区", "", "高区"]),
        text(400, 410, "上升：更高的高点和更高的低点。下降相反。震荡：在相近的高区和低区来回。", 12, MUTED, "middle"),
    ]
    wrap("c4-concepts-environments.svg", 800, 440,
         "上升趋势、下降趋势和震荡区间三种环境对照", "\n".join(inner))


def fig_c4_structure_break():
    # rise with HH HL then break below last HL
    pts_price = [30, 55, 42, 70, 52, 82, 60, 48, 36]
    # indices: 1 HH, 2 HL, 3 HH, 4 HL, 5 HH, then break 7-8 below 52
    xs = [70 + i * 80 for i in range(len(pts_price))]
    top, bot, pmin, pmax = 90, 330, 20, 90
    pts = [(xs[i], ymap(pts_price[i], pmin, pmax, top, bot)) for i in range(len(xs))]
    labels = ["", "HH", "HL", "HH", "HL", "HH", "", "跌破 HL", ""]
    y_hl = ymap(52, pmin, pmax, top, bot)
    inner = [
        text(36, 44, "结构延续，然后被破坏", 16, INK, weight="600"),
        text(36, 66, "上升结构靠更高的高点和更高的低点维持。跌破最近的重要低点，是结构被破坏的信号。", 13, MUTED),
        polyline(pts[:6], BLUE, 2.3),
        polyline(pts[5:], AMBER, 2.3),
        line(70, y_hl, 740, y_hl, SLATE, 1, "4 4"),
        text(740, y_hl - 8, "前低（HL）", 12, MUTED, "end"),
    ]
    for (x, y), lab in zip(pts, labels):
        inner.append(circle(x, y, 3.5, BLUE if lab in {"HH", "HL", ""} else AMBER))
        if lab:
            inner.append(text(x, y - 12, lab, 11, AMBER if "跌破" in lab else MUTED, "middle", "600"))
    inner.append(text(400, 380, "破坏意味着原来的推进关系可能不再成立。要改口成反转，还需要新的反向结构。", 12, MUTED, "middle"))
    wrap("c4-chart-structure-break.svg", 800, 420,
         "上升结构标注 HH、HL 后跌破最近更高低点", "\n".join(inner))


def fig_c4_forced_trend():
    # range with wrong labels
    pts = [(0, 40), (35, 75), (70, 38), (110, 72), (150, 42), (190, 74), (230, 40)]
    x0, y0 = 80, 90
    mapped = [(x0 + px * 2.4, y0 + (90 - py) * 2.6) for px, py in pts]
    inner = [
        text(36, 44, "在箱体里硬标趋势", 16, INK, weight="600"),
        text(36, 66, "点可以连线，但不等于出现了可交易的趋势环境。", 13, MUTED),
        rect(70, 120, 200, 16, RED_SOFT, rx=2, opacity=0.9),
        text(280, 132, "高区", 12, RED, weight="600"),
        rect(70, 300, 200, 16, BLUE_SOFT, rx=2),
        text(280, 312, "低区", 12, BLUE, weight="600"),
        # actually draw zones full width
        rect(70, 118, 660, 28, RED_SOFT, rx=2, opacity=0.7),
        rect(70, 300, 660, 28, BLUE_SOFT, rx=2, opacity=0.7),
        polyline(mapped, INK, 2.2),
    ]
    wrong = ["", "「更高高点」?", "", "「更高高点」?", "", "「更高高点」?", ""]
    for (x, y), lab in zip(mapped, wrong):
        inner.append(circle(x, y, 3.5, AMBER if lab else INK))
        if lab:
            inner.append(text(x, y - 12, lab, 11, AMBER, "middle"))
    inner += [
        text(70, 148, "高区", 12, RED, weight="600"),
        text(70, 294, "低区", 12, BLUE, weight="600"),
        text(400, 380, "高低点只是在一段区间里重复，并没有真正推进。", 13, MUTED, "middle"),
    ]
    wrap("c4-mistakes-forced-trend.svg", 800, 420,
         "震荡区间里被误标为上升趋势", "\n".join(inner))


def fig_c4_practice_env():
    pts = [(0, 42), (40, 74), (75, 40), (120, 70), (155, 44), (200, 72), (240, 46)]
    mapped = [(70 + px * 2.6, 110 + (90 - py) * 2.7) for px, py in pts]
    labs = ["", "H", "L", "H", "L", "H", "L"]
    inner = [
        text(36, 44, "读摆动点，再选择环境", 16, INK, weight="600"),
        text(36, 66, "先看已标出的高低点是在推进，还是在一段范围里重复。", 13, MUTED),
        rect(60, 100, 680, 36, RED_SOFT, rx=4, opacity=0.7),
        rect(60, 300, 680, 36, BLUE_SOFT, rx=4, opacity=0.7),
        polyline(mapped, INK, 2.3),
    ]
    for (x, y), lab in zip(mapped, labs):
        inner.append(circle(x, y, 4, BLUE))
        if lab:
            inner.append(text(x, y - 12, lab, 12, INK, "middle", "600"))
    inner.append(text(400, 390, "高点相近，低点也相近，没有清晰的更高高点或更低低点序列。", 13, MUTED, "middle"))
    wrap("c4-practice-environment.svg", 800, 430,
         "价格在相近的高区和低区之间来回，摆动点已标出", "\n".join(inner))


def fig_c5_zone():
    # left: thin line rarely touched; right: zone covering reactions
    def path_pts(x0):
        raw = [(0, 50), (30, 80), (50, 54), (80, 82), (110, 48), (140, 70), (170, 52), (200, 78)]
        return [(x0 + px * 1.15, 120 + (90 - py) * 2.5) for px, py in raw]

    left = path_pts(50)
    right = path_pts(430)
    yline = 120 + (90 - 52) * 2.5
    inner = [
        line(50, yline, 300, yline, AMBER, 1.5),
        text(36, 44, "位置是区域，不是一根线", 16, INK, weight="600"),
        text(36, 66, "相近的反应点应看成一条带子，而不是对准某一根影线的尖端。", 13, MUTED),
        text(180, 100, "画成细线", 14, INK, "middle", "600"),
        text(560, 100, "画成区域", 14, INK, "middle", "600"),
        polyline(left, INK, 2),
        text(175, 380, "很少「完美碰到」", 12, MUTED, "middle"),
        # right zone
        rect(430, yline - 22, 290, 44, BLUE_SOFT, rx=2, opacity=0.85),
        polyline(right, INK, 2),
        text(575, 380, "几次反应都落在带子里", 12, BLUE, "middle", "600"),
    ]
    wrap("c5-concepts-zone.svg", 800, 420,
         "细线几乎没有一根精确碰上，而有宽度的区域多次被触及", "\n".join(inner))


def fig_c5_break_retest():
    # three mini panels: accepted break, false break, retest
    def panel(x, title, pts, zone_y, note):
        parts = [rect(x, 80, 230, 300, CARD, LINE, rx=8), text(x + 115, 106, title, 13, INK, "middle", "600")]
        parts.append(rect(x + 16, zone_y, 198, 36, BLUE_SOFT, rx=2, opacity=0.8))
        mapped = [(x + 20 + px, py) for px, py in pts]
        parts.append(polyline(mapped, INK, 2))
        parts.append(text(x + 115, 360, note, 11, MUTED, "middle"))
        return "\n".join(parts)

    # y: smaller is higher on screen. zone around 230
    zb = 210
    accepted = [(0, 250), (40, 220), (70, 240), (110, 180), (150, 170), (190, 150)]
    falseb = [(0, 250), (40, 220), (80, 200), (110, 175), (130, 230), (190, 250)]
    retest = [(0, 250), (50, 180), (90, 170), (130, 205), (170, 200), (200, 150)]
    inner = [
        text(36, 44, "同一个区域上的三种情形", 16, INK, weight="600"),
        text(36, 66, "先给眼前这一段命名：有效离开、假突破，还是突破后的回踩。", 13, MUTED),
        panel(40, "有效突破", accepted, zb, "在外侧停留并继续走"),
        panel(285, "假突破", falseb, zb, "穿过后又回到内侧"),
        panel(530, "回踩检验", retest, zb, "外侧站稳，回到边缘再检验"),
    ]
    wrap("c5-chart-break-retest.svg", 800, 420,
         "有效突破、假突破和回踩三种情形对照", "\n".join(inner))


def fig_c5_too_many_lines():
    raw = [(0, 40), (25, 70), (45, 35), (70, 78), (95, 42), (120, 66), (145, 38), (175, 80), (200, 50), (230, 72), (255, 44)]
    mapped = [(50 + px * 2.7, 90 + (90 - py) * 2.8) for px, py in raw]
    ys = [90 + (90 - y) * 2.8 for y in [35, 40, 42, 44, 50, 66, 70, 72, 78, 80]]
    inner = [
        text(36, 44, "满图都是线，决策就会失去焦点", 16, INK, weight="600"),
        text(36, 66, "价格无论走到哪里都能碰到一条线，事后总能找到「理由」。", 13, MUTED),
        polyline(mapped, INK, 2),
    ]
    colors = [SLATE, AMBER, BLUE, GREEN, RED, SLATE, AMBER, BLUE, MUTED, INK]
    for y, c in zip(ys, colors):
        inner.append(line(40, y, 760, y, c, 1, "2 3"))
    inner.append(text(400, 400, "只留下少数与当前环境相关的区域，其余的线要舍得擦掉。", 13, MUTED, "middle"))
    wrap("c5-mistakes-too-many-lines.svg", 800, 430,
         "一张被十几根水平线画满的图", "\n".join(inner))


def fig_c5_practice_retest():
    raw = [(0, 36), (30, 58), (55, 40), (90, 70), (120, 78), (150, 62), (180, 64), (220, 86)]
    mapped = [(70 + px * 2.8, 90 + (100 - py) * 2.7) for px, py in raw]
    # zone around former resistance ~58-64 in price, y = 90+(100-62)*2.7
    zy = 90 + (100 - 64) * 2.7
    inner = [
        text(36, 44, "突破之后的回踩", 16, INK, weight="600"),
        text(36, 66, "先看价格是否在区域外侧被接受，再看回抽时发生了什么。", 13, MUTED),
        rect(60, zy - 18, 680, 40, RED_SOFT, rx=3, opacity=0.85),
        text(70, zy - 24, "原阻力区", 12, RED, weight="600"),
        polyline(mapped, INK, 2.3),
        # labels
        text(mapped[3][0], mapped[3][1] - 14, "离开并在外侧停留", 12, BLUE, "middle", "600"),
        text(mapped[5][0], mapped[5][1] + 24, "回踩上沿", 12, AMBER, "middle", "600"),
        text(mapped[7][0], mapped[7][1] - 14, "再次向上", 12, GREEN, "middle", "600"),
        text(400, 400, "这是回踩的典型样子，不是「因为有影线所以是假突破」。", 13, MUTED, "middle"),
    ]
    wrap("c5-practice-retest.svg", 800, 430,
         "价格向上突破阻力区域并在上方停留，随后回踩上沿再向上", "\n".join(inner))


def volume_bars(x, y, w, h, values, colors=None):
    parts = []
    n = len(values)
    maxv = max(values)
    bw = w / n * 0.7
    gap = w / n
    for i, v in enumerate(values):
        bh = v / maxv * h
        bx = x + i * gap + (gap - bw) / 2
        fill = colors[i] if colors else SLATE
        parts.append(rect(bx, y + h - bh, bw, bh, fill, rx=1))
    return "\n".join(parts)


def fig_c6_volume_basics():
    # price up then pullback, volume high then low
    prices = [30, 38, 50, 62, 70, 60, 52, 58, 64]
    vols = [20, 28, 40, 52, 60, 22, 18, 24, 30]
    xs = [80 + i * 75 for i in range(len(prices))]
    top, bot = 80, 260
    pts = [(xs[i], ymap(prices[i], 20, 80, top, bot)) for i in range(len(xs))]
    colors = [GREEN, GREEN, GREEN, GREEN, GREEN, SLATE, SLATE, SLATE, SLATE]
    inner = [
        text(36, 44, "量价对照：看这一段热不热", 16, INK, weight="600"),
        text(36, 66, "量随推进放大，回撤时缩小，只是描述参与程度，不是下一根的预测。", 13, MUTED),
        polyline(pts, INK, 2.2),
        text(xs[3], pts[3][1] - 14, "放量推进", 12, GREEN, "middle", "600"),
        text(xs[6], pts[6][1] + 22, "缩量回撤", 12, MUTED, "middle", "600"),
        volume_bars(70, 300, 680, 90, vols, colors),
        text(36, 410, "成交量", 12, MUTED),
    ]
    wrap("c6-concepts-volume.svg", 800, 440,
         "价格走势下方配成交量柱，标注放量推进和缩量回撤", "\n".join(inner))


def fig_c6_oi_scenarios():
    def mini(x, title, price, oi, note):
        parts = [rect(x, 80, 175, 280, CARD, LINE, rx=8), text(x + 87, 106, title, 13, INK, "middle", "600")]
        xs = [x + 24, x + 60, x + 96, x + 150]
        ppts = [(xs[i], 130 + (10 - price[i]) * 10) for i in range(4)]
        ipts = [(xs[i], 250 + (10 - oi[i]) * 8) for i in range(4)]
        parts.append(polyline(ppts, INK, 2))
        parts.append(polyline(ipts, BLUE, 1.8))
        parts.append(text(x + 28, 128, "价格", 10, INK))
        parts.append(text(x + 28, 248, "持仓", 10, BLUE))
        parts.append(text(x + 87, 340, note, 11, MUTED, "middle"))
        return "\n".join(parts)

    inner = [
        text(36, 44, "价格与持仓量的四种常见搭配", 16, INK, weight="600"),
        text(36, 66, "持仓增减说明仓位在打开还是关闭。没有价格方向，持仓量几乎没有可交易的含义。", 13, MUTED),
        mini(30, "价升 · 持仓升", [3, 5, 7, 9], [3, 5, 7, 9], "新开仓参与"),
        mini(218, "价升 · 持仓降", [3, 5, 7, 9], [9, 7, 5, 3], "更像平仓推动"),
        mini(406, "价跌 · 持仓升", [9, 7, 5, 3], [3, 5, 7, 9], "新开仓参与"),
        mini(594, "价跌 · 持仓降", [9, 7, 5, 3], [9, 7, 5, 3], "更像平仓离开"),
        text(400, 390, "每张合约都是一多对一空。持仓量增加，并不等于「多头更强」。", 12, MUTED, "middle"),
    ]
    wrap("c6-concepts-oi.svg", 800, 420,
         "价格与持仓量四种常见搭配示意", "\n".join(inner))


def fig_c6_episodes():
    prices = [30, 40, 55, 68, 62, 70, 72, 71, 58]
    vols = [22, 36, 50, 64, 24, 20, 16, 14, 58]
    xs = [80 + i * 75 for i in range(len(prices))]
    top, bot = 80, 250
    pts = [(xs[i], ymap(prices[i], 25, 80, top, bot)) for i in range(len(xs))]
    colors = [GREEN if v >= 36 and i < 4 else (AMBER if i == 8 else SLATE) for i, v in enumerate(vols)]
    yhigh = ymap(72, 25, 80, top, bot)
    inner = [
        text(36, 44, "按时间读量价：线索可以失效", 16, INK, weight="600"),
        text(36, 66, "前半段放量推进、缩量回撤；靠近前高时量萎缩，随后放量离开。", 13, MUTED),
        polyline(pts, INK, 2.2),
        line(70, yhigh, 740, yhigh, SLATE, 1, "4 4"),
        text(740, yhigh - 8, "前高", 12, MUTED, "end"),
        line(xs[5], 80, xs[5], 250, AMBER, 1, "3 3"),
        text(xs[6], 100, "靠近前高，量缩小", 12, AMBER, "middle", "600"),
        volume_bars(70, 280, 680, 90, vols, colors),
        text(36, 390, "成交量", 12, MUTED),
        text(xs[8], 390, "放量离开", 12, AMBER, "middle", "600"),
    ]
    wrap("c6-chart-episodes.svg", 800, 420,
         "先放量推进、缩量回撤，随后在前高附近缩量再放量离开", "\n".join(inner))


def fig_c6_oi_chart():
    def panel(x, title, price, oi, note):
        parts = [rect(x, 80, 350, 300, CARD, LINE, rx=8), text(x + 175, 108, title, 14, INK, "middle", "600")]
        xs = [x + 40 + i * 70 for i in range(len(price))]
        ppts = [(xs[i], 130 + (10 - price[i]) * 12) for i in range(len(price))]
        ipts = [(xs[i], 250 + (10 - oi[i]) * 8) for i in range(len(oi))]
        parts.append(polyline(ppts, INK, 2.2))
        parts.append(polyline(ipts, BLUE, 2))
        parts.append(text(x + 44, 128, "价格", 11, INK))
        parts.append(text(x + 44, 248, "持仓量", 11, BLUE))
        parts.append(text(x + 175, 360, note, 12, MUTED, "middle"))
        return "\n".join(parts)

    inner = [
        text(36, 44, "同是上涨，持仓量可以讲出两种故事", 16, INK, weight="600"),
        text(36, 66, "两种都能走出涨势。解释不同，结果也不确定。", 13, MUTED),
        panel(40, "价格与持仓同升", [3, 5, 7, 8, 9], [3, 5, 6, 8, 9], "更像新开仓推动"),
        panel(410, "价格升、持仓降", [3, 5, 7, 8, 9], [9, 8, 6, 4, 3], "更像平仓（如空头回补）推动"),
    ]
    wrap("c6-chart-oi.svg", 800, 420,
         "左侧价格与持仓量同升，右侧价格上升而持仓量下降", "\n".join(inner))


def fig_c6_volume_signal():
    prices = [40, 48, 55, 70, 66, 58, 50, 44]
    vols = [20, 24, 22, 90, 30, 28, 32, 26]
    xs = [80 + i * 80 for i in range(len(prices))]
    pts = [(xs[i], ymap(prices[i], 30, 80, 80, 250)) for i in range(len(xs))]
    colors = [AMBER if i == 3 else SLATE for i in range(len(vols))]
    inner = [
        text(36, 44, "单独的放量不是买入指令", 16, INK, weight="600"),
        text(36, 66, "这一根量柱特别高，只说明这一段成交很多，不规定下一步往哪走。", 13, MUTED),
        polyline(pts, INK, 2.2),
        text(xs[3], pts[3][1] - 16, "放量", 12, AMBER, "middle", "600"),
        text(xs[7], pts[7][1] + 22, "并没有按「放量就买」走", 12, MUTED, "middle"),
        volume_bars(70, 290, 680, 90, vols, colors),
    ]
    wrap("c6-mistakes-volume-signal.svg", 800, 420,
         "异常高的成交量柱被当成买入信号后价格并未按此走", "\n".join(inner))


def fig_c6_practice_volume():
    prices = [36, 48, 62, 70, 66, 72, 74, 73]
    vols = [30, 44, 58, 64, 28, 18, 14, 12]
    xs = [80 + i * 80 for i in range(len(prices))]
    top, bot = 80, 250
    pts = [(xs[i], ymap(prices[i], 30, 80, top, bot)) for i in range(len(xs))]
    yhigh = ymap(74, 30, 80, top, bot)
    inner = [
        text(36, 44, "靠近前高时，先对照成交量", 16, INK, weight="600"),
        text(36, 66, "价格靠近前高，但量明显缩小，不能把「靠近」直接当成强突破。", 13, MUTED),
        polyline(pts, INK, 2.2),
        line(70, yhigh, 740, yhigh, SLATE, 1, "4 4"),
        text(740, yhigh - 8, "前高", 12, MUTED, "end"),
        line(xs[4], 70, xs[4], 260, AMBER, 1, "3 3"),
        text(xs[6], 100, "量缩小", 12, AMBER, "middle", "600"),
        volume_bars(70, 290, 680, 90, vols, [GREEN if i < 4 else SLATE for i in range(8)]),
    ]
    wrap("c6-practice-volume.svg", 800, 420,
         "价格靠近前高时成交量明显缩小", "\n".join(inner))


def ma_from(closes, n=5):
    out = []
    for i in range(len(closes)):
        sl = closes[max(0, i - n + 1): i + 1]
        out.append(sum(sl) / len(sl))
    return out


def fig_c7_lag():
    prices = [30, 38, 48, 58, 66, 70, 64, 52, 40, 32]
    ma = ma_from(prices, 4)
    xs = [70 + i * 68 for i in range(len(prices))]
    top, bot, pmin, pmax = 90, 340, 20, 80
    ppts = [(xs[i], ymap(prices[i], pmin, pmax, top, bot)) for i in range(len(xs))]
    mpts = [(xs[i], ymap(ma[i], pmin, pmax, top, bot)) for i in range(len(xs))]
    inner = [
        text(36, 44, "价格先转，均线后转", 16, INK, weight="600"),
        text(36, 66, "均线是过去若干根收盘的平均，转折处必然会慢半拍。", 13, MUTED),
        polyline(ppts, INK, 2.3),
        polyline(mpts, BLUE, 2),
        text(xs[-1] + 8, ppts[-1][1] + 4, "价格", 12, INK),
        text(xs[-1] + 8, mpts[-1][1] + 4, "均线", 12, BLUE),
        text(xs[5], ppts[5][1] - 16, "价格开始回落", 12, AMBER, "middle", "600"),
        text(xs[7], mpts[7][1] - 16, "均线稍后才拐头", 12, BLUE, "middle", "600"),
    ]
    wrap("c7-concepts-lag.svg", 800, 400,
         "价格已经转头向下，均线仍保持向上并在之后才拐头", "\n".join(inner))


def fig_c7_rsi():
    prices = [40, 50, 62, 74, 80, 86, 90, 92, 88]
    # rsi stays high
    rsi = [55, 62, 70, 76, 78, 80, 81, 82, 74]
    xs = [70 + i * 75 for i in range(len(prices))]
    ppts = [(xs[i], ymap(prices[i], 30, 100, 80, 230)) for i in range(len(xs))]
    rpts = [(xs[i], ymap(rsi[i], 0, 100, 270, 390)) for i in range(len(xs))]
    inner = [
        text(36, 44, "超买不是必须卖出", 16, INK, weight="600"),
        text(36, 66, "趋势里，RSI 可以在高位停留很久，价格照样继续走。背离也不是立即反转的指令。", 13, MUTED),
        polyline(ppts, INK, 2.2),
        text(740, ppts[-1][1] + 4, "价格", 12, INK, "end"),
        # rsi panel
        rect(60, 260, 700, 140, GRID, rx=6),
        line(70, ymap(70, 0, 100, 270, 390), 740, ymap(70, 0, 100, 270, 390), AMBER, 1, "3 3"),
        text(70, ymap(70, 0, 100, 270, 390) - 6, "传统「超买」区", 11, AMBER),
        polyline(rpts, BLUE, 2),
        text(70, 280, "RSI", 12, BLUE, weight="600"),
    ]
    wrap("c7-concepts-rsi.svg", 800, 430,
         "RSI 在趋势中可以长时间停留在高位", "\n".join(inner))


def fig_c7_ma_lag_turn():
    prices = [36, 48, 60, 70, 66, 58, 46, 40, 34]
    ma = ma_from(prices, 4)
    xs = [70 + i * 75 for i in range(len(prices))]
    top, bot, pmin, pmax = 90, 300, 25, 80
    ppts = [(xs[i], ymap(prices[i], pmin, pmax, top, bot)) for i in range(len(xs))]
    mpts = [(xs[i], ymap(ma[i], pmin, pmax, top, bot)) for i in range(len(xs))]
    y_hl = ymap(58, pmin, pmax, top, bot)
    inner = [
        text(36, 44, "结构先变化，均线交叉来得更晚", 16, INK, weight="600"),
        text(36, 66, "把交叉当作第一信号，进场往往会晚于结构已经给出的变化。", 13, MUTED),
        line(70, y_hl, 740, y_hl, SLATE, 1, "4 4"),
        text(740, y_hl - 8, "前低", 12, MUTED, "end"),
        polyline(ppts, INK, 2.3),
        polyline(mpts, BLUE, 2),
        text(xs[5], ppts[5][1] + 24, "结构破坏", 12, AMBER, "middle", "600"),
        text(xs[7], mpts[7][1] - 16, "交叉更晚", 12, BLUE, "middle", "600"),
    ]
    wrap("c7-chart-ma-lag.svg", 800, 360,
         "结构先破坏，均线交叉后出现", "\n".join(inner))


def fig_c7_atr_stop():
    # price with swing low, stop below, ATR bracket
    raw = [60, 72, 66, 80, 70, 64]
    xs = [90 + i * 80 for i in range(len(raw))]
    top, bot, pmin, pmax = 90, 280, 40, 90
    pts = [(xs[i], ymap(raw[i], pmin, pmax, top, bot)) for i in range(len(xs))]
    entry = (xs[-1] + 40, ymap(66, pmin, pmax, top, bot))
    stop = ymap(52, pmin, pmax, top, bot)
    atr = 18
    y_hl = ymap(64, pmin, pmax, top, bot)
    y1 = ymap(66 + 9, pmin, pmax, top, bot)
    y2 = ymap(66 - 9, pmin, pmax, top, bot)
    inner = [
        text(36, 44, "止损先看结构失效，再用 ATR 量距离", 16, INK, weight="600"),
        text(36, 66, "ATR 告诉你最近通常会晃多远，不预测方向，也不能把止损随意收近。", 13, MUTED),
        polyline(pts, INK, 2.2),
        circle(pts[-1][0], pts[-1][1], 5, BLUE),
        text(pts[-1][0] + 14, pts[-1][1] + 4, "入场", 12, BLUE, weight="600"),
        line(70, y_hl, 500, y_hl, SLATE, 1, "4 4"),
        text(70, y_hl - 8, "前低", 12, MUTED),
        line(70, stop, 500, stop, RED, 1.8),
        text(70, stop + 16, "止损（失效点外侧）", 12, RED, weight="600"),
        line(620, y1, 620, y2, BLUE, 2),
        line(612, y1, 628, y1, BLUE, 2),
        line(612, y2, 628, y2, BLUE, 2),
        text(640, (y1 + y2) / 2 + 4, "当前 ATR", 13, BLUE, weight="600"),
        text(640, (y1 + y2) / 2 + 24, "用来对照这段距离", 12, MUTED),
    ]
    wrap("c7-chart-atr-stop.svg", 800, 360,
         "在结构失效点外侧放置止损，并用 ATR 标出波动尺度", "\n".join(inner))


def fig_c7_rsi_trap(name, aria, title):
    prices = [80, 70, 62, 58, 50, 48, 40, 36, 28]
    rsi = [40, 32, 28, 26, 24, 30, 22, 20, 18]
    xs = [70 + i * 75 for i in range(len(prices))]
    ppts = [(xs[i], ymap(prices[i], 20, 90, 80, 230)) for i in range(len(xs))]
    rpts = [(xs[i], ymap(rsi[i], 0, 100, 270, 390)) for i in range(len(xs))]
    inner = [
        text(36, 44, title, 16, INK, weight="600"),
        text(36, 66, "下降结构还在时，RSI 进入低位很常见。它描述最近跌得比较快，不是自动买入点。", 13, MUTED),
        polyline(ppts, INK, 2.2),
        rect(60, 260, 700, 140, GRID, rx=6),
        line(70, ymap(30, 0, 100, 270, 390), 740, ymap(30, 0, 100, 270, 390), AMBER, 1, "3 3"),
        text(70, ymap(30, 0, 100, 270, 390) + 16, "传统「超卖」区", 11, AMBER),
        polyline(rpts, BLUE, 2),
        text(70, 280, "RSI", 12, BLUE, weight="600"),
    ]
    wrap(name, 800, 430, aria, "\n".join(inner))


def fig_c8_thesis():
    inner = [
        text(36, 44, "开仓前先写下这三行", 16, INK, weight="600"),
        text(36, 66, "它们必须能被事后核对，而不是「我觉得要涨了」。", 13, MUTED),
        rect(80, 100, 640, 280, CARD, LINE, rx=10),
        text(110, 150, "论点", 13, BLUE, weight="700"),
        text(110, 178, "日线仍是上升结构，价格回落到这块支撑区域，我计划在这里做多。", 15, INK),
        line(110, 200, 680, 200, LINE, 1),
        text(110, 236, "无效条件", 13, AMBER, weight="700"),
        text(110, 264, "若价格收在这块区域下方，上升回踩的假设就不再使用。", 15, INK),
        line(110, 286, 680, 286, LINE, 1),
        text(110, 322, "计划动作", 13, INK, weight="700"),
        text(110, 350, "在区域上沿附近限价买入；止损放在区域外侧；目标看前高。", 15, INK),
    ]
    wrap("c8-concepts-thesis.svg", 800, 420,
         "计划卡片：论点、无效条件、计划动作", "\n".join(inner))


def fig_c8_sizing():
    parts = [
        text(36, 44, "仓位由可亏金额反推", 16, INK, weight="600"),
        text(36, 66, "顺序是：可亏金额 → 止损距离 → 仓位。杠杆是算完之后的结果。", 13, MUTED),
    ]
    boxes = [
        (60, "可亏金额", "账户 10,000 × 1% = 100"),
        (290, "每单位风险", "入场 100 − 止损 95 = 5"),
        (520, "仓位", "100 ÷ 5 = 20 单位"),
    ]
    for x, title, body in boxes:
        parts += [
            rect(x, 110, 210, 150, GRID, rx=8),
            text(x + 105, 155, title, 14, BLUE, "middle", "700"),
            text(x + 105, 200, body, 13, INK, "middle"),
        ]
        if x < 520:
            parts.append(text(x + 220, 190, "→", 22, MUTED, "middle"))
    parts += [
        rect(60, 290, 680, 90, BLUE_SOFT, rx=8),
        text(80, 328, "名义价值 = 20 × 100 = 2,000，大约只用到 0.2 倍账户杠杆。", 14, INK),
        text(80, 356, "若先选 10 倍杠杆，同样的止损就会超过你愿意承担的 100，甚至强平更近。", 13, MUTED),
    ]
    wrap("c8-concepts-sizing.svg", 800, 420,
         "用可亏金额和止损距离反推仓位", "\n".join(parts))


def fig_c8_two_stops():
    def panel(x, title, stop_inside, note, color):
        parts = [rect(x, 80, 350, 320, CARD, LINE, rx=8), text(x + 175, 108, title, 14, INK, "middle", "600")]
        # zone
        parts.append(rect(x + 40, 180, 200, 70, GREEN_SOFT, rx=3, opacity=0.8))
        parts.append(text(x + 50, 200, "支撑区", 11, GREEN, weight="600"))
        # price coming into zone
        pts = [(x + 50, 140), (x + 110, 160), (x + 160, 200), (x + 200, 210)]
        parts.append(polyline(pts, INK, 2))
        parts.append(circle(pts[-1][0], pts[-1][1], 4, BLUE))
        parts.append(text(pts[-1][0] + 10, pts[-1][1] + 4, "入场", 11, BLUE))
        if stop_inside:
            y = 215
        else:
            y = 270
        parts.append(line(x + 40, y, x + 250, y, RED, 1.8))
        parts.append(text(x + 255, y + 4, "止损", 12, RED, weight="600"))
        parts.append(text(x + 175, 370, note, 12, color, "middle"))
        return "\n".join(parts)

    inner = [
        text(36, 44, "同一进场，两种止损放法", 16, INK, weight="600"),
        text(36, 66, "近止损配大仓位，并不等于风险更低。先问这个位置有没有让论点失效。", 13, MUTED),
        panel(40, "止损在失效点外侧", False, "理由清楚，仓位因此更小", BLUE),
        panel(410, "止损收在区域内部", True, "普通波动就可能被扫掉", AMBER),
    ]
    wrap("c8-chart-two-stops.svg", 800, 430,
         "左侧止损在结构失效处，右侧止损过近", "\n".join(inner))


def fig_c8_worked_plan():
    rows = [
        ("账户 / 单笔可亏", "10,000  /  100（1%）"),
        ("入场 / 止损", "100  /  95"),
        ("每单位风险", "5"),
        ("仓位", "100 ÷ 5 = 20"),
        ("目标 / 盈亏比", "110  /  2R"),
    ]
    inner = [
        text(36, 44, "把数字写在同一张计划里", 16, INK, weight="600"),
        text(36, 66, "若目标和止损不匹配，就改计划或放弃，而不是先开起来再说。", 13, MUTED),
        ledger_card(80, 90, "一笔做多计划", rows, "这笔靠什么成立", "赢 2R，亏 1R", BLUE),
        rect(470, 120, 280, 240, GRID, rx=8),
        text(490, 160, "若目标只有 102", 14, INK, weight="600"),
        text(490, 190, "盈亏比只有 0.4R", 18, AMBER, weight="700"),
        text(490, 230, "亏一次要用很多笔", 13, MUTED),
        text(490, 254, "小小的赢得回来。", 13, MUTED),
        text(490, 290, "不是必须很大，但必须知道", 12, MUTED),
        text(490, 310, "数学上靠什么成立。", 12, MUTED),
    ]
    wrap("c8-chart-worked-plan.svg", 800, 430,
         "完整计划数字：账户、风险、入场、止损、仓位、目标、盈亏比", "\n".join(inner))


def fig_c8_leverage_first():
    inner = [
        text(36, 44, "如果强平比止损更近，计划已经失败", 16, INK, weight="600"),
        text(36, 66, "先选高杠杆，再倒推止损能不能放下，结果常常是计划无法按设想执行。", 13, MUTED),
        # price axis schematic
        line(120, 200, 700, 200, LINE, 1.5),
        # entry
        circle(200, 200, 6, BLUE)
        ,
        text(200, 180, "入场 100", 13, BLUE, "middle", "600"),
        # stop
        line(500, 160, 500, 240, RED, 2),
        text(500, 150, "计划止损 95", 13, RED, "middle", "600"),
        # liq before stop
        line(400, 160, 400, 240, AMBER, 2),
        text(400, 270, "强平 ≈ 97", 13, AMBER, "middle", "600"),
        path("M 220 200 L 400 200", AMBER, 2.5),
        text(300, 230, "先被强平", 12, AMBER, "middle", "600"),
        text(400, 360, "仓位太大时，强平会落在止损之前，失效条件还没走到，账户已经出局。", 13, MUTED, "middle"),
    ]
    wrap("c8-mistakes-leverage.svg", 800, 400,
         "先选高杠杆导致强平价格落在止损之前", "\n".join(inner))


def fig_c8_practice_stop():
    inner = [
        text(36, 44, "看止损放在了哪里", 16, INK, weight="600"),
        text(36, 66, "它是在失效点外侧，还是只是为了更近而放在区域里面？", 13, MUTED),
        rect(180, 160, 440, 100, GREEN_SOFT, rx=4, opacity=0.85),
        text(200, 184, "支撑区域", 13, GREEN, weight="600"),
        # entry at top of zone
        circle(400, 170, 6, BLUE),
        text(414, 174, "入场", 13, BLUE, weight="600"),
        # wrong stop inside
        line(200, 210, 600, 210, AMBER, 2),
        text(610, 214, "图中的止损（区域内）", 13, AMBER, weight="600"),
        # valid stop outside
        line(200, 290, 600, 290, RED, 2),
        text(610, 294, "结构失效处", 13, RED, weight="600"),
        text(400, 360, "区域内的止损，还没等区域被破坏就可能被普通波动扫掉。", 13, MUTED, "middle"),
    ]
    wrap("c8-practice-stop.svg", 800, 400,
         "做多入场在支撑区域上沿，止损却画在区域内部", "\n".join(inner))


def fig_c9_journal():
    headers = ["计划", "执行", "结果"]
    bodies = [
        "开仓前的论点、无效条件、仓位、止损和目标",
        "实际成交价、有没有改止损、加仓或提前离开",
        "最后赚亏了多少，按几个 R 计",
    ]
    inner = [text(36, 44, "记录时把三件事分开写", 16, INK, weight="600"),
             text(36, 66, "混成一句「这笔不好」，赚了的坏习惯和亏了的好计划都会看不清。", 13, MUTED)]
    for i, (h, b) in enumerate(zip(headers, bodies)):
        x = 40 + i * 245
        inner += [
            rect(x, 100, 230, 230, GRID if i != 2 else BLUE_SOFT, rx=8),
            text(x + 115, 150, h, 18, INK, "middle", "700"),
            text(x + 20, 200, b[:11], 13, MUTED),
            text(x + 20, 222, b[11:22] if len(b) > 11 else "", 13, MUTED),
            text(x + 20, 244, b[22:33] if len(b) > 22 else "", 13, MUTED),
            text(x + 20, 266, b[33:] if len(b) > 33 else "", 13, MUTED),
        ]
    # The text wrapping is crude. Let me use tspan-less shorter lines instead - already split poorly.
    wrap("c9-concepts-journal.svg", 800, 380,
         "复盘记录把计划、执行、结果分成三栏", "\n".join(inner))


def fig_c9_process():
    cells = [
        (40, 100, "按计划 · 盈利", "强化执行", BLUE_SOFT, BLUE),
        (410, 100, "按计划 · 亏损", "检查计划是否值得继续", GRID, INK),
        (40, 250, "违规 · 盈利", "警惕：不可重复的好运", AMBER_SOFT, AMBER),
        (410, 250, "违规 · 亏损", "执行出了问题，先修过程", RED_SOFT, RED),
    ]
    inner = [
        text(36, 44, "先看过程，再看盈亏", 16, INK, weight="600"),
        text(36, 66, "真正要强化的是按计划的执行。违规却赚钱的交易，不是榜样。", 13, MUTED),
    ]
    for x, y, title, note, bg, color in cells:
        inner += [
            rect(x, y, 350, 130, bg, rx=8),
            text(x + 24, y + 48, title, 16, color, weight="700"),
            text(x + 24, y + 84, note, 13, INK),
        ]
    wrap("c9-concepts-process.svg", 800, 420,
         "四类结果对照：按计划盈亏与违规盈亏", "\n".join(inner))


def fig_c9_two_trades():
    def panel(x, title, chased, note):
        parts = [rect(x, 80, 350, 320, CARD, LINE, rx=8), text(x + 175, 108, title, 14, INK, "middle", "600")]
        parts.append(rect(x + 40, 200, 180, 50, BLUE_SOFT, rx=3))
        parts.append(text(x + 50, 220, "计划区域", 11, BLUE, weight="600"))
        if not chased:
            pts = [(x + 50, 160), (x + 120, 210), (x + 180, 220), (x + 250, 140)]
            parts.append(polyline(pts, INK, 2.2))
            parts.append(circle(pts[1][0], pts[1][1], 4, BLUE))
            parts.append(text(pts[1][0], pts[1][1] + 20, "按计划入场", 11, BLUE, "middle"))
            parts.append(line(x + 40, 270, x + 220, 270, RED, 1.5))
            parts.append(text(x + 230, 274, "原止损", 11, RED))
        else:
            pts = [(x + 50, 160), (x + 120, 210), (x + 200, 150), (x + 270, 130)]
            parts.append(polyline(pts, INK, 2.2))
            parts.append(circle(pts[2][0], pts[2][1], 4, AMBER))
            parts.append(text(pts[2][0], pts[2][1] - 12, "离开后追入", 11, AMBER, "middle", "600"))
            parts.append(line(x + 40, 300, x + 220, 300, AMBER, 1.5))
            parts.append(text(x + 230, 304, "止损被挪远", 11, AMBER))
        parts.append(text(x + 175, 370, note, 12, MUTED, "middle"))
        return "\n".join(parts)

    inner = [
        text(36, 44, "两笔都赚了，过程却不同", 16, INK, weight="600"),
        text(36, 66, "复盘比较的是过程能不能重复，不是这两笔刚好都赚了多少。", 13, MUTED),
        panel(40, "左侧：按计划完成", False, "可重复的过程"),
        panel(410, "右侧：追入并挪止损", True, "结果好，过程不可重复"),
    ]
    wrap("c9-chart-two-trades.svg", 800, 430,
         "两笔盈利相近：一笔按计划，另一笔追入并挪止损", "\n".join(inner))
    wrap("c9-practice-review.svg", 800, 430,
         "两笔盈利接近的交易并排对照", "\n".join(inner))


def fig_c9_sample():
    # equity curve with two windows
    import math
    pts = []
    v = 100
    # deterministic wiggly upward with a drawdown in the middle
    deltas = [2, 1, 3, -1, 2, 4, -2, 3, 2, -6, -4, -3, 1, -2, 3, 4, 2, 5, -1, 3, 2, 4, 1, 3]
    xs = [70 + i * 28 for i in range(len(deltas) + 1)]
    ys_val = [v]
    for d in deltas:
        v += d
        ys_val.append(v)
    top, bot, pmin, pmax = 90, 280, 85, 130
    pts = [(xs[i], ymap(ys_val[i], pmin, pmax, top, bot)) for i in range(len(xs))]
    inner = [
        text(36, 44, "短样本会得出相反的结论", 16, INK, weight="600"),
        text(36, 66, "同一条长期曲线，截取不同的窗口，既可以像稳赢，也可以像已经废掉。", 13, MUTED),
        polyline(pts, INK, 2.2),
        # window A early rise
        rect(xs[0], 90, xs[8] - xs[0], 190, GREEN_SOFT, rx=0, opacity=0.45),
        text(xs[4], 120, "短窗口 A：大涨", 11, GREEN, "middle", "600"),
        # window B drawdown
        rect(xs[8], 90, xs[15] - xs[8], 190, RED_SOFT, rx=0, opacity=0.45),
        text(xs[11], 120, "短窗口 B：回撤", 11, RED, "middle", "600"),
        text(400, 340, "样本不够时，先保证执行，不要用几天的曲线给方法定性。", 13, MUTED, "middle"),
        text(70, 320, "资金曲线（示意）", 12, MUTED),
    ]
    wrap("c9-chart-sample.svg", 800, 380,
         "同一条长期资金曲线上截取两段短样本", "\n".join(inner))


def fig_c9_review_both():
    inner = [
        text(36, 44, "两类都要进入复盘", 16, INK, weight="600"),
        text(36, 66, "亏的不自动等于错，赚的不自动等于对。不要只翻看其中一类。", 13, MUTED),
        rect(60, 110, 330, 240, GRID, rx=8),
        text(80, 150, "按计划的亏损", 16, INK, weight="700"),
        text(80, 190, "可能只是风险里本来就会", 13, MUTED),
        text(80, 214, "发生的结果。先问计划还值", 13, MUTED),
        text(80, 238, "不值得继续用，而不是整套丢掉。", 13, MUTED),
        rect(410, 110, 330, 240, AMBER_SOFT, rx=8),
        text(430, 150, "违规的盈利", 16, AMBER, weight="700"),
        text(430, 190, "更需要被标出来。那是运气", 13, INK),
        text(430, 214, "或冲动的结果，不应被鼓励", 13, INK),
        text(430, 238, "重复。", 13, INK),
    ]
    wrap("c9-mistakes-review.svg", 800, 390,
         "复盘清单同时保留按计划的亏损和违规的盈利", "\n".join(inner))


def fig_c9_journal_fix():
    """Rebuild journal with wrapped text via explicit lines."""
    cols = [
        ("计划", ["开仓前写下：", "论点、无效条件、", "仓位、止损和目标"]),
        ("执行", ["实际成交价", "有没有改止损、", "加仓或提前离开"]),
        ("结果", ["最后赚亏多少", "最好按 R 来记", "不要和过程混写"]),
    ]
    inner = [
        text(36, 44, "记录时把三件事分开写", 16, INK, weight="600"),
        text(36, 66, "混成一句「这笔不好」，赚了的坏习惯和亏了的好计划都会看不清。", 13, MUTED),
    ]
    for i, (h, lines) in enumerate(cols):
        x = 40 + i * 245
        inner.append(rect(x, 100, 230, 230, GRID, rx=8))
        inner.append(text(x + 115, 150, h, 18, INK, "middle", "700"))
        for j, line_s in enumerate(lines):
            inner.append(text(x + 115, 196 + j * 28, line_s, 14, MUTED, "middle"))
    wrap("c9-concepts-journal.svg", 800, 380,
         "复盘记录把计划、执行、结果分成三栏", "\n".join(inner))


def main():
    fig_c1_concepts_orderbook()
    fig_c1_two_books(
        "c1-chart-liquidity.svg",
        "同样买入 8 手，深度决定滑点",
        "几乎在卖一附近完成",
        "会吃到更高的卖档",
        "厚订单簿与薄订单簿对照，均需买入 8 手",
    )
    fig_c1_two_books(
        "c1-practice-liquidity.svg",
        "练习：两本订单簿，都要买入 8 手",
        "厚簿：卖一附近就能完成",
        "薄簿：成交均价更高",
        "左侧厚订单簿与右侧薄订单簿对照，均需买入 8 手",
    )
    fig_c1_mistakes_last_price()
    fig_c2_long_short()
    fig_c2_ledger(
        "c2-chart-trade-ledger.svg",
        "一笔多头交易的账单：价差盈利 200，手续费 10.10，资金费 1，净盈利 188.90",
        "5 倍杠杆多头的近似账单。重点是把每一项都列出来。",
    )
    fig_c2_ledger(
        "c2-practice-ledger.svg",
        "练习用交易账单：价差盈利 200，手续费 10.10，资金费 1",
        "把账单上的各项加总，不要只看开平仓价格。",
    )
    fig_c2_leverage_math()
    fig_c3_ohlc()
    fig_c3_timeframes()
    fig_c3_hammer(
        "c3-mistakes-false-hammer.svg",
        "下跌趋势中出现锤头后价格继续创新低",
        "下跌途中的锤头，不是买入按钮",
    )
    fig_c3_hammer(
        "c3-practice-hammer.svg",
        "下跌结构中出现长下影 K 线，随后行情继续走低",
        "先看这根 K 线处在什么样的结构里",
    )
    fig_c4_environments()
    fig_c4_structure_break()
    fig_c4_forced_trend()
    fig_c4_practice_env()
    fig_c5_zone()
    fig_c5_break_retest()
    fig_c5_too_many_lines()
    fig_c5_practice_retest()
    fig_c6_volume_basics()
    fig_c6_oi_scenarios()
    fig_c6_episodes()
    fig_c6_oi_chart()
    fig_c6_volume_signal()
    fig_c6_practice_volume()
    fig_c7_lag()
    fig_c7_rsi()
    fig_c7_ma_lag_turn()
    fig_c7_atr_stop()
    fig_c7_rsi_trap(
        "c7-mistakes-rsi.svg",
        "下降趋势中 RSI 多次进入低位",
        "趋势里，RSI 低位不是买入许可",
    )
    fig_c7_rsi_trap(
        "c7-practice-rsi.svg",
        "下降结构仍在延续时，下方 RSI 进入低位区域",
        "先看结构，再解释 RSI 的低位",
    )
    fig_c8_thesis()
    fig_c8_sizing()
    fig_c8_two_stops()
    fig_c8_worked_plan()
    fig_c8_leverage_first()
    fig_c8_practice_stop()
    fig_c9_journal_fix()
    fig_c9_process()
    fig_c9_two_trades()
    fig_c9_sample()
    fig_c9_review_both()
    print(f"wrote {len(list(OUT.glob('*.svg')))} svgs to {OUT}")


if __name__ == "__main__":
    main()

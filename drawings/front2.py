#!/usr/bin/env python3
"""Front zone, option B (QQ's idea): a wall board at the rear face of the iron platform, cabinets on the floor. cm."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "WenQuanYi Zen Hei, Arial, sans-serif"
RED = "#b02a2a"
WF, BED, PLAT, SEATB = 149, 192, 250, 277


def t(x, y, s, size=14, anchor="middle", fill="#1d1d1d", bold=False, rot=None):
    fw = ' font-weight="bold"' if bold else ""
    tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{fw}{tr}>{s}</text>'


def mt(x, y, lines, size=13, fill="#1d1d1d"):
    y0 = y - (len(lines) - 1) * size * 0.62
    return "".join(t(x, y0 + i * size * 1.25 + size * 0.35, s, size, fill=fill, bold=(i == 0)) for i, s in enumerate(lines))


def r(x, y, w, h, fill, stroke="#3a3a3a", sw=1.3, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def ln(x0, y0, x1, y1, stroke="#3a3a3a", sw=1.5):
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{sw}"/>'


def dimv(x, y0, y1, label):
    return (ln(x, y0, x, y1, RED, 1) + ln(x - 5, y0, x + 5, y0, RED, 1) + ln(x - 5, y1, x + 5, y1, RED, 1)
            + t(x + 16, (y0 + y1) / 2, label, 13, fill=RED, rot=-90))


def dimh(x0, x1, y, label):
    return (ln(x0, y, x1, y, RED, 1) + ln(x0, y - 5, x0, y + 5, RED, 1) + ln(x1, y - 5, x1, y + 5, RED, 1)
            + t((x0 + x1) / 2, y - 5, label, 13, fill=RED))


def plan(o, ox, oy, mode):
    S = 4.3
    YT = 290

    def X(x):
        return ox + x * S

    def Y(y):
        return oy + (YT - y) * S

    def box(x0, y0, x1, y1, fill, lab=None, size=12, **kw):
        s = r(X(x0), Y(y1), (x1 - x0) * S, (y1 - y0) * S, fill, **kw)
        if lab:
            s += mt(X((x0 + x1) / 2), Y((y0 + y1) / 2), lab, size)
        return s

    day = mode == "day"
    o.append(t(X(WF / 2), oy - 22, "白天：床脚翻起" if day else "晚上：床放平", 17, bold=True))
    o.append(box(0, 110, WF, SEATB, "#f4efe6", sw=2.5, stroke="#6b6b6b"))
    o.append(box(0, PLAT, WF, SEATB, "#8d8d8d", ["铁台和座椅靠背之间：从驾驶室这边放包"], 11, extra='fill-opacity="0.45"'))
    for x0 in (0, WF - 16):
        o.append(box(x0, 171, x0 + 16, 235, "#2b2b2b", extra='fill-opacity="0.8"'))
    # bed
    if day:
        o.append(box(0, 110, WF, 132, "#8fa6b8", ["床（固定段）"], 12, extra='fill-opacity="0.6"'))
        o.append(box(0, 132, WF, 146, "#5f6770", extra='fill-opacity="0.9"'))
        o.append(t(X(WF / 2), Y(139) + 4, "床脚段竖起 = 靠背", 12, fill="#fff"))
        o.append(box(0, 146, 104, BED, "#c9a572", ["座位箱 高34", "坐两人"], 13))
        o.append(box(22, 150, 64, 188, "#f4f4f1", ["马桶", "收在这里"], 11, extra='stroke-dasharray="5 4"'))
    else:
        o.append(box(0, 110, WF, BED, "#8fa6b8", ["床"], 13, extra='fill-opacity="0.6"'))
        o.append(box(18, 196, 60, 231, "#f4f4f1", ["马桶拉出", "面朝右"], 11, extra='stroke-dasharray="6 4"'))
    o.append(ln(X(0), Y(BED), X(104), Y(BED), "#7a5a2c", 4))
    # wall
    o.append(box(0, PLAT - 2, WF, PLAT, "#7a5a2c"))
    o.append(t(X(30), Y(PLAT) - 6, "隔墙板", 12, fill="#7a5a2c", bold=True))
    # cabinets on the floor
    o.append(box(60, 220, 104, PLAT - 2, "#e6d3b3", ["台面 44×28", "下:抽屉/冰箱位"], 11, sw=2))
    o.append(box(104, BED, WF, PLAT - 2, "#e6d3b3", sw=2))
    o.append(f'<rect x="{X(110):.1f}" y="{Y(222):.1f}" width="{32*S:.1f}" height="{26*S:.1f}" rx="7" fill="#b8c0c6" stroke="#3a3a3a"/>')
    o.append(t(X(126), Y(209) + 4, "水槽", 12, bold=True))
    o.append(box(107, 224, 146, 246, "#bcd9ee", ["水桶 30升+小桶", "立在地板上"], 10, extra='stroke-dasharray="5 4"'))
    if day:
        o.append(mt(X(36), Y(212), ["进出口", "58 × 60"], 13, "#555"))
    else:
        o.append(t(X(39), Y(240) + 4, "进出口 58 × 60", 12, fill="#555"))
    o.append(ln(X(0), Y(142), X(0), Y(PLAT), "#2e7d32", 6))
    o.append(ln(X(WF), Y(142), X(WF), Y(PLAT), "#2e7d32", 6))
    o.append(t(X(-8), Y(180), "左门", 13, "end", "#2e7d32", True))
    o.append(t(X(WF + 8), Y(180), "右门", 13, "start", "#2e7d32", True))
    xr = X(WF) + 50
    o.append(dimv(xr, Y(PLAT), Y(BED), "床沿到隔墙 58" if not day else "隔墙到床沿 58"))
    if not day:
        o.append(dimv(X(82), Y(220), Y(BED), "28"))
    else:
        o.append(dimv(X(82), Y(220), Y(146), "74"))
    o.append(dimh(X(0), X(WF), Y(110) + 28, f"宽 {WF}"))


def build():
    W, H = 1820, 1130
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 42, "方案 B：隔墙立在铁台后面，柜子全在地板上 · 俯视 · 单位厘米", 25, bold=True)]
    plan(o, 110, 110, "night")
    plan(o, 1010, 110, "day")
    ny = 950
    notes = [
        "座椅以后还能调，修电瓶和发动机只掀座椅，不动柜子。",
        "左边 60 宽不放柜子，留作进出口；晚上马桶拉到这里用，前后有 58。",
        "中间台面只有 44 宽 × 28 深，晚上它前面的过道只剩 28。白天床脚翻起后有 74。",
        "水槽和水桶在右门口这一块（45 × 58）。这里没有铁台，30 升的桶能立着放。",
    ]
    for i, s in enumerate(notes):
        o.append(t(110, ny + i * 30, "· " + s, 15, "start"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "front-b-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote front-b-cn.svg")

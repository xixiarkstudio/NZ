#!/usr/bin/env python3
"""Front zone, option C: toilet stored at the right end of the seat box (next to the battery bay),
door-side end of the seat box for daily items, fold-down flap table instead of the middle bench. cm."""
import os
from front2 import t, mt, r, ln, dimv, dimh, FONT, RED, WF, BED, PLAT, SEATB

OUT = os.path.dirname(os.path.abspath(__file__))


def plan(o, ox, oy, mode):
    S, YT = 4.3, 290
    X = lambda x: ox + x * S
    Y = lambda y: oy + (YT - y) * S

    def box(x0, y0, x1, y1, fill, lab=None, size=12, **kw):
        s = r(X(x0), Y(y1), (x1 - x0) * S, (y1 - y0) * S, fill, **kw)
        if lab:
            s += mt(X((x0 + x1) / 2), Y((y0 + y1) / 2), lab, size)
        return s

    day = mode == "day"
    o.append(t(X(WF / 2), oy - 22, "白天：床脚翻起，翻板桌支起" if day else "晚上：床放平，翻板桌放下", 17, bold=True))
    o.append(box(0, 110, WF, SEATB, "#f4efe6", sw=2.5, stroke="#6b6b6b"))
    o.append(box(0, PLAT, WF, SEATB, "#8d8d8d", ["铁台（不做柜子）"], 11, extra='fill-opacity="0.45"'))
    for x0 in (0, WF - 16):
        o.append(box(x0, 171, x0 + 16, 235, "#2b2b2b", extra='fill-opacity="0.8"'))
    if day:
        o.append(box(0, 110, WF, 132, "#8fa6b8", ["床（固定段）"], 12, extra='fill-opacity="0.6"'))
        o.append(box(0, 132, WF, 146, "#5f6770", extra='fill-opacity="0.9"'))
        o.append(t(X(WF / 2), Y(139) + 4, "床脚段竖起 = 靠背", 12, fill="#fff"))
        y0 = 146
    else:
        o.append(box(0, 110, WF, 146, "#8fa6b8", ["床"], 13, extra='fill-opacity="0.6"'))
        y0 = 146
    op = "0.55" if not day else "1"
    # seat box: door-side bay, toilet bay, battery bay
    o.append(box(0, y0, 58, BED, "#9fc79a", ["常用物品格 58×46", "朝左门开 + 上掀盖"], 12, extra=f'fill-opacity="{op}"'))
    o.append(box(58, y0, 104, BED, "#c9a572", extra=f'fill-opacity="{op}"'))
    o.append(box(104, y0, WF, BED, "#d9c08f", ["电池格", "右门外可拿"], 11, extra=f'fill-opacity="{op}"'))
    if day:
        o.append(box(60, 149, 102, 184, "#f4f4f1", ["马桶", "收在这里"], 11, extra='stroke-dasharray="5 4"'))
        o.append(t(X(52), Y(196) - 2, "座位：坐两人（下面是这三格）", 12, fill="#555"))
    else:
        o.append(t(X(81), Y(168) + 4, "马桶的位置", 11, fill="#555"))
        o.append(box(60, 193, 102, 228, "#f4f4f1", ["马桶拉出", "面朝左"], 11, extra='stroke-dasharray="6 4"'))
        o.append(t(X(30), Y(210) + 4, "放脚", 12, fill="#555"))
        o.append(f'<path d="M {X(81):.1f} {Y(186):.1f} L {X(81):.1f} {Y(199):.1f}" stroke="{RED}" stroke-width="2" marker-end="url(#a)"/>')
    o.append(box(0, PLAT - 2, WF, PLAT, "#7a5a2c"))
    o.append(t(X(30), Y(PLAT) - 6, "隔墙板", 12, fill="#7a5a2c", bold=True))
    o.append(t(X(30), Y(240) + 4, "墙上：挂钩、挂袋", 11, fill="#7a5a2c"))
    # flap table
    if day:
        o.append(box(60, 216, 104, PLAT - 2, "#e6d3b3", ["翻板桌", "44×32"], 12, sw=2))
    else:
        o.append(box(60, 244, 104, PLAT - 2, "#e6d3b3", sw=2))
        o.append(t(X(82), Y(237) + 4, "翻板桌已放下", 11, fill="#555"))
    # sink block
    o.append(box(104, BED, WF, PLAT - 2, "#e6d3b3", sw=2))
    o.append(f'<rect x="{X(110):.1f}" y="{Y(222):.1f}" width="{32*S:.1f}" height="{26*S:.1f}" rx="7" fill="#b8c0c6" stroke="#3a3a3a"/>')
    o.append(t(X(126), Y(209) + 4, "水槽", 12, bold=True))
    o.append(box(107, 224, 146, 246, "#bcd9ee", ["水桶", "立在地板上"], 10, extra='stroke-dasharray="5 4"'))
    o.append(ln(X(0), Y(142), X(0), Y(PLAT), "#2e7d32", 6))
    o.append(ln(X(WF), Y(142), X(WF), Y(PLAT), "#2e7d32", 6))
    o.append(t(X(-8), Y(180), "左门", 13, "end", "#2e7d32", True))
    o.append(t(X(WF + 8), Y(180), "右门", 13, "start", "#2e7d32", True))
    o.append(dimv(X(WF) + 50, Y(PLAT), Y(BED), "床沿到隔墙 58"))
    o.append(dimh(X(0), X(104), Y(110) + 28, "过道宽 104"))


def build():
    W, H = 1820, 1150
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#b02a2a"/></marker></defs>',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 42, "方案 C：马桶挪到电池格旁边，门口那一格放常用物品 · 俯视 · 单位厘米", 25, bold=True)]
    plan(o, 110, 110, "night")
    plan(o, 1010, 110, "day")
    notes = [
        "马桶收在座位箱右段，紧挨电池格。用的时候往车头方向拉出 40，人面朝左坐，脚放在门口的空地上。",
        "座位箱靠左门的一格（58 × 46 × 高 34）放每天要拿的东西。开左门站在车外就能拿，下雨不用进车。",
        "中间不做落地柜，改成挂在隔墙上的翻板桌（44 × 32）。晚上放下，过道前后有 58。",
        "代价：少了中间落地柜那一格收纳，换来门口这一格，两格容积差不多（约 90 升）。",
    ]
    for i, s in enumerate(notes):
        o.append(t(110, 960 + i * 30, "· " + s, 15, "start"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "front-c-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote front-c-cn.svg")

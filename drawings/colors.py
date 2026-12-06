#!/usr/bin/env python3
"""Figure 5: two colour schemes (cabinet front + seat front). Colours are design intent, not paint codes."""
import os
from final1 import V, head, t, mt, r, ln, RED, OUT

LOCK = "#c9a227"


def ellipse(v, cx, cy, rx, ry, fill, stroke="#3a3a3a", sw=2):
    return f'<ellipse cx="{v.A(cx):.1f}" cy="{v.B(cy):.1f}" rx="{rx*v.S:.1f}" ry="{ry*v.S:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def curve_panel(v, a0, a1, b0, b1, fill, n=5):
    v.box(a0, b0, a1, b1, fill, stroke="#3a3a3a")
    for k in range(1, n):
        v.line(a0 + (a1 - a0) * k / n, b0, a0 + (a1 - a0) * k / n, b1, "#00000022", 1)


def lock(o, v, a, b):
    o.append(f'<circle cx="{v.A(a):.1f}" cy="{v.B(b):.1f}" r="{1.3*v.S:.1f}" fill="{LOCK}" stroke="#3a3a3a" stroke-width="1.2"/>')


def scheme(o, x0, title, c):
    S = 6.0
    o.append(t(x0 + 470, 130, title, 24, bold=True))
    # ---- cabinet front
    v = V(o, x0 + 20, 170, S, -4, 132)
    o.append(f'<polygon points="{v.A(0)},{v.B(0)} {v.A(4.5)},{v.B(70)} {v.A(7.5)},{v.B(125)} {v.A(74.5)},{v.B(130)} {v.A(141.5)},{v.B(125)} {v.A(144.5)},{v.B(70)} {v.A(149)},{v.B(0)}" fill="{c["wall"]}" stroke="#6b6b6b" stroke-width="2"/>')
    v.box(4.5, 70, 144.5, 120, c["part"], stroke="#8a7a60")
    o.append(ellipse(v, 78, 91, 22, 13, "#1d2733", c["trim"], 6))
    # spice rack
    v.box(7.5, 106, 101, 107.2, c["wood"])
    v.box(7.5, 107.2, 101, 111.2, c["rack"])
    for k in range(16):
        cx = 10.5 + k * 5.6
        v.box(cx - 2.3, 111.2, cx + 2.3, 117.5, c["jar"], stroke="#555", sw=0.8)
    # wardrobe
    curve_panel(v, 101, 114, 70, 122, c["curve"])
    v.box(114.2, 70, 141, 122, c["door2"], stroke="#3a3a3a")
    v.box(101, 120.8, 141, 122, c["wood"])
    lock(o, v, 116.5, 95.5)
    # counter
    v.box(4.5, 68.2, 144.5, 70.6, c["top"])
    # lower cabinets
    curve_panel(v, 4.5, 17.5, 0, 68.2, c["curve"])
    for a0, a1 in ((17.7, 36.7), (36.9, 55.9), (56.1, 74.6), (74.8, 93.3)):
        v.box(a0, 0.3, a1, 67.9, c["door"], stroke="#3a3a3a")
    v.box(93.5, 0, 144.5, 68.2, c["fridge"], stroke="#3a3a3a")
    lock(o, v, 20.0, 55)
    lock(o, v, 91.2, 55)
    v.box(0, -2, 149, 0, c["floor"], stroke="none")
    # ---- seat front (from the aisle)
    s = V(o, x0 + 20, 1060, S, -4, 46)
    o.append(t(x0 + 470, 1035, "座位（从过道看）", 18, bold=True))
    s.box(0, 0, 149, 34.3, c["seatbox"], stroke="#3a3a3a")
    for a in (0.5, 45.9, 93.7, 146.7):
        s.box(a, 0, a + 1.8, 32.5, c["wood"], stroke="#3a3a3a", sw=0.8)
    s.box(0, 32.5, 149, 34.3, c["wood"], stroke="#3a3a3a")
    for (a0, a1, col, who) in ((0, 47.3, c["li"], "Li"), (47.3, 94.6, c["qq"], "QQ"), (94.6, 149, c["kid"], "小珵")):
        o.append(f'<rect x="{s.A(a0)+2:.1f}" y="{s.B(39.3):.1f}" width="{(a1-a0)*S-4:.1f}" height="{5*S:.1f}" rx="14" fill="{col}" stroke="#3a3a3a" stroke-width="1.5"/>')
        o.append(t(s.A((a0 + a1) / 2), s.B(36.2) + 6, who, 17, fill="#fff" if col in ("#26262a", "#5b3a73") else "#1d1d1d", bold=True))
    s.box(0, -2, 149, 0, c["floor"], stroke="none")
    # ---- swatches
    y = 1420
    for i, (k, name) in enumerate(c["legend"]):
        o.append(r(x0 + 30 + (i % 2) * 470, y + (i // 2) * 46, 36, 30, c[k], stroke="#555", sw=1))
        o.append(t(x0 + 78 + (i % 2) * 470, y + 21 + (i // 2) * 46, name, 15, "start"))


A = dict(wall="#f4efe6", part="#f2e6d3", trim="#c8a477", wood="#d9b98a", rack="#c8a477", jar="#e8e1f0",
         curve="#d9b98a", door="#6b4a80", door2="#9c82b3", top="#b8865a", fridge="#6b4a80", floor="#888",
         seatbox="#d9b98a", li="#26262a", qq="#5b3a73", kid="#e7782f",
         legend=[("door", "柜门、冰箱罩：深紫（茄子紫）"), ("door2", "衣柜门：浅紫（丁香紫）"),
                 ("curve", "弧形板、柜体：桦木原色 + 哑光清漆"), ("top", "台面：深一点的木色（油 / 清漆多刷几层）"),
                 ("part", "隔墙：暖米白"), ("li", "Li 坐垫：黑"), ("qq", "QQ 坐垫：紫"), ("kid", "小珵 坐垫：橙")])
B = dict(wall="#f4efe6", part="#f5f0e8", trim="#e7782f", wood="#d9b98a", rack="#26262a", jar="#f3e3d3",
         curve="#e7782f", door="#2f2f33", door2="#2f2f33", top="#c99a62", fridge="#2f2f33", floor="#888",
         seatbox="#2f2f33", li="#26262a", qq="#e59bb5", kid="#e7782f",
         legend=[("door", "柜门、冰箱罩：哑光炭黑"), ("curve", "弧形板 + 椭圆口边：橙"),
                 ("top", "台面、柜体：桦木原色 + 清漆"), ("part", "隔墙：暖白"),
                 ("rack", "调料架：黑"), ("li", "Li 坐垫：黑"), ("qq", "QQ 坐垫：粉"), ("kid", "小珵 坐垫：橙")])

if __name__ == "__main__":
    W, H = 2100, 1640
    o = head(W, H, "图 5 · 颜色方案（两套）", "颜色是示意，不是油漆色号；买漆前拿色卡在车里白天、晚上各看一次。金色圆点 = 按钮锁。")
    scheme(o, 30, "方案 A · 紫 + 原木（温馨）", A)
    scheme(o, 1070, "方案 B · 黑 + 橙（Li 喜欢的，酷一点）", B)
    o.append(ln(1050, 110, 1050, 1600, "#bbb", 2))
    o.append("</svg>")
    with open(os.path.join(OUT, "build-5-colors-cn.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(o))
    print("ok")

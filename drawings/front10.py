#!/usr/bin/env python3
"""Option I (QQ): toilet stool at the right door against the bed, one row of cabinets along the partition,
sink at the left-door end, flap table out of the left door. cm."""
import os
from front2 import t, mt, r, ln, FONT, RED
from front4 import dh, dv

OUT = os.path.dirname(os.path.abspath(__file__))


def plan(o, ox, oy):
    S, YT = 5.6, 280
    X = lambda x: ox + x * S
    Y = lambda y: oy + (YT - y) * S

    def box(x0, y0, x1, y1, fill, lab=None, size=13, **kw):
        s = r(X(x0), Y(y1), (x1 - x0) * S, (y1 - y0) * S, fill, **kw)
        if lab:
            s += mt(X((x0 + x1) / 2), Y((y0 + y1) / 2), lab, size)
        return s

    o.append(t(X(74.5), oy - 60, "① 俯视 · 晚上床放平", 19, bold=True))
    o.append(box(0, 130, 149, 277, "#f4efe6", sw=2.5, stroke="#6b6b6b"))
    o.append(box(0, 250, 149, 277, "#8d8d8d", ["铁台（上面不做柜子）"], 13, extra='fill-opacity="0.45"'))
    o.append(box(0, 171, 16, 235, "#2b2b2b", extra='fill-opacity="0.8"'))
    o.append(box(133, 171, 149, 235, "#b98b56", extra='fill-opacity="0.6" stroke-dasharray="3 3"'))
    o.append(box(0, 130, 149, 182, "#8fa6b8", extra='fill-opacity="0.45"'))
    o.append(ln(X(0), Y(132), X(149), Y(132), "#555", 1))
    o.append(box(0, 132, 104, 182, "none", ["床脚下 全部储物（前面装板或抽屉）", "104 × 50 × 高 40"], 12, stroke="#555"))
    o.append(box(104, 132, 149, 182, "none", ["电池格", "右门外可拿"], 12, stroke="#555"))
    o.append(box(0, 182, 149, 197, "#8fa6b8", extra='fill-opacity="0.3" stroke-dasharray="5 4"'))
    o.append(t(X(40), Y(189) + 4, "晚上床垫伸出 15", 12, fill="#444"))
    o.append(box(0, 248, 149, 250, "#7a5a2c"))
    # cabinet row
    o.append(box(0, 218, 149, 248, "#e6d3b3", sw=2))
    o.append(ln(X(50), Y(218), X(50), Y(248), "#3a3a3a", 1.2))
    o.append(ln(X(105), Y(218), X(105), Y(248), "#3a3a3a", 1.2))
    o.append(f'<rect x="{X(9):.1f}" y="{Y(246):.1f}" width="{32*S:.1f}" height="{25*S:.1f}" rx="7" fill="#b8c0c6" stroke="#3a3a3a"/>')
    o.append(mt(X(25), Y(233.5), ["水槽", "下面：水桶"], 12))
    o.append(mt(X(77.5), Y(233), ["台面", "下面：抽屉"], 12))
    o.append(mt(X(127), Y(233), ["台面", "下面：上半截柜门"], 12))
    # toilet stool
    o.append(box(105, 182, 149, 218, "#c9a572", sw=2, extra='fill-opacity="0.9"'))
    o.append(box(107, 183, 148.5, 218, "#f4f4f1", ["马桶", "← 人面朝左"], 12, extra='stroke-dasharray="5 4"'))
    o.append(f'<ellipse cx="{X(80):.1f}" cy="{Y(204):.1f}" rx="{15*S:.1f}" ry="{9*S:.1f}" fill="#fff3c4" stroke="#b08a2a" stroke-dasharray="5 4"/>')
    o.append(mt(X(80), Y(204), ["脚放这里"], 12))
    # flap table outside the left door
    o.append(r(X(-45), Y(248), 45 * S, 30 * S, "#b98b56", extra='fill-opacity="0.4" stroke-dasharray="6 4"'))
    o.append(mt(X(-22.5), Y(233), ["翻板桌", "45 × 30", "放炉子"], 12))
    o.append(ln(X(0), Y(142), X(0), Y(250), "#2e7d32", 7))
    o.append(ln(X(149), Y(142), X(149), Y(250), "#2e7d32", 7))
    o.append(t(X(0) - 12, Y(150), "左门", 14, "end", "#2e7d32", True))
    o.append(t(X(149) + 12, Y(150), "右门", 14, "start", "#2e7d32", True))
    xl = X(0) - 28
    o.append(dv(xl, Y(218), Y(182), "进出口 白天 36", True))
    o.append(dv(xl - 44, Y(218), Y(197), "晚上 21", True))
    o.append(dv(xl - 88, Y(250), Y(182), "床沿到铁台 68", True))
    xr = X(149) + 28
    o.append(dv(xr, Y(250), Y(248), "2"))
    o.append(dv(xr, Y(248), Y(218), "橱柜深 30"))
    o.append(dv(xr, Y(218), Y(182), "马桶凳深 36"))
    o.append(dv(xr + 44, Y(182), Y(132), "床脚段 50"))
    yt = Y(277) - 14
    o.append(dh(X(0), X(50), yt, "水槽段 50"))
    o.append(dh(X(50), X(105), yt, "抽屉段 55"))
    o.append(dh(X(105), X(149), yt, "凳后段 44"))
    yb = Y(130) + 22
    o.append(dh(X(0), X(105), yb, "过道宽 105", False))
    o.append(dh(X(105), X(149), yb, "马桶凳宽 44", False))
    o.append(dh(X(0), X(149), yb + 34, "车内宽 149", False))


def elev(o, ox, oy):
    S = 5.6
    X = lambda x: ox + x * S
    Z = lambda z: oy + (132 - z) * S

    def box(x0, z0, x1, z1, fill, lab=None, size=13, **kw):
        s = r(X(x0), Z(z1), (x1 - x0) * S, (z1 - z0) * S, fill, **kw)
        if lab:
            s += mt(X((x0 + x1) / 2), Z((z0 + z1) / 2), lab, size)
        return s

    o.append(t(X(74.5), oy - 60, "② 正面 · 坐在床上往车头看", 19, bold=True))
    o.append(f'<polygon points="{X(0):.1f},{Z(0):.1f} {X(0):.1f},{Z(125):.1f} {X(74.5):.1f},{Z(130):.1f} {X(149):.1f},{Z(125):.1f} {X(149):.1f},{Z(0):.1f}" fill="#f6f4ef" stroke="#6b6b6b" stroke-width="2.5"/>')
    o.append(box(0, 0, 50, 68, "#e6d3b3", ["水槽柜", "清水桶 废水桶", "垃圾桶"], 13, sw=2))
    o.append(box(50, 0, 105, 68, "#e6d3b3", sw=2))
    o.append(box(50, 46, 105, 68, "#efe0c4", ["浅抽屉：餐具"], 12))
    o.append(box(50, 0, 105, 46, "#efe0c4", ["深抽屉或柜门：锅、碗、电器"], 12))
    o.append(box(105, 0, 149, 68, "#e6d3b3", sw=2))
    o.append(box(105, 35, 149, 68, "#efe0c4", ["柜门：调料 干货"], 12))
    o.append(box(105, 0, 149, 35, "#c9a572", ["马桶凳（在柜子前面）", "上掀盖"], 12, sw=2))
    o.append(box(0, 68, 149, 70, "#b98b56"))
    o.append(box(9, 56, 41, 70, "#b8c0c6", ["水槽"], 11))
    o.append(box(56, 78, 100, 112, "#cfe6f5", ["隔墙开口 通驾驶室", "（大小待定）"], 12, extra='stroke-dasharray="6 4"'))
    xl = X(0) - 28
    o.append(dv(xl, Z(70), Z(0), "台面高 70", True))
    o.append(dv(xl, Z(125), Z(70), "55", True))
    o.append(dv(xl - 44, Z(125), Z(0), "边上车顶 125", True))
    xr = X(149) + 28
    o.append(dv(xr, Z(35), Z(0), "凳高 35"))
    o.append(dv(xr, Z(68), Z(35), "33"))
    o.append(dv(xr, Z(125), Z(70), "55"))
    o.append(dv(X(74.5), Z(130), Z(112), "18"))
    zb = Z(0) + 22
    o.append(dh(X(0), X(50), zb, "50", False))
    o.append(dh(X(50), X(105), zb, "55", False))
    o.append(dh(X(105), X(149), zb, "44", False))
    o.append(dh(X(0), X(149), zb + 34, "车内宽 149（70 高处约 140，墙往里收）", False))


def build():
    W, H = 2180, 1320
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 44, "方案 I：一排橱柜，水槽在左门口，马桶凳在右门口靠床 · 单位厘米", 26, bold=True)]
    plan(o, 300, 130)
    elev(o, 1290, 130)
    notes = [
        ("橱柜贴隔墙做一整排：宽 149、深 30、高 70。水槽在最左边，站在左门外就能洗；翻板桌从柜子左端翻出门外放炉子。", 0),
        ("马桶凳在右门口，贴着床脚：宽 44、深 36、高 35。马桶固定，不用滑轨。人面朝左坐，脚放在过道里。", 0),
        ("晚上床垫伸出 15，正好盖住马桶凳。用马桶前要把床垫右半边的脚那头掀起来。让小珵睡右边，她的脚到不了那里。", 1),
        ("右门从此进不了人，只用来倒马桶、拿电池格的东西。右边台阶坑要加盖板，马桶才放得平。", 0),
        ("进出口：白天 36，晚上 21。橱柜每加深 1，进出口少 1。", 1),
        ("橱柜只有 30 深：水槽要选前后不超过 26 的小盆；水桶要用扁的立式桶（约 33 × 14 × 高 48）。", 1),
        ("左边台阶坑有一截在水槽柜下面：柜子左端要在坑里垫一个木盒子托住。", 0),
    ]
    for i, (s, red) in enumerate(notes):
        o.append(t(90, 1090 + i * 31, "· " + s, 16, "start", RED if red else "#1d1d1d"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "front-i-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote front-i-cn.svg")

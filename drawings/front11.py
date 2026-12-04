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
    o.append(box(0, 118, 149, 277, "#f4efe6", sw=2.5, stroke="#6b6b6b"))
    o.append(box(0, 250, 149, 277, "#8d8d8d", ["铁台（上面不做柜子）"], 13, extra='fill-opacity="0.45"'))
    o.append(box(0, 171, 16, 235, "#2b2b2b", extra='fill-opacity="0.8"'))
    o.append(box(133, 171, 149, 235, "#b98b56", extra='fill-opacity="0.6" stroke-dasharray="3 3"'))
    o.append(box(0, 118, 149, 170, "#8fa6b8", extra='fill-opacity="0.45"'))
    o.append(ln(X(0), Y(120), X(149), Y(120), "#555", 1))
    o.append(box(0, 120, 104, 170, "none", ["床脚下 全部储物（前面装板或抽屉）", "104 × 50 × 高 40"], 12, stroke="#555"))
    o.append(box(104, 120, 149, 170, "none", ["电池格", "右门外可拿"], 12, stroke="#555"))
    o.append(box(0, 170, 149, 177, "#8fa6b8", extra='fill-opacity="0.3" stroke-dasharray="5 4"'))
    o.append(t(X(40), Y(173.5) + 4, "床垫伸出 7", 12, fill="#444"))
    o.append(box(0, 248, 149, 250, "#7a5a2c"))
    # cabinet row
    o.append(box(0, 210, 149, 248, "#e6d3b3", sw=2))
    o.append(ln(X(50), Y(210), X(50), Y(248), "#3a3a3a", 1.2))
    o.append(ln(X(105), Y(210), X(105), Y(248), "#3a3a3a", 1.2))
    o.append(f'<rect x="{X(8):.1f}" y="{Y(245):.1f}" width="{34*S:.1f}" height="{30*S:.1f}" rx="7" fill="#b8c0c6" stroke="#3a3a3a"/>')
    o.append(mt(X(25), Y(230), ["水槽 34 × 30", "下面：水桶"], 12))
    o.append(mt(X(77.5), Y(229), ["台面", "下面：抽屉"], 12))
    o.append(mt(X(127), Y(229), ["台面", "下面：上半截柜门"], 12))
    # toilet stool
    o.append(box(105, 170, 149, 210, "#c9a572", sw=2, extra='fill-opacity="0.9"'))
    o.append(box(107, 173, 148.5, 208, "#f4f4f1", ["马桶", "← 人面朝左"], 12, extra='stroke-dasharray="5 4"'))
    o.append(f'<ellipse cx="{X(80):.1f}" cy="{Y(193):.1f}" rx="{15*S:.1f}" ry="{9*S:.1f}" fill="#fff3c4" stroke="#b08a2a" stroke-dasharray="5 4"/>')
    o.append(mt(X(80), Y(193), ["脚放这里"], 12))
    # flap table outside the left door
    o.append(r(X(-45), Y(248), 45 * S, 38 * S, "#b98b56", extra='fill-opacity="0.4" stroke-dasharray="6 4"'))
    o.append(mt(X(-22.5), Y(229), ["翻板桌", "45 × 38", "放炉子"], 12))
    o.append(ln(X(0), Y(142), X(0), Y(250), "#2e7d32", 7))
    o.append(ln(X(149), Y(142), X(149), Y(250), "#2e7d32", 7))
    o.append(t(X(0) - 12, Y(150), "左门", 14, "end", "#2e7d32", True))
    o.append(t(X(149) + 12, Y(150), "右门", 14, "start", "#2e7d32", True))
    xl = X(0) - 28
    o.append(dv(xl, Y(210), Y(170), "进出口 白天 40", True))
    o.append(dv(xl - 44, Y(210), Y(177), "晚上 33", True))
    o.append(dv(xl - 88, Y(250), Y(170), "床架到铁台 80", True))
    xr = X(149) + 28
    o.append(dv(xr, Y(250), Y(248), "2"))
    o.append(dv(xr, Y(248), Y(210), "橱柜深 38"))
    o.append(dv(xr, Y(210), Y(170), "马桶凳深 40"))
    o.append(dv(xr + 44, Y(170), Y(120), "床脚段 50"))
    yt = Y(277) - 14
    o.append(dh(X(0), X(50), yt, "水槽段 50"))
    o.append(dh(X(50), X(105), yt, "抽屉段 55"))
    o.append(dh(X(105), X(149), yt, "凳后段 44"))
    yb = Y(118) + 22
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
    W, H = 2180, 1400
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 44, "方案 I2（床垫剪到 185，床脚段 50）：一排橱柜，水槽在左门口，马桶凳在右门口靠床 · 单位厘米", 26, bold=True)]
    plan(o, 300, 130)
    elev(o, 1290, 130)
    notes = [
        ("按你新量的数画：床架前沿到铁台 70。床脚段再缩 10 变成 50，床架到铁台 80。床垫剪到 185，前面只伸出 7。", 1),
        ("橱柜一整排：宽 149、深 38、高 70。水槽在最左边，站在左门外洗；翻板桌 45 × 38 从柜子左端翻出门外放炉子。", 0),
        ("马桶凳在右门口贴着床脚：宽 44、深 40、高 35。靠床那面的挡板做高到 60，把床垫顶回去，白天晚上马桶都全露出来。", 0),
        ("人面朝左坐，脚放在过道里。马桶固定，不用滑轨。右边台阶坑加盖板。", 0),
        ("进出口：白天 40，晚上 33。", 0),
        ("柜子有 38 深了：Mitre 10 那款水槽（34 × 30）放得下，23 升方桶（29 × 39 × 29）也放得下。", 0),
        ("白天床脚段翻起当靠背时，座位深只有约 36（50 减去翻起的床垫和板 14），偏浅，要试坐。", 1),
    ]
    for i, (s, red) in enumerate(notes):
        o.append(t(90, 1160 + i * 31, "· " + s, 16, "start", RED if red else "#1d1d1d"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "front-i2-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote front-i2-cn.svg")

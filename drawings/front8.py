#!/usr/bin/env python3
"""G1: low cabinet lying along the partition at the left door (60 x 28), toilet stool in the middle facing the bed.
G2: the two swapped. cm."""
import os
from front2 import t, mt, r, ln, FONT, RED
from front4 import dh, dv

OUT = os.path.dirname(os.path.abspath(__file__))


def plan(o, ox, oy, v):
    S, YT = 5.6, 280
    X = lambda x: ox + x * S
    Y = lambda y: oy + (YT - y) * S

    def box(x0, y0, x1, y1, fill, lab=None, size=13, **kw):
        s = r(X(x0), Y(y1), (x1 - x0) * S, (y1 - y0) * S, fill, **kw)
        if lab:
            s += mt(X((x0 + x1) / 2), Y((y0 + y1) / 2), lab, size)
        return s

    title = "G1：门口横着的矮橱柜，马桶凳在中间" if v == "G1" else "G2：对调 —— 马桶凳在门口，橱柜在中间"
    o.append(t(X(74.5), oy - 60, title, 20, bold=True))
    o.append(box(0, 130, 149, 277, "#f4efe6", sw=2.5, stroke="#6b6b6b"))
    o.append(box(0, 250, 149, 277, "#8d8d8d", ["铁台（上面不做柜子）"], 13, extra='fill-opacity="0.45"'))
    for x0 in (0, 133):
        o.append(box(x0, 171, x0 + 16, 235, "#2b2b2b", extra='fill-opacity="0.8"'))
    o.append(box(0, 130, 149, 182, "#8fa6b8", extra='fill-opacity="0.45"'))
    o.append(ln(X(0), Y(132), X(149), Y(132), "#555", 1))
    o.append(box(0, 182, 104, 197, "#8fa6b8", extra='fill-opacity="0.3" stroke-dasharray="5 4"'))
    o.append(box(0, 248, 149, 250, "#7a5a2c"))
    o.append(box(104, 182, 149, 248, "#e6d3b3", sw=2))
    o.append(f'<rect x="{X(111):.1f}" y="{Y(244):.1f}" width="{32*S:.1f}" height="{26*S:.1f}" rx="7" fill="#b8c0c6" stroke="#3a3a3a"/>')
    o.append(mt(X(127), Y(231), ["水槽"], 12))
    o.append(mt(X(127), Y(198), ["水槽柜", "高 70"], 12))
    o.append(box(104, 132, 149, 182, "none", ["电池格"], 12, stroke="#555"))
    yt = Y(277) - 14
    xl = X(0) - 28
    xr = X(149) + 28
    if v == "G1":
        o.append(box(0, 132, 60, 182, "none", ["床脚下 储物格", "60 × 50 × 高 40"], 12, stroke="#555"))
        o.append(box(60, 132, 104, 182, "#fff3c4", ["放脚", "前面不装板"], 12, stroke="#555", extra='fill-opacity="0.7" stroke-dasharray="6 4"'))
        o.append(box(0, 220, 60, 248, "#9fc79a", ["门口矮橱柜", "高 70"], 13, sw=2))
        o.append(box(60, 203, 104, 248, "#c9a572", sw=2))
        o.append(box(64.5, 205, 99.5, 246.5, "#f4f4f1", ["马桶", "人面朝床 ↓"], 12, extra='stroke-dasharray="5 4"'))
        o.append(t(X(36), Y(189) + 4, "晚上床垫伸出 15", 12, fill="#444"))
        o.append(dh(X(0), X(60), yt, "橱柜宽 60"))
        o.append(dh(X(60), X(104), yt, "马桶凳宽 44"))
        o.append(dv(xl, Y(248), Y(220), "橱柜深 28", True))
        o.append(dv(xl, Y(220), Y(182), "进出口 白天 38", True))
        o.append(dv(X(28), Y(220), Y(197), "晚上 23", True))
        o.append(dv(X(112), Y(203), Y(182), "凳前 白天 21", True))
        o.append(dv(X(70), Y(203), Y(197), "晚上 6"))
        o.append(dv(X(92), Y(248), Y(203), "凳深 45"))
    else:
        o.append(box(0, 132, 44, 182, "#fff3c4", ["放脚", "前面不装板"], 12, stroke="#555", extra='fill-opacity="0.7" stroke-dasharray="6 4"'))
        o.append(box(44, 132, 104, 182, "none", ["床脚下 储物格", "60 × 50 × 高 40"], 12, stroke="#555"))
        o.append(box(0, 203, 44, 248, "#c9a572", sw=2))
        o.append(box(4.5, 205, 39.5, 246.5, "#f4f4f1", ["马桶", "人面朝床 ↓"], 12, extra='stroke-dasharray="5 4"'))
        o.append(box(44, 220, 104, 248, "#9fc79a", ["中间矮橱柜", "高 70"], 13, sw=2))
        o.append(t(X(70), Y(189) + 4, "晚上床垫伸出 15", 12, fill="#444"))
        o.append(dh(X(0), X(44), yt, "马桶凳宽 44"))
        o.append(dh(X(44), X(104), yt, "橱柜宽 60"))
        o.append(dv(xl, Y(248), Y(203), "凳深 45", True))
        o.append(dv(xl, Y(203), Y(182), "进出口 白天 21", True))
        o.append(dv(X(30), Y(203), Y(197), "晚上 6", True))
        o.append(dv(X(96), Y(248), Y(220), "橱柜深 28", True))
        o.append(dv(X(74), Y(220), Y(182), "白天 38"))
        o.append(dv(X(56), Y(220), Y(197), "晚上 23", True))
    o.append(dh(X(104), X(149), yt, "水槽柜宽 45"))
    o.append(ln(X(0), Y(142), X(0), Y(250), "#2e7d32", 7))
    o.append(ln(X(149), Y(142), X(149), Y(250), "#2e7d32", 7))
    o.append(t(X(0) - 12, Y(150), "左门", 14, "end", "#2e7d32", True))
    o.append(t(X(149) + 12, Y(150), "右门", 14, "start", "#2e7d32", True))
    o.append(dv(xl - 50, Y(250), Y(182), "床沿到铁台 68", True))
    o.append(dv(xr, Y(248), Y(182), "水槽柜深 66"))
    o.append(dv(xr + 44, Y(182), Y(132), "床脚段 50"))
    o.append(dh(X(0), X(149), Y(130) + 24, "车内宽 149", False))


def build():
    W, H = 2180, 1260
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 44, "马桶固定在凳子里 + 横着的矮橱柜：两种位置 · 俯视 · 晚上床放平 · 单位厘米", 26, bold=True)]
    plan(o, 220, 130, "G1")
    plan(o, 1250, 130, "G2")
    L = [("G1：橱柜贴着隔墙横放，宽 60、深 28、高 70。进出口白天 38，晚上 23。", 0),
         ("G1：橱柜每加深 1，进出口就少 1。", 0),
         ("G1：人面朝床坐，晚上凳前只剩 6，要掀床垫，膝盖顶床沿。", 1)]
    Rr = [("G2：马桶凳挡在左门口，进出口白天只剩 21，晚上 6，进不了车。", 1),
          ("G2：台阶坑上要加盖板，凳子才放得上去。", 0),
          ("G2：橱柜在中间，宽 60、深 28、高 70，和水槽柜连成一排台面。", 0)]
    for i, (s, red) in enumerate(L):
        o.append(t(80, 1090 + i * 31, "· " + s, 16, "start", RED if red else "#1d1d1d"))
    for i, (s, red) in enumerate(Rr):
        o.append(t(1120, 1090 + i * 31, "· " + s, 16, "start", RED if red else "#1d1d1d"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "front-g-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote front-g-cn.svg")

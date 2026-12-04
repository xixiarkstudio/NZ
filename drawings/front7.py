#!/usr/bin/env python3
"""Two plans: E2 (QQ literal: low floor cabinet at the door, shortened in width) and F (stool next to entry, cabinet joined to sink). cm."""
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

    title = "E2：按你说的 —— 门口落地矮柜，宽度缩短" if v == "E2" else "F：凳子和矮柜对调 —— 我建议这个"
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
    o.append(mt(X(20), Y(240), ["进出口"], 13, "#555"))
    yt = Y(277) - 14
    xl = X(0) - 28
    xr = X(149) + 28
    if v == "E2":
        o.append(box(0, 132, 60, 182, "none", ["床脚下 储物格"], 12, stroke="#555"))
        o.append(box(60, 132, 104, 182, "#fff3c4", ["放脚", "前面不装板"], 12, stroke="#555", extra='fill-opacity="0.7" stroke-dasharray="6 4"'))
        o.append(box(104, 132, 149, 182, "none", ["电池格"], 12, stroke="#555"))
        o.append(t(X(30), Y(189) + 4, "晚上床垫伸出 15", 12, fill="#444"))
        o.append(box(40, 182, 60, 248, "#9fc79a", sw=2))
        o.append(t(X(50), Y(215), "门口矮柜 高 70", 13, bold=True, rot=-90))
        o.append(box(60, 203, 104, 248, "#c9a572", sw=2))
        o.append(box(64.5, 205, 99.5, 246.5, "#f4f4f1", ["马桶", "人面朝床 ↓"], 12, extra='stroke-dasharray="5 4"'))
        o.append(dh(X(0), X(40), yt, "进出口 40"))
        o.append(dh(X(40), X(60), yt, "矮柜 20"))
        o.append(dh(X(60), X(104), yt, "马桶凳 44"))
        o.append(dh(X(104), X(149), yt, "水槽柜 45"))
        o.append(dv(X(112), Y(203), Y(182), "凳前 白天 21", True))
        o.append(dv(X(70), Y(203), Y(197), "晚上 6"))
        o.append(dv(X(30), Y(248), Y(182), "矮柜深 66", True))
        o.append(dv(X(92), Y(248), Y(203), "45"))
    else:
        o.append(box(0, 132, 104, 182, "none", ["床脚下 全部储物（前面装板或抽屉）", "104 × 50 × 高 40"], 12, stroke="#555"))
        o.append(box(104, 132, 149, 182, "none", ["电池格"], 12, stroke="#555"))
        o.append(t(X(72), Y(189) + 4, "晚上床垫伸出 15", 12, fill="#444"))
        o.append(box(0, 171, 16, 235, "#b98b56", extra='fill-opacity="0.6" stroke-dasharray="3 3"'))
        o.append(box(40, 205, 85, 248, "#c9a572", sw=2))
        o.append(box(42, 209, 83.5, 244, "#f4f4f1", ["马桶", "← 人面朝左门"], 12, extra='stroke-dasharray="5 4"'))
        o.append(mt(X(22), Y(220), ["放脚", "40 × 43"], 12, "#555"))
        o.append(box(85, 203, 104, 248, "#9fc79a", sw=2))
        o.append(t(X(94.5), Y(226), "矮柜 高 70", 13, bold=True, rot=-90))
        o.append(dh(X(0), X(40), yt, "进出口 40"))
        o.append(dh(X(40), X(85), yt, "马桶凳 45"))
        o.append(dh(X(85), X(104), yt, "矮柜 19"))
        o.append(dh(X(104), X(149), yt, "水槽柜 45"))
        o.append(dv(X(60), Y(205), Y(182), "凳前 白天 23", True))
        o.append(dv(X(72), Y(205), Y(197), "晚上 8"))
        o.append(dv(X(36), Y(248), Y(205), "凳深 43", True))
        o.append(dv(X(100), Y(248), Y(203), "45", True))
        o.append(t(X(-4), Y(200), "台阶坑加盖板", 12, "end", "#8c6a36", True))
    o.append(ln(X(0), Y(142), X(0), Y(250), "#2e7d32", 7))
    o.append(ln(X(149), Y(142), X(149), Y(250), "#2e7d32", 7))
    o.append(t(X(0) - 12, Y(150), "左门", 14, "end", "#2e7d32", True))
    o.append(t(X(149) + 12, Y(150), "右门", 14, "start", "#2e7d32", True))
    o.append(dv(xl - 30, Y(250), Y(182), "床沿到铁台 68", True))
    o.append(dv(xr, Y(248), Y(182), "水槽柜深 66"))
    o.append(dv(xr + 44, Y(182), Y(132), "床脚段 50"))
    o.append(dh(X(0), X(149), Y(130) + 24, "车内宽 149", False))


def build():
    W, H = 2180, 1260
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 44, "马桶固定在凳子里：两种摆法 · 俯视 · 晚上床放平 · 单位厘米", 26, bold=True)]
    plan(o, 200, 130, "E2")
    plan(o, 1240, 130, "F")
    L = ["E2：进车要留 40 宽，门口矮柜只剩 20 宽（深 66、高 70）。",
         "E2：人面朝床坐，晚上凳前只剩 6，要掀床垫，膝盖顶床沿。",
         "E2：床脚中间一段前面不能装板，那格只能放可推走的箱子。"]
    Rr = ["F：凳子挨着进出口，人面朝左门坐，脚放在门口空地上（40 × 43）。",
          "F：不用掀床垫，不用把脚伸到床下。床脚下 104 宽全部能储物。",
          "F：19 宽的矮柜和水槽柜连成一个 64 宽的橱柜和台面。",
          "F：台阶坑要加盖板，脚才有地方踩。"]
    for i, s in enumerate(L):
        o.append(t(80, 1090 + i * 31, "· " + s, 16, "start"))
    for i, s in enumerate(Rr):
        o.append(t(1120, 1090 + i * 31, "· " + s, 16, "start"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "front-f-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote front-f-cn.svg")

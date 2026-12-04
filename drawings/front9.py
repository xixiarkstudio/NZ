#!/usr/bin/env python3
"""Option H: fixed toilet stool in the middle, toilet turned 90 deg to face the left door; shallow low cabinet along the partition at the door. cm."""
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
    for x0 in (0, 133):
        o.append(box(x0, 171, x0 + 16, 235, "#2b2b2b", extra='fill-opacity="0.8"'))
    o.append(box(0, 130, 149, 182, "#8fa6b8", extra='fill-opacity="0.45"'))
    o.append(ln(X(0), Y(132), X(149), Y(132), "#555", 1))
    o.append(box(0, 132, 104, 182, "none", ["床脚下 全部储物（前面装板或抽屉）", "104 × 50 × 高 40"], 12, stroke="#555"))
    o.append(box(104, 132, 149, 182, "none", ["电池格", "右门外可拿"], 12, stroke="#555"))
    o.append(box(0, 182, 104, 197, "#8fa6b8", extra='fill-opacity="0.3" stroke-dasharray="5 4"'))
    o.append(t(X(80), Y(189) + 4, "晚上床垫伸出 15", 12, fill="#444"))
    o.append(box(0, 248, 149, 250, "#7a5a2c"))
    o.append(box(0, 226, 60, 248, "#9fc79a", ["门口矮橱柜 高 70"], 13, sw=2))
    o.append(box(60, 200, 104, 248, "#c9a572", sw=2))
    o.append(box(61.5, 202, 103, 237, "#f4f4f1", ["马桶", "← 人面朝左门"], 12, extra='stroke-dasharray="5 4"'))
    o.append(t(X(82), Y(242) + 4, "放纸和药水", 11, fill="#444"))
    o.append(f'<ellipse cx="{X(36):.1f}" cy="{Y(210):.1f}" rx="{14*S:.1f}" ry="{11*S:.1f}" fill="#fff3c4" stroke="#b08a2a" stroke-dasharray="5 4"/>')
    o.append(mt(X(36), Y(210), ["脚放这里"], 13))
    o.append(box(104, 182, 149, 248, "#e6d3b3", sw=2))
    o.append(f'<rect x="{X(111):.1f}" y="{Y(244):.1f}" width="{32*S:.1f}" height="{26*S:.1f}" rx="7" fill="#b8c0c6" stroke="#3a3a3a"/>')
    o.append(mt(X(127), Y(231), ["水槽", "下面：水桶"], 12))
    o.append(mt(X(127), Y(198), ["水槽柜 高 70", "柜门朝右门外开"], 12))
    o.append(ln(X(0), Y(142), X(0), Y(250), "#2e7d32", 7))
    o.append(ln(X(149), Y(142), X(149), Y(250), "#2e7d32", 7))
    o.append(t(X(0) - 12, Y(150), "左门", 14, "end", "#2e7d32", True))
    o.append(t(X(149) + 12, Y(150), "右门", 14, "start", "#2e7d32", True))
    xl = X(0) - 28
    o.append(dv(xl, Y(250), Y(248), "2", True))
    o.append(dv(xl, Y(248), Y(226), "橱柜深 22", True))
    o.append(dv(xl, Y(226), Y(182), "进出口 白天 44", True))
    o.append(dv(xl - 44, Y(226), Y(197), "晚上 29", True))
    o.append(dv(xl - 88, Y(250), Y(182), "床沿到铁台 68", True))
    xr = X(149) + 28
    o.append(dv(xr, Y(248), Y(182), "水槽柜深 66"))
    o.append(dv(xr + 44, Y(182), Y(132), "床脚段 50"))
    o.append(dv(X(112), Y(248), Y(200), "凳深 48", True))
    o.append(dv(X(112), Y(200), Y(182), "白天 18", True))
    yt = Y(277) - 14
    o.append(dh(X(0), X(60), yt, "橱柜宽 60"))
    o.append(dh(X(60), X(104), yt, "马桶凳宽 44"))
    o.append(dh(X(104), X(149), yt, "水槽柜宽 45"))
    yb = Y(130) + 22
    o.append(dh(X(0), X(60), yb, "马桶前面到左门 60", False))
    o.append(dh(X(61.5), X(103), yb, "马桶 41.5 × 35", False))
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
    o.append(box(0, 0, 60, 70, "#dcebd8", sw=2))
    o.append(box(0, 68, 60, 70, "#b98b56"))
    o.append(ln(X(30), Z(0), X(30), Z(68), "#3a3a3a", 1.2))
    o.append(mt(X(30), Z(36), ["门口矮橱柜", "两扇门，里面两层搁板", "盘子、碗、杯子、调料、干货"], 12))
    o.append(mt(X(30), Z(97), ["台面上方：墙上挂杆和挂钩", "挂锅、铲勺、抹布"], 12, "#777"))
    o.append(box(60, 0, 104, 35, "#c9a572", ["马桶凳", "上掀盖"], 13, sw=2))
    o.append(box(64, 45, 100, 105, "#cfe6f5", ["隔墙开口", "通驾驶室", "（大小待定）"], 12, extra='stroke-dasharray="6 4"'))
    o.append(box(104, 0, 149, 70, "#e6d3b3", ["水槽柜", "水桶 垃圾桶"], 13, sw=2))
    o.append(box(104, 70, 149, 72, "#b98b56"))
    o.append(box(110, 58, 143, 72, "#b8c0c6", ["水槽"], 11))
    xl = X(0) - 28
    o.append(dv(xl, Z(70), Z(0), "橱柜高 70", True))
    o.append(dv(xl, Z(125), Z(70), "55", True))
    o.append(dv(xl - 44, Z(125), Z(0), "边上车顶 125", True))
    xr = X(149) + 28
    o.append(dv(xr, Z(70), Z(0), "台面 70"))
    o.append(dv(xr, Z(125), Z(72), "53"))
    o.append(dv(X(108), Z(35), Z(0), "凳高 35", True))
    o.append(dv(X(82), Z(130), Z(35), "凳面到车顶 95"))
    zb = Z(0) + 22
    o.append(dh(X(0), X(60), zb, "60", False))
    o.append(dh(X(60), X(104), zb, "44", False))
    o.append(dh(X(104), X(149), zb, "45", False))
    o.append(dh(X(0), X(149), zb + 34, "车内宽 149（70 高处约 140，墙往里收）", False))


def build():
    W, H = 2180, 1290
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 44, "方案 H：马桶凳在中间，马桶转 90 度面朝左门 · 单位厘米", 26, bold=True)]
    plan(o, 230, 130)
    elev(o, 1260, 130)
    notes = [
        ("和 G1 的位置一样，只改一件事：马桶在凳子里转 90 度，人面朝左门坐，脚放在门口的空地上。", 1),
        ("晚上不用掀床垫，脚不用伸到床下。床脚下 104 宽全部能储物，前面可以装板或抽屉。", 0),
        ("马桶固定在凳子箱底，不用滑轨。凳子宽 44、深 48、高 35，上面掀盖，白天当凳子。", 0),
        ("门口矮橱柜：宽 60、深 22、高 70。做 22 是为了不挡膝盖；做到 28 也行，坐马桶时腿要往床那边斜一点。", 0),
        ("进出口白天 44，晚上 29。台阶坑不用加盖板，鞋照旧放坑里。", 0),
        ("水槽柜朝车里那面被凳子挡住，柜门朝右门外开。", 0),
    ]
    for i, (s, red) in enumerate(notes):
        o.append(t(90, 1090 + i * 31, "· " + s, 16, "start", RED if red else "#1d1d1d"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "front-h-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote front-h-cn.svg")

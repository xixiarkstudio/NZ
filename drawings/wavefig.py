#!/usr/bin/env python3
"""Figure 9: three wave designs for the fridge side panel R1 (57 x 83 blank). cm."""
import os, math
from final1 import r1_pts, V, head, poly, t, RED, BEN, OUT

A = [(91.5, 25), (91.2, 35), (90, 45), (88.4, 55), (87.6, 63), (88, 70), (90, 75.5), (94, 78.5), (100, 79.3), (107, 79), (114, 79.6),
     (121, 81.2), (128, 82.6), (134, 83), (139, 82.2), (142.5, 80.3), (144.5, 78)]
B = [(91.5, 30), (91.3, 40), (89.5, 50), (87.8, 58), (87.6, 64), (88.6, 70), (90.5, 75), (93, 79.5), (97, 82.3), (102, 83), (107, 82),
     (112, 79.6), (116.5, 78), (121, 78.6), (126, 80.8), (131, 82.6), (136, 83), (140.5, 81.8), (143.3, 79.5), (144.5, 77.5)]
C = [(91.5, 22), (91.3, 30), (90.4, 36), (88.5, 41), (87.5, 46), (88.3, 51), (90.3, 56), (88.3, 61), (87.5, 66), (88.5, 71), (90.8, 75), (93, 79.5)] \
    + [(x, 81 + 2 * math.cos(2 * math.pi * (x - 98) / 18)) for x in range(95, 144, 3)] + [(144.5, 79)]
OPTS = [("A 一道长浪", "上边一个大浪头，偏右；左边一道缓缓的 S 弯", A),
        ("B 两个浪", "上边两个浪头、中间一个谷；左边一个鼓包", B),
        ("C 云朵边", "上边三个小浪头；左边两个鼓包", C)]


def fig():
    W, H = 2000, 900
    o = head(W, H, "图 9 · 冰箱罩板 R1 的波浪：三个样子选一个 · 单位厘米",
             "都用店里裁的 57 × 83 方板。右边和下边是直的。白色方格每格 5。下半截都是 53 宽，不挡马桶。")
    for i, (name, sub, P) in enumerate(OPTS):
        v = V(o, 150 + i * 640, 150, 7.2, 82, 92)
        o.append(t(v.A(116), 128, name, 22, bold=True))
        o.append(t(v.A(116), 152, sub, 14, fill="#444"))
        o.append(poly([(v.A(x), v.B(z)) for x, z in r1_pts(P)], BEN, stroke="#3a3a3a", sw=2.5))
        for k in range(12):
            gx = 87.5 + 5 * k
            v.line(gx, 0, gx, 85, "#ffffff", 0.8)
            if k % 2 == 0:
                v.text(gx, 86.5, str(5 * k), 11, fill="#555")
        for k in range(18):
            v.line(87.5, 5 * k, 144.5, 5 * k, "#ffffff", 0.8)
            if k % 2 == 0:
                v.text(146, 5 * k, str(5 * k), 11, "start", "#555", dy=4)
        v.box(87.5, 0, 144.5, 83, "none", stroke="#555", extra='stroke-dasharray="6 4"')
        v.line(91.5, 75, 144.5, 75, "#3a2a10", 1.5, dash="6 4")
        v.text(120, 72, "台面高 75", 11, fill="#3a2a10")
        v.line(82, 0, 150, 0, sw=3)
        v.H(87.5, 144.5, 0, "板宽 57", off=34, up=False)
        v.H(91.5, 144.5, 0, "下半截 53", off=14, up=False, size=11)
        v.Vd(87.5, 0, 83, "板高 83", off=-14, left=True)
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    open(os.path.join(OUT, "build-9-wave-cn.svg"), "w").write(fig())
    print("ok")

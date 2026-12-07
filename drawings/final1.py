#!/usr/bin/env python3
"""Layout I2, build drawings: cabinets, bed, overall. All dimensions in cm.
x from left wall, y from rear edge of ply floor toward the cab, z up from floor."""
import os, math
from front2 import t, mt, r, ln, FONT, RED
from front4 import dh, dv, BLUE

OUT = os.path.dirname(os.path.abspath(__file__))
PLY18, PLY12, BEN, MAT, GREY = "#d9b98a", "#efe0c4", "#b98b56", "#8fa6b8", "#8d8d8d"
CUSH, CUSH2, EXIST = "#d98f6c", "#e7b49b", "#e9dcc3"


def poly(pts, fill, stroke="#3a3a3a", sw=1.3, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


class V:
    """A view: a = horizontal model axis, b = vertical model axis (up)."""
    def __init__(self, o, ox, oy, S, a0, b1, flip=None):
        self.o, self.ox, self.oy, self.S, self.a0, self.b1, self.flip = o, ox, oy, S, a0, b1, flip

    def A(self, a):
        if self.flip is not None:
            return self.ox + (self.flip - a) * self.S
        return self.ox + (a - self.a0) * self.S

    def B(self, b):
        return self.oy + (self.b1 - b) * self.S

    def box(self, a0, b0, a1, b1, fill, lab=None, size=12, **kw):
        s = r(min(self.A(a0), self.A(a1)), self.B(b1), (a1 - a0) * self.S, (b1 - b0) * self.S, fill, **kw)
        if lab:
            s += mt(self.A((a0 + a1) / 2), self.B((b0 + b1) / 2), lab, size)
        self.o.append(s)

    def line(self, a0, b0, a1, b1, col="#3a3a3a", sw=1.5, dash=None):
        s = ln(self.A(a0), self.B(b0), self.A(a1), self.B(b1), col, sw)
        if dash:
            s = s.replace("/>", f' stroke-dasharray="{dash}"/>')
        self.o.append(s)

    def H(self, a0, a1, b, label, off=0, up=True, col=RED, size=13):
        self.o.append(dh(self.A(a0), self.A(a1), self.B(b) + off, label, up, col, size))

    def Vd(self, a, b0, b1, label, off=0, left=False, col=RED, size=13):
        if self.flip is not None:
            off, left = -off, not left
        self.o.append(dv(self.A(a) + off, self.B(b1), self.B(b0), label, left, col, size))

    def text(self, a, b, s, size=12, anchor="middle", fill="#1d1d1d", bold=False, dx=0, dy=0, rot=None):
        self.o.append(t(self.A(a) + dx, self.B(b) + dy, s, size, anchor, fill, bold, rot))

    def note(self, a, b, lines, size=12, fill="#1d1d1d"):
        self.o.append(mt(self.A(a), self.B(b), lines, size, fill))


def rpath(v, pts, radii, fill, stroke="#3a3a3a", sw=1.3, extra=""):
    """Polygon in model coords with per-corner fillet radii (model units)."""
    import math as _m
    n = len(pts); d = []
    P = [(v.A(x), v.B(y)) for x, y in pts]
    for i in range(n):
        p0, p1, p2 = P[i - 1], P[i], P[(i + 1) % n]
        rr = radii[i] * v.S
        if rr <= 0:
            d.append(("L", p1)); continue
        def unit(a, b):
            l = _m.hypot(b[0] - a[0], b[1] - a[1]); return ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
        u1, u2 = unit(p1, p0), unit(p1, p2)
        a1 = (p1[0] + u1[0] * rr, p1[1] + u1[1] * rr); a2 = (p1[0] + u2[0] * rr, p1[1] + u2[1] * rr)
        cr = (u1[0] * u2[1] - u1[1] * u2[0])
        d.append(("L", a1)); d.append(("A", a2, rr, 1 if cr < 0 else 0))
    s = f"M {d[0][1][0]:.1f} {d[0][1][1]:.1f} "
    for it in d[1:] + d[:1]:
        if it[0] == "L":
            s += f"L {it[1][0]:.1f} {it[1][1]:.1f} "
        else:
            s += f"A {it[2]:.1f} {it[2]:.1f} 0 0 {it[3]} {it[1][0]:.1f} {it[1][1]:.1f} "
    return f'<path d="{s}Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def r1_pts(P=None):
    """Fridge side panel R1 outline (model x, z): straight right edge and bottom, wavy top and left (QQ's sketch)."""
    P = P or [(91.5, 30), (91.3, 40), (89.5, 50), (87.8, 58), (87.6, 64), (88.6, 70), (90.5, 75), (92.6, 78.6), (95.5, 80.3), (99, 80),
              (103, 79.2), (107, 79.8), (111, 81.6), (115, 82.8), (118, 83), (121, 82.7), (125, 81.4), (129, 79.8), (133, 79), (137, 79.4),
              (140.5, 79.9), (142.8, 79), (144.1, 77.2), (144.5, 74.5)]
    Q = [P[0]] + P + [P[-1]]
    out = [(91.5, 0.3)]
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        for k in range(8):
            u = k / 8
            c = [0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u * u
                        + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u ** 3) for j in (0, 1)]
            out.append((max(87.5, min(144.5, c[0])), min(83, c[1])))
    return out + [P[-1], (144.5, 0.3)]


def head(W, H, title, sub):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
            f'<rect width="{W}" height="{H}" fill="#fff"/>', t(W / 2, 42, title, 26, bold=True), t(W / 2, 72, sub, 15, fill="#444")]


def table(o, x, y, title, rows, widths, size=14, lh=27):
    o.append(t(x, y, title, 18, "start", bold=True))
    y += 14
    tw = sum(widths)
    for i, row in enumerate(rows):
        yy = y + i * lh
        o.append(r(x, yy, tw, lh, "#f1ede4" if i == 0 else ("#fff" if i % 2 else "#faf8f3"), stroke="#bbb", sw=0.8))
        cx = x
        for j, c in enumerate(row):
            col = RED if (isinstance(c, str) and c.startswith("!")) else "#1d1d1d"
            c = c[1:] if isinstance(c, str) and c.startswith("!") else c
            o.append(t(cx + 7, yy + lh * 0.68, str(c), size, "start", col, i == 0))
            cx += widths[j]
    return y + len(rows) * lh


# ---------------------------------------------------------------- cabinets
def cabinets():
    W, H = 2850, 2680
    o = head(W, H, "图 1 / 3 · 橱柜一排 + 隔墙 + 冰箱 · 单位厘米",
             "18 = 18 毫米胶合板（深色），12 = 12 毫米胶合板（浅色）。红色 = 尺寸。标“现场”的要到车里比着量。")
    # ---- front elevation
    v = V(o, 150, 150, 6.2, -6, 132)
    o.append(t(v.A(74.5), 122, "① 正面（坐在床上往车头看）", 19, bold=True))
    o.append(poly([(v.A(0), v.B(0)), (v.A(4.5), v.B(70)), (v.A(7.5), v.B(125)), (v.A(74.5), v.B(130)), (v.A(141.5), v.B(125)),
                   (v.A(144.5), v.B(70)), (v.A(149), v.B(0))], "#f6f4ef", stroke="#6b6b6b", sw=2.5))
    for a0 in (0, 133):
        v.box(a0, -25.5, a0 + 16, 0, "#cfcfcf", stroke="#6b6b6b")
    v.text(-14, -12, "左台阶坑", 11, "end")
    v.text(152, -12, "右台阶坑", 11, "start")
    v.box(0, 70, 149, 120, PLY12, extra='fill-opacity="0.55"', stroke="#a08a63")
    o.append(f'<ellipse cx="{v.A(78):.1f}" cy="{v.B(91):.1f}" rx="{22*v.S:.1f}" ry="{13*v.S:.1f}" fill="#cfe6f5" stroke="#3a3a3a" stroke-width="1.5" stroke-dasharray="6 4"/>')
    v.note(78, 91, ["椭圆开口 44 × 26", "通驾驶室"], 12)
    v.box(33.5, 106, 101, 108.6, BEN)
    v.box(7.5, 94.4, 33.5, 97, BEN)
    for k in range(4):
        cx = 11 + k * 6.4
        v.box(cx - 3, 97, cx + 3, 119, "#b7a98a", extra='stroke-dasharray="3 2" fill-opacity="0.6"')
    v.box(7.5, 94.4, 33.5, 100, "#c9a572", extra='fill-opacity="0.85"')
    v.box(7.5, 106, 101, 112.6, "#c9a572", extra='fill-opacity="0.85"')
    for cx in tuple(36.5 + k * 5.6 for k in range(12)):
        v.box(cx - 2.5, 108.6, cx + 2.5, 119.6, "#9fb7a0", extra='stroke-dasharray="3 2" fill-opacity="0.5"')
    v.note(20.5, 90.5, ["加高段：4 个高瓶（Ø6 × 高 22）", "底板离地 94.4，宽 26"], 11, RED)
    v.note(76, 115.5, ["调料架 S1：矮瓶约 12 个（Ø5 × 高 11 估）"], 11)
    v.text(42, 79.5, "隔墙 P1（12）149 × 120，两边按车身现场修", 11)
    # carcass
    v.box(4.5, -25.5, 6.3, 72.4, PLY18)
    v.box(142.7, -25.5, 144.5, 72.4, PLY18)
    v.box(55.0, 0, 56.8, 72.4, PLY18)
    v.box(6.3, 0, 22.5, 72.4, PLY18, extra='fill-opacity="0.4"')
    v.box(104.1, 0, 105.9, 72.4, PLY18)
    v.box(4.5, 72.4, 144.5, 75, BEN)
    # doors
    for (a0, a1, b0, b1, lab) in ((17.7, 36.7, 0.8, 72.1, "门"), (36.9, 55.9, 0.8, 72.1, "门"), (56.1, 74.6, 0.8, 64.2, "门"),
                                  (74.8, 93.3, 0.8, 64.2, "门"), (56.1, 93.3, 64.5, 72.1, "抽屉"), (105.1, 144.4, 0.3, 72.1, "前板")):
        v.box(a0, b0, a1, b1, PLY12, extra='fill-opacity="0.85"')
    v.note(12, 40, ["K13", "固定"], 10)
    v.text(74.5, -21, "柜身、门、衣柜都是直角，露在外面的棱用砂纸磨圆（约 R0.5）。台面左前角磨小圆角 R1，内角 R6，靠床那头直角。金色圆点 = 按钮锁。", 12, fill="#7a5a2c")
    v.note(27.2, 26, ["水槽柜", "折叠门", "左片 19", "按钮锁扣 K13"], 12)
    v.note(46.4, 26, ["右片 19", "合页在 K3", "往右折"], 12)
    o.append(f'<circle cx="{v.A(20.0):.1f}" cy="{v.B(55):.1f}" r="7" fill="#c9a227" stroke="#3a3a3a" stroke-width="1.5"/>')
    v.note(65.3, 26, ["中间柜", "对开门", "左扇 18.5 × 63.4", "合页在 K3"], 12)
    v.note(84, 26, ["锅 碗", "右扇 18.5 × 63.4", "合页在 K12"], 12)
    for zz in (8, 34, 60):
        v.box(92.7, zz - 2.5, 93.3, zz + 2.5, "#555")
        v.box(56.0, zz - 2.5, 56.6, zz + 2.5, "#555")
        v.box(55.2, zz - 2.5, 55.8, zz + 2.5, "#555")
        v.box(36.5, zz - 2.5, 37.1, zz + 2.5, "#555")
    v.text(63, 68, "抽屉 D2", 11)
    for lx, lz in ((72.6, 59), (76.8, 59), (74.7, 68.3)):
        o.append(f'<circle cx="{v.A(lx):.1f}" cy="{v.B(lz):.1f}" r="7" fill="#c9a227" stroke="#3a3a3a" stroke-width="1.5"/>')
    v.box(12.7, 60, 42.7, 75, "#b8c0c6", ["圆水槽 Ø30 深 15（已买）"], 11, extra='fill-opacity="0.7" stroke-dasharray="4 3"')
    v.line(46, 75, 46, 97, "#1565c0", 3, dash="5 3")
    v.line(46, 97, 34.5, 97, "#1565c0", 3, dash="5 3")
    v.text(48, 85, "手压泵水龙头", 11, "start", "#1565c0")
    v.text(48, 81.5, "在水槽右后方", 11, "start", "#1565c0")
    v.box(93.5, 0, 147.5, 1.8, PLY18)
    v.box(93.5, 72.4, 144.5, 75, BEN)
    o.append(poly([(v.A(x_), v.B(z_)) for x_, z_ in r1_pts()], "#f0e2c8", stroke="#3a3a3a", sw=2, extra='fill-opacity="0.92"'))
    v.text(118, 60, "R1 上边和左边锯成大波浪（见图 8-4）", 12, fill=RED)
    v.box(93.5, 0.3, 144.5, 72.4, "none", ["冰箱罩侧板 R1（坐在床上看到的是这块板）", "冰箱在它后面，门朝左（朝过道）", "冰箱最大 38 宽 × 53 深 × 53.5 高", "右格（电池）：从右门开端板的门拿"], 12, sw=0.01, stroke="none")
    v.line(105, 72.4, 105, 75, RED, 3)
    v.box(101, 75, 102.2, 122, PLY12)
    v.box(139.8, 75, 141, 122, PLY12)
    v.box(101, 120.8, 141, 122, PLY12)
    v.box(102.2, 95.4, 139.8, 96.6, PLY12, extra='stroke-dasharray="4 3"')
    v.box(101.2, 75.3, 140.8, 120.6, "#e8d5b0", ["衣柜门 W5", "39.6 × 45.3", "合页在右"], 12, extra='fill-opacity="0.85"')
    o.append(f'<circle cx="{v.A(103.7):.1f}" cy="{v.B(95.5):.1f}" r="7" fill="#c9a227" stroke="#3a3a3a" stroke-width="1.5"/>')
    v.H(101, 141, 122, "衣柜 40", off=-12)
    v.Vd(141, 75, 122, "47", off=14)
    # flap table
    v.box(-40.5, 73.2, 4.5, 75, BEN, extra='stroke-dasharray="6 4" fill-opacity="0.5"')
    v.text(-18, 79, "翻板桌 K4 45 × 36.5", 12)
    # dims
    v.H(4.5, 144.5, -25.5, "台面 K1 宽 140", off=74, up=False, size=14)
    v.H(6.3, 55.0, -25.5, "净 48.7", off=14, up=False)
    v.H(56.8, 104.1, -25.5, "净 47.3", off=14, up=False)
    v.H(105.9, 142.7, -25.5, "净 36.8", off=14, up=False)
    v.H(0, 4.5, -25.5, "4.5", off=44, up=False)
    v.H(4.5, 55.9, -25.5, "51.4", off=44, up=False)
    v.H(55.9, 105, -25.5, "49.1", off=44, up=False)
    v.H(105, 144.5, -25.5, "39.5", off=44, up=False)
    v.H(144.5, 149, -25.5, "4.5", off=44, up=False)
    v.H(0, 149, -25.5, "车内宽 149（地板处）；70 高处约 140，75 高处约 139.5", off=104, up=False, size=14)
    v.Vd(0, 0, 75, "台面上皮 75", off=-40, left=True)
    v.Vd(0, 0, 72.4, "竖板 72.4", off=-78, left=True)
    v.Vd(0, -25.5, 0, "坑深 25.5", off=-40, left=True)
    v.Vd(0, -25.5, 72.4, "端板 K2 总高 97.9", off=-116, left=True)
    v.Vd(149, 0, 83, "R1 高 83", off=22)
    v.H(91.5, 144.5, 0, "R1 下半截宽 53（上面最宽 57）", off=-10)
    v.Vd(149, 75, 120, "隔墙露出 45", off=22)
    v.Vd(149, 0, 120, "隔墙 P1 高 120", off=64)
    v.Vd(149, 0, 125, "车顶（边）125", off=106, col="#555")
    v.Vd(100, 78, 104, "26", off=10)
    v.Vd(7.5, 106, 120, "调料架 106–120", off=-8, left=True, size=11)
    v.H(56, 100, 78, "44", off=16, up=False)
    v.Vd(56, 75, 78, "3", off=-12, left=True)
    v.H(12.7, 42.7, 60, "Ø30", off=14, up=False)
    v.Vd(12.7, 60, 75, "15", off=-10, left=True)
    v.text(74.5, 127, "车顶（中）130", 11, fill="#555", dy=-4)

    # ---- plan
    p = V(o, 1330, 150, 6.2, -50, 256)
    o.append(t(p.A(60), 122, "② 俯视", 19, bold=True))
    p.box(0, 164, 149, 256, "#f6f4ef", stroke="#6b6b6b", sw=2.5)
    p.box(0, 250, 149, 256, GREY, ["铁台"], 11, extra='fill-opacity="0.45"')
    p.box(0, 171, 16, 235, "#cfcfcf", stroke="#6b6b6b")
    p.box(133, 171, 149, 235, "#cfcfcf", stroke="#6b6b6b")
    p.box(0, 164, 149, 170, MAT, extra='fill-opacity="0.4"')
    p.text(52, 166, "床脚（座位箱）前沿 y = 170", 11)
    p.box(0, 248.8, 149, 250, PLY12, stroke="#7a5a2c", sw=2)
    o.append(rpath(p, [(4.5, 248.8), (4.5, 209.8), (91.5, 209.8), (91.5, 171.2), (144.5, 171.2), (144.5, 248.8)], [0, 1, 6, 0, 0, 0], BEN, extra='fill-opacity="0.5"'))
    p.box(4.5, 210.8, 6.3, 248.8, PLY18)
    p.box(6.3, 210.8, 22.5, 212.6, PLY18)
    p.box(142.7, 210.8, 144.5, 248.8, PLY18)
    p.box(17.7, 209.6, 36.7, 210.8, PLY12)
    p.box(36.9, 209.6, 55.9, 210.8, PLY12)
    p.text(36.8, 207.5, "折叠门 2 × 19", 10)
    p.box(52.4, 190.6, 55.0, 209.6, "none", stroke=BLUE, sw=1.5, extra='stroke-dasharray="4 3"')
    p.text(51.8, 201, "水槽柜的门折好后贴在 K3 左边 →", 9, "end", BLUE)
    p.Vd(4.5, 210.8, 248.8, "端板 38（翻板桌合页）", off=-60, left=True)
    for a in (55.0, 104.1):
        p.box(a, 210.8, a + 1.8, 248.8, PLY18)
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{15*p.S:.1f}" fill="#b8c0c6" stroke="#3a3a3a" stroke-width="1.5"/>')
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{2*p.S:.1f}" fill="#777"/>')
    p.text(27.7, 223, "圆水槽 Ø30（已买）", 11)
    o.append(f'<circle cx="{p.A(46):.1f}" cy="{p.B(243.5):.1f}" r="{1.6*p.S:.1f}" fill="#1565c0" stroke="#0d3c7a"/>')
    p.text(58, 246.3, "← 手压泵水龙头孔约 Ø3.2（到货按实物），中心离 K3 9、离隔墙 5.3", 10, "start", "#1565c0", dy=4)
    p.H(12.7, 42.7, 214, "Ø30", off=8, up=False)
    p.Vd(4.5, 229.3, 248.8, "中心离隔墙 19.5", off=-6, left=True)
    p.H(4.5, 27.7, 229.3, "23.2", off=-4)
    p.note(26, 188, ["台面 L 形，两块拼（缝在冰箱上方，顺木纹）", "左前角磨小圆角 R1、内角 R6；靠床那头直角，顶着 R1"], 11)
    p.line(91.5, 209.8, 144.5, 209.8, RED, 2, dash="6 4")
    p.text(118, 206.5, "拼缝", 10, fill=RED)
    p.note(77.5, 231, ["台面 K1（26 相思木）", "140 × 39 + 冰箱上 53 × 38.6"], 13)
    o.append(rpath(p, [(101, 248.8), (101, 210.8), (141, 210.8), (141, 248.8)], [0, 0, 0, 0], "none", stroke="#7a5a2c", sw=2.5, extra='stroke-dasharray="7 4"'))
    p.note(124, 222, ["上面：衣柜 40 × 38 × 47", "直角，一扇门，合页在右"], 11)
    p.box(144.5, 212.8, 146.5, 246.8, "#c0392b", extra='fill-opacity="0.6"')
    p.text(143, 243, "端板开门 K10 →", 11, "end", RED)
    # fridge
    p.box(87.5, 169.4, 144.5, 171.2, BEN, ["R1（上半截最宽 57）"], 9)
    p.box(93.5, 171.2, 147.5, 209.2, PLY18, extra='fill-opacity="0.5"')
    p.box(93.5, 171.2, 146.5, 209.2, "#dfe6ea", ["冰箱（在台面下面）", "最大 53 × 38", "门 →（朝左开）"], 12, sw=2, extra='fill-opacity="0.8"')
    o.append(f'<path d="M {p.A(93.5):.1f} {p.B(171.2):.1f} A {38*p.S:.1f} {38*p.S:.1f} 0 0 0 {p.A(55.5):.1f} {p.B(209.2):.1f}" fill="none" stroke="#1565c0" stroke-width="1.5" stroke-dasharray="5 4"/>')
    p.line(93.5, 209.2, 55.5, 209.2, "#1565c0", 3)
    p.text(30, 196, "冰箱门开 90°（合页靠柜子）", 11, fill="#1565c0")
    p.box(49, 169, 92.4, 205, "#f4f4f1", ["马桶拉出来（用的时候）", "人面朝左，脚放水槽前面"], 11, extra='stroke-dasharray="5 4" fill-opacity="0.6"')
    p.box(-40.5, 210.8, 4.5, 248.8, BEN, ["翻板桌 K4", "45 × 36.5", "（合页装在左端板上）"], 11, extra='stroke-dasharray="6 4" fill-opacity="0.45"')
    for a in (0, 149):
        p.line(a, 164, a, 250, "#2e7d32", 7)
    p.text(0, 160, "左门", 13, fill="#2e7d32", bold=True, dy=4)
    p.text(149, 160, "右门", 13, fill="#2e7d32", bold=True, dy=4)
    p.Vd(149, 248.8, 250, "隔墙 1.2", off=24)
    p.Vd(149, 209.8, 248.8, "台面深 39", off=24)
    p.Vd(149, 171.2, 209.2, "冰箱宽 38", off=24)
    p.Vd(149, 210.8, 248.8, "竖板深 38", off=66)
    p.Vd(149, 171, 235, "台阶坑 64", off=66, col="#555")
    p.Vd(-50, 170, 209.8, "过道（进出口）40", off=30, left=True)
    p.Vd(-50, 170, 250, "床架前沿到铁台 80", off=-8, left=True)
    p.H(91.5, 144.5, 164, "台面转角段 53", off=22, up=False)
    p.Vd(91.5, 171.2, 209.8, "38.6", off=-6, left=True)
    p.H(0, 93.5, 164, "过道长 93.5", off=22, up=False)
    p.H(0, 16, 164, "坑宽 16", off=50, up=False, col="#555")
    p.H(4.5, 144.5, 256, "140", off=-10)

    # ---- side sections
    s = V(o, 250, 1500, 5.4, 164, 132, flip=280)
    o.append(t(s.A(215), 1468, "③ 侧面剖开：水槽柜（从左门外看：铁台在左，过道在右）", 19, bold=True))
    s.line(164, 0, 171, 0, sw=3)
    s.line(235, 0, 277, 0, sw=3)
    s.box(171, -25.5, 235, 0, "#cfcfcf", ["左台阶坑 64 × 16 × 深 25.5"], 11, stroke="#6b6b6b")
    s.box(250, 0, 277, 30, GREY, ["铁台", "高 30"], 11, extra='fill-opacity="0.45"')
    s.box(248.8, 0, 250, 120, PLY12, stroke="#7a5a2c")
    o.append(poly([(s.A(210.8), s.B(-25.5)), (s.A(235), s.B(-25.5)), (s.A(235), s.B(0)), (s.A(248.8), s.B(0)),
                   (s.A(248.8), s.B(72.4)), (s.A(210.8), s.B(72.4))], PLY18, extra='fill-opacity="0.8"'))
    s.box(209.8, 72.4, 248.8, 75, BEN)
    s.note(228, 38, ["端板 K2（18）", "左右各一块", "下面一截站在坑底"], 12)
    s.box(164, 32.5, 170, 34.3, "#c9a572")
    s.text(167, 39, "座位盖", 11)
    s.Vd(210.8, 0, 72.4, "72.4", off=-12, left=True)
    s.Vd(210.8, -25.5, 0, "25.5", off=-12, left=True)
    s.H(210.8, 248.8, -25.5, "38", off=20, up=False)
    s.H(210.8, 235, -25.5, "站在坑里 24.2", off=48, up=False)
    s.H(235, 248.8, -25.5, "缺口 13.8", off=76, up=False)
    s.H(209.8, 248.8, 75, "台面 39（前面伸出 1）", off=-10)
    s.Vd(250, 0, 120, "隔墙 120", off=160)
    s.H(170, 209.8, 34, "过道 40", off=0)

    s2 = V(o, 1000, 1500, 5.4, 164, 132)
    o.append(t(s2.A(215), 1468, "④ 侧面剖开：冰箱和右格（从右门外看：过道在左，铁台在右）", 19, bold=True))
    s2.line(164, 0, 171, 0, sw=3)
    s2.line(235, 0, 277, 0, sw=3)
    s2.box(171, -25.5, 235, 0, "#cfcfcf", stroke="#6b6b6b")
    s2.box(250, 0, 277, 30, GREY, ["铁台"], 11, extra='fill-opacity="0.45"')
    s2.box(248.8, 0, 250, 120, PLY12, stroke="#7a5a2c")
    o.append(poly([(s2.A(210.8), s2.B(-25.5)), (s2.A(235), s2.B(-25.5)), (s2.A(235), s2.B(0)), (s2.A(248.8), s2.B(0)),
                   (s2.A(248.8), s2.B(72.4)), (s2.A(210.8), s2.B(72.4))], PLY18, extra='fill-opacity="0.45"'))
    s2.box(209.8, 72.4, 248.8, 75, BEN)
    s2.box(209.6, 0.3, 210.8, 72.1, PLY12)
    s2.box(210.8, 42, 248.8, 43.2, PLY12)
    s2.text(230, 47.5, "隔板 K6（12）活动的", 11)
    s2.note(230, 57, ["上柜"], 12)
    s2.box(212.8, 2, 246.8, 66, "none", stroke=RED, sw=2.5, extra='stroke-dasharray="8 5"')
    s2.text(229.8, 62, "端板 K2 开口 34 × 64（门 K10 从右门开）", 10, fill=RED)
    s2.box(210.8, 75, 248.8, 76.2, PLY12)
    s2.box(210.8, 120.8, 248.8, 122, PLY12)
    s2.box(209.6, 75.3, 210.8, 120.6, PLY12)
    s2.box(210.8, 95.4, 248.8, 96.6, PLY12, extra='stroke-dasharray="4 3"')
    s2.note(230, 108, ["衣柜", "叠放衣服"], 12)
    s2.note(230, 83, ["活动隔板"], 10)
    s2.Vd(250, 75, 122, "衣柜 47", off=110)
    s2.Vd(250, 122, 125, "到车顶约 3", off=110, col="#555")
    s2.box(210.8, 0, 248.8, 1.8, PLY18)
    s2.note(230, 20, ["电池"], 12)
    s2.text(230, 4.5, "底板 K7", 9)
    # fridge
    s2.box(171.2, 0, 209.2, 1.8, PLY18)
    s2.box(169.4, 0, 171.2, 83, BEN)
    s2.box(171.2, 1.8, 209.2, 55.3, "#dfe6ea", ["冰箱 UCF44", "宽 38 × 高 53.5", "（侧面）"], 12, sw=2)
    s2.box(171.2, 72.4, 209.8, 75, BEN)
    s2.box(171.2, 55.3, 209.6, 72.4, "none", stroke="#555", extra='stroke-dasharray="3 3"')
    s2.text(190.4, 61.5, "R4 通风前框（开孔）", 10)
    s2.text(189, 77.5, "台面转角段", 10)
    s2.box(176, -25.5, 177.8, 0, PLY18)
    s2.box(203, -25.5, 204.8, 0, PLY18)
    s2.text(190, -13, "R3 两条腿托住底板", 11)
    s2.box(164, 32.5, 170, 34.3, "#c9a572")
    s2.box(152, 42, 170, 54, MAT, extra='fill-opacity="0.5" stroke-dasharray="4 3"')
    s2.text(160, 58, "床垫被挡板顶回去", 11, dy=-4)
    s2.Vd(170, 0, 83, "R1 高 83（比台面高 8）", off=-14, left=True)
    s2.Vd(209.2, 0, 55.3, "冰箱顶 55.3", off=-4, left=True)
    s2.Vd(209.2, 0, 1.8, "底板 1.8", off=50)
    s2.H(171.2, 209.2, 0, "底板 R2 深 38", off=18, up=False)
    s2.H(171.2, 209.2, 55.3, "冰箱 38", off=-14)
    s2.H(209.2, 209.6, 55.3, "0.4", off=-10)
    s2.Vd(250, 43.2, 72.4, "29.2", off=160)
    s2.Vd(250, 0, 42, "42", off=160)

    # ---- parts
    rows = [["编号", "名称", "板厚", "尺寸（厘米）", "块数", "说明"],
            ["K1", "台面（L 形）", "26 相思木", "140×39 + 53×38.6", "2 块拼", "!棕色相思木 2200×600×26 裁两块胶拼，缝下垫板条；左前角砂纸磨小圆角 R1、内角 R6（曲线锯）、靠床那头直角；水槽孔按实物画"],
            ["K2", "端板（左、右）", "18", "38 × 97.9", "2", "后下角锯掉 13.8 × 25.5；下截站在台阶坑底；左边那块装翻板桌合页，右边那块开 K10 的口"],
            ["K13", "水槽柜门柱（固定）", "18", "16.2 × 72.4", "1", "!x 6.3–22.5，夹在左端板和门之间，跟竖板前边齐平；下端立在坑盖 K14 上；门挡 + 按钮锁的锁舌扣在这里"],
            ["K14", "坑盖板（柜内）", "18", "9.7 × 24.2", "1", "盖住柜里那截台阶坑，跟地板齐平；长方形，不用锯角；滑板轮子从上面过"],
            ["K15", "桶滑板", "12", "按桶底（约 23 × 29）", "2", "四个万向轮（估高 3.2）；不比桶大"],
            ["K16", "挡条", "18", "47 × 6", "1", "横在两块滑板前面；右头搭扣扣在 K3，左头插销插进 K14"],
            ["K3", "中间竖板", "18", "38 × 72.4", "2", "!K3 在 x 55（按两个桶实物比着定）；x 55 那块开清水管孔（离地约 58）；木条 + 螺丝，不上胶"],
            ["K4", "翻板桌", "18 相思木", "45 × 36.5", "1", "!和 R1 同一块棕色相思木 1200×600×18；装在左端板外面，配折叠支架；六面刷漆"],
            ["K5a", "水槽柜折叠门", "12", "19 × 71.3", "2", "!两片用合页连成折叠门；右片合页装在 K3，往右折；左片装按钮锁，扣在 K13"],
            ["K5b", "中间柜对开门", "12", "18.5 × 63.4", "2", "!在抽屉下面。两扇各开各的：左扇合页在 K3，右扇合页在 K12（挨着冰箱，只能开到约 90°）；每扇一把按钮锁，装在中缝上角，扣在横条 D3 上"],
            ["D1", "抽屉板（就一块板）", "12 余料", "35 × 31", "1", "!不做侧板、不用滑轨。前面钉面板 D2；两边夹在上下木条 D4 中间推拉，木条上擦蜡；板上面到台面底净高 6；两边各留 0.3。板底后面拧一个小木块，拉到头碰到横条 D3，不会掉。里面卡餐具盒的木方以后比着加"],
            ["D2", "抽屉面板（露在外面）", "12", "37.2 × 7.6", "1", "!整块，12 mm 第 2 张裁；离地 64.5–72.1，和下面两扇门一样宽；钉在抽屉板前边；中间一把按钮锁，扣在台面底下的小木块上（位置等锁到货比着定）"],
            ["D3", "横条（门和抽屉之间）", "18 余料", "35.6 × 4", "1", "!平放（厚 1.8 朝上下），横在 K3 和 K12 之间，离地 63.4–65.2，跟竖板前边齐平；抽屉板从它上面滑过；两扇门的锁扣在它上面"],
            ["D4", "抽屉滑道木条", "18 余料", "34 × 3 两根 + 34 × 2 两根", "4", "!只用螺丝拧，不上胶（以后想换滑轨可以拆）。下面两根高 3，上边离地 65.2；上面两根高 2，下边离地 66.5；左边拧在 K3 上，右边拧在挂板 D5 上"],
            ["D5", "挂板", "18 余料", "33 × 10.2", "1", "拧在台面底下，贴在 K12 后面（x 92.4–94.2），下边离地 62.2"],
            ["K12", "门挡竖条", "18", "5 × 72.4", "1", "在 x 92.4–94.2；中间柜右扇门的合页装在它上面"],
            ["K9", "右格前板（固定）", "12", "39.3 × 71.8", "1", "冰箱在它前面，不做门"],
            ["K10", "右端板上的门", "12", "36 × 66", "1", "!右端板 K2 开口 34 × 64（四边各留 2）；门盖住开口，从右门拿"],
            ["W1", "衣柜侧板（左、右）", "12", "38 × 45.8", "2", "站在台面上，离左边车身 101 和 141"],
            ["W2", "衣柜顶板", "12", "40 × 38", "1", "直角，棱磨圆；离车顶约 3"],
            ["W3", "衣柜隔板（活动）", "12", "37.4 × 37", "1", "长方形；搁在木条上"],
            ["W5", "衣柜门", "12", "39.6 × 45.3", "1", "!整面一扇门，直角；合页在右；按钮锁在左"],
            ["K6", "隔板（活动）", "12", "36.8 × 38", "1", "!右格，离地 42，搁在两条木条上"],
            ["K7", "右格底板", "18", "36.8 × 38", "1", "盖住台阶坑那一截；放电池"],
            ["P1", "隔墙", "12", "149 × 120", "1", "!两边和上边按车身现场修；椭圆开口 44 × 26（离地 78–104）"],
            ["S1", "调料架", "26 相思木", "底板 67.5 × 7、26 × 7；挡条 93.5 × 6.6、26 × 5.6", "各 1", "!用台面余料 140 × 21 那条；x 7.5–33.5（最左）是加高段（底板离地 94.4，放 Ø6 × 高 22 的瓶 4 个），右边底板离地 106；长挡条整根横在 106–112.6"],
            ["R1", "冰箱罩侧板（靠床）", "18 相思木", "57 × 83", "1", "!木纹竖着；床架靠它这一段缩短 0.6；上边和左边用曲线锯锯成大波浪（按图 8-4 的方格描线）：下半截宽 53，左边在离地 50–70 处鼓出 4（最宽 57），最高 83；右边和下边是直的；台面直角顶着它；把床垫顶回去"],
            ["R4", "冰箱上方前框", "12", "38.4 × 17.1", "1", "开一排通风孔；冰箱散热靠后面和这里"],
            ["R2", "冰箱底板", "18", "54 × 38", "1", "右边 16 悬在坑上，R3 托住；冰箱用角码和绑带固定在上面"],
            ["R3", "坑里的腿", "18", "15 × 25.5", "2", "用边角料"]]
    ny = table(o, 1840, 1480, "板件清单（橱柜、隔墙、冰箱）", rows, [58, 150, 64, 150, 54, 420]) + 30
    o.append(t(1840, ny + 0, "· 橱柜整体抬高 5：台面上皮 75（26 厚相思木），竖板 72.4。台面两头在 75 高处比车身每边约宽 0.3，现场修。台面只有 140 宽：因为车身在 70 高的地方只有约 140 宽，两边各缩 4.5。", 14, "start"))
    o.append(t(1840, ny + 28, "· 柜子没有底板，直接站在车的木地板上；背面就是隔墙。全部用角码固定在木地板和隔墙上，不钻车身铁皮。", 14, "start"))
    o.append(t(1840, ny + 56, "· 门离地 0.8、上面留 0.3（以后想在过道铺地毯也行）。柜身、门、衣柜都是直角，不做斜角；露在外面的棱用砂纸磨圆。只有台面内角 R6 和 R1 的波浪边要用曲线锯。水槽柜是折叠门，中间柜是对开门，衣柜一扇门，都装按钮锁。", 14, "start"))
    o.append(t(1840, ny + 84, "· 冰箱 Sphere UCF44（38 × 53 × 53.5）在原马桶凳的位置，背靠右门，门朝过道。右门不再进出。", 14, "start"))
    o.append(t(1840, ny + 112, "· 冰箱最大 38 宽 × 53 深 × 53.5 高（按 UCF44 留）。以后只买比它小的。冰箱到货先比一下，R1 最后装。", 14, "start", RED))
    o.append(t(1840, ny + 140, "· 右格（电池）被冰箱挡住，从右门打开右端板上的门 K10 拿。马桶在座位箱中格，见图 2。", 14, "start"))
    o.append("</svg>")
    return "\n".join(o)


# ---------------------------------------------------------------- bed
def bed():
    W, H = 2650, 2080
    o = head(W, H, "图 2 / 3 · 床：固定段（已装好）+ 座位箱 + 翻板 · 单位厘米",
             "米色 = 已经装好、不动。深色 = 这次新做（把现在的床脚段 60 拆掉，改成 50 深的座位箱）。")
    # ---- long section night
    v = V(o, 190, 170, 5.6, -30, 132)
    o.append(t(v.A(80), 140, "① 侧面（从右边看：车尾在左，车头在右）· 晚上放平", 19, bold=True))
    v.line(-30, 0, 215, 0, sw=3)
    v.box(0, 0, 120, 40, EXIST, ["D 板 ×3（120 × 40）已装好", "床下：箱子巷道"], 12, stroke="#a08a63", extra='fill-opacity="0.7"')
    v.box(0, 40, 120, 41.8, EXIST, stroke="#a08a63")
    v.text(60, 35, "上面：A 板 ×2（150 × 60）已装好", 11)
    # seat box
    v.box(120, 0, 170, 32.5, PLY18, extra='fill-opacity="0.25"')
    v.box(120, 0, 177, 32, "#cfe6f5", ["收纳箱 57 长 × 32 高", "从过道推进去"], 11, extra='fill-opacity="0.6" stroke-dasharray="5 4"')
    v.box(120, 32.5, 126, 34.3, PLY18)
    v.box(126, 32.5, 170, 34.3, PLY18)
    v.box(120, 34.3, 170, 37.8, CUSH)
    v.box(120, 37.8, 163, 40.8, CUSH2)
    v.box(163, 39, 170, 40.8, PLY18)
    v.box(120, 40.8, 170, 42, "#5a3d1e")
    o.append(f'<circle cx="{v.A(120):.1f}" cy="{v.B(42):.1f}" r="6" fill="#fff" stroke="{RED}" stroke-width="2.5"/>')
    # mattress with head wrap
    o.append(poly([(v.A(-8), v.B(54)), (v.A(177), v.B(54)), (v.A(177), v.B(42)), (v.A(-8), v.B(42))], MAT, extra='fill-opacity="0.65"'))
    o.append(poly([(v.A(-20), v.B(54)), (v.A(-8), v.B(54)), (v.A(-8), v.B(27)), (v.A(-20), v.B(27))], MAT, extra='fill-opacity="0.4" stroke-dasharray="5 4"'))
    v.box(-8, 40.2, 0, 42, PLY18, extra='stroke-dasharray="4 3"')
    v.note(-22, 78, ["床垫头那端绕过板边", "垂下约 15，弹力绳勒住"], 11)
    v.line(-18, 70, -14, 50, sw=1)
    v.note(-10, 16, ["头托板 150 × 8", "等量了尾门间隙再定"], 11, RED)
    v.line(-6, 24, -4, 40, RED, 1)
    v.text(85, 48, "床垫（不剪）长 200、厚 12", 13, dy=5)
    v.text(145, 36, "坐垫 3.5", 10, dy=4)
    v.text(141, 39.3, "靠垫 3", 10, dy=4)
    v.Vd(120, 0, 40, "40", off=-200, left=True)
    v.Vd(-30, 0, 42, "床板面 42", off=28, left=True)
    v.Vd(-30, 0, 54, "床垫面 54", off=-8, left=True)
    v.Vd(177, 0, 32.5, "竖板 S2 高 32.5", off=20)
    v.Vd(177, 0, 34.3, "盖面 34.3", off=62)
    v.Vd(177, 34.3, 42, "3.5+3+1.2", off=62)
    v.Vd(177, 0, 130, "车顶（中）130", off=104, col="#555")
    v.H(0, 120, 0, "固定段 120（不动）", off=22, up=False, size=14)
    v.H(120, 170, 0, "座位段 50", off=22, up=False, size=14)
    v.H(170, 177, 0, "7", off=22, up=False)
    v.H(-8, 0, 0, "8", off=22, up=False)
    v.H(0, 170, 0, "床架 170", off=54, up=False, size=14)
    v.H(-8, 177, 0, "睡的长度 185", off=86, up=False, size=14)
    v.H(120, 170, 54, "翻板 F1 50", off=-30)
    v.H(163, 170, 54, "加强条 7", off=-8)
    v.text(120, 60, "合页", 12, fill=RED, bold=True, dy=-22, dx=-18)

    # ---- day section
    d = V(o, 1560, 170, 5.6, 60, 132)
    o.append(t(d.A(135), 140, "② 侧面（从右边看）· 白天掀起（后仰 120 度）", 19, bold=True))
    d.line(60, 0, 215, 0, sw=3)
    d.box(60, 0, 120, 40, EXIST, stroke="#a08a63", extra='fill-opacity="0.7"')
    d.box(60, 40, 120, 41.8, EXIST, stroke="#a08a63")
    d.box(60, 42, 120, 54, MAT, extra='fill-opacity="0.65"')
    d.box(120, 0, 170, 32.5, PLY18, ["下面放收纳箱"], 12, extra='fill-opacity="0.25"')
    d.box(120, 32.5, 170, 34.3, PLY18)
    d.box(120, 34.3, 170, 37.8, CUSH)
    a = math.radians(120)
    dd, nn = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    P = lambda s_, k=0: (d.A(120 + dd[0] * s_ + nn[0] * k), d.B(42 + dd[1] * s_ + nn[1] * k))
    o.append(poly([P(0, 1.2), P(57, 1.2), P(57, 13.2), P(0, 13.2)], MAT, extra='fill-opacity="0.55"'))
    o.append(poly([P(0, 0), P(50, 0), P(50, 1.2), P(0, 1.2)], "#5a3d1e"))
    o.append(poly([P(0, -0.1), P(43, -0.1), P(43, -3.1), P(0, -3.1)], CUSH2))
    o.append(poly([P(43, -0.1), P(50, -0.1), P(50, -1.9), P(43, -1.9)], PLY18))
    o.append(f'<circle cx="{d.A(120):.1f}" cy="{d.B(42):.1f}" r="6" fill="#fff" stroke="{RED}" stroke-width="2.5"/>')
    d.box(109.3, 83.8, 113.7, 88.2, "#f3d6d6", stroke=RED, sw=2)
    ex, ez = P(46.5, -1.9)
    o.append(ln(d.A(111.5), d.B(86), ex, ez, RED, 5))
    d.note(150, 100, ["风钩 150 毫米", "木方在侧墙车身肋上"], 12, RED)
    d.text(146, 66, "120°", 20, fill=RED, bold=True)
    d.Vd(177, 0, 37.8, "坐面 37.8", off=20)
    d.Vd(177, 37.8, 125, "头顶净高 87（边）", off=20, col="#555")
    d.Vd(60, 42, 85.3, "板上边高出床板 43.3", off=30, left=True)
    d.H(95, 120, 85.3, "往后 25", off=-70)
    d.H(124, 170, 37.8, "座深约 46", off=-30)
    d.H(120, 170, 0, "50", off=22, up=False)
    d.note(88, 110, ["床垫脚头跟着板折过去", "（用两条绑带绑在板上）"], 12)

    # ---- plan of seat box
    p = V(o, 190, 1150, 5.6, -30, 180)
    o.append(t(p.A(60), 1090, "③ 座位箱俯视（盖子拿掉）", 19, bold=True))
    p.box(0, 108, 149, 120, EXIST, ["固定段前沿（A 板）"], 11, stroke="#a08a63")
    p.box(0, 120, 149, 170, "#f6f4ef", stroke="#6b6b6b", sw=2)
    p.box(0, 120, 149, 126, PLY18, ["后条 S3（平放，盖子的合页装在它上面）"], 10, extra='fill-opacity="0.6"')
    for a0 in (0.5, 45.9, 93.7, 146.7):
        p.box(a0, 120, a0 + 1.8, 170, PLY18)
    p.box(4, 120, 42, 177, "#cfe6f5", ["收纳箱", "竖放", "38 × 57", "伸出 7"], 11, extra='fill-opacity="0.7" stroke-dasharray="5 4"')
    p.box(49, 133, 92.4, 169, PLY12, extra='fill-opacity="0.8"')
    p.box(49.7, 133.5, 91.6, 168.5, "#f4f4f1", ["马桶（侧放）", "41.9 × 35", "← 面朝左"], 11, extra='stroke-dasharray="5 4"')
    p.box(47.7, 136, 49, 169, "#888")
    p.box(92.4, 136, 93.7, 169, "#888")
    p.box(49, 169, 92.4, 180, "#f4f4f1", extra='stroke-dasharray="5 4" fill-opacity="0.4"')
    p.text(70.7, 175, "拉出 36 →过道", 10)
    p.note(121, 148, ["储物", "前面被冰箱挡住", "从上面掀盖拿"], 11)
    p.box(93.5, 170, 147.5, 180, "#dfe6ea", ["冰箱"], 10, extra='fill-opacity="0.8"')
    p.line(149, 142, 149, 176, "#2e7d32", 7)
    p.line(0, 142, 0, 176, "#2e7d32", 7)
    p.H(0, 149, 108, "后条 S3：149（右前角车身内收处现场修）；前面不装板", off=26, up=False, size=13)
    p.H(2.3, 45.9, 182, "净 43.6", off=-12)
    p.H(47.7, 93.7, 182, "马桶格 净 46", off=-12)
    p.H(95.5, 146.7, 182, "净 51.2", off=-12)
    p.H(49, 92.4, 133, "托板 M1 43.4", off=18, up=False)
    p.Vd(92.4, 133, 169, "36", off=-6, left=True)
    p.Vd(-30, 120, 170, "50", off=20, left=True)
    p.Vd(149, 120, 170, "竖板 S2 深 50", off=24)
    # front elevation of the seat box
    e = V(o, 1350, 1150, 5.6, 0, 60, flip=149)
    o.append(t(e.A(74.5), 1090, "④ 座位箱正面（站在过道往车尾看）· 白天", 19, bold=True))
    e.text(149, -13, "← 右门这边", 13, "start", "#2e7d32", True)
    e.text(0, -13, "左门这边 →", 13, "end", "#2e7d32", True)
    e.line(-4, 0, 153, 0, sw=3)
    for a0 in (0.5, 45.9, 93.7, 146.7):
        e.box(a0, 0, a0 + 1.8, 32.5, PLY18)
    e.box(0, 32.5, 94.6, 34.3, PLY18)
    e.box(94.9, 32.5, 149, 34.3, PLY18)
    e.box(0, 34.3, 94.6, 37.8, CUSH, ["坐垫 94.6 × 50 × 3.5（固定在盖 S4a 上）"], 11)
    e.box(94.9, 34.3, 149, 37.8, CUSH)
    e.box(4, 0, 42, 32, "#cfe6f5", ["收纳箱", "38 宽 × 32 高"], 11, extra='fill-opacity="0.7" stroke-dasharray="5 4"')
    e.box(49, 0.4, 92.4, 1.6, PLY12)
    e.box(49.7, 1.6, 91.6, 32, "#f4f4f1", ["马桶 + 支架", "侧放 41.9 宽 × 30.4 高", "托板 1.2 在下面"], 11, extra='stroke-dasharray="5 4"')
    e.box(47.7, 2, 49, 6.5, "#888")
    e.box(92.4, 2, 93.7, 6.5, "#888")
    e.text(70.7, 9, "两边侧装滑轨（灰）", 10)
    e.box(93.5, 0, 147.5, 55.3, "#dfe6ea", ["冰箱在它前面"], 11, extra='fill-opacity="0.55" stroke-dasharray="5 4"')
    e.text(47, 45, "前面不装板：箱子推进去，马桶拉出来", 13, bold=True)
    e.H(0, 94.6, 37.8, "盖 S4a 94.6", off=-12)
    e.H(94.6, 149, 37.8, "盖 S4b 54.4", off=-30)
    e.H(2.3, 45.9, 0, "净 43.6", off=30, up=False)
    e.H(47.7, 93.7, 0, "净 46", off=30, up=False)
    e.Vd(92.4, 0, 32, "32.0", off=4)
    e.Vd(49, 32, 32.5, "余 0.5", off=-4, left=True)
    e.Vd(0, 0, 32.5, "净高 32.5", off=-14, left=True)
    e.Vd(0, 32.5, 34.3, "1.8", off=-52, left=True)
    e.Vd(149, 0, 37.8, "坐面 37.8", off=18)

    rows = [["编号", "名称", "板厚", "尺寸（厘米）", "块数", "说明"],
            ["S2", "座位竖板", "18", "50 × 32.5", "4", "站在地板上，角码固定；左边离车身 0.5、45.9、93.7、146.7"],
            ["S3", "后条", "18", "149 × 6", "1", "平放在四块竖板的后端上面，盖子的合页装在它上面"],
            ["S4a", "座位盖（左）", "18", "94.6 × 44", "1", "往后掀；坐垫固定在上面"],
            ["S4b", "座位盖（右）", "18", "54.4 × 44", "1", "同上"],
            ["M1", "马桶托板", "12", "43.4 × 36", "1", "马桶支架拧在上面；两边装滑轨"],
            ["—", "滑轨", "侧装", "350 毫米 全拉出", "1 对", "!要带锁（收起、拉出都能锁住）；承重 45 公斤以上"],
            ["F1", "翻板", "12", "150 × 50", "1", "!上边两角安装时按车身自己锯"],
            ["F2", "翻板加强条", "18", "150 × 7", "1", "拧在翻板朝下那面的前边；风钩的环拧在它上面"],
            ["—", "坐垫", "海绵 3.5", "94.6 × 50 和 54.4 × 50", "各 1", "固定在两块座位盖上"],
            ["—", "靠垫", "海绵 3", "150 × 43", "1", "固定在翻板朝下那面"],
            ["—", "头托板", "18", "150 × 8", "1", "!等量了床架后沿到尾门的距离再定"]]
    table(o, 190, 1680, "板件清单（床脚座位箱和翻板）", rows, [58, 190, 70, 190, 60, 430])
    nx = 1350
    o.append(t(nx, 1680, "说明", 18, "start", bold=True))
    notes = ["· 现在的床脚段（B1 板 90 × 60 和 E、F 腿）拆掉，板子锯了当 S2、T6 等小件用。电池改放橱柜右格下半截。",
             "· 翻板改用 12 毫米：7 毫米的板 150 宽、只靠两头的风钩，两个人一靠会弯。再加一条 F2 更稳。",
             "· 高度：盖面 34.3 + 坐垫 3.5 + 靠垫 3 + 翻板 1.2 = 42，放下正好跟床板平。",
             "· 合页：翻板和固定床的 A 板上面平齐，合页直接铺在两块板的上面。",
             "· 前面不装板。左格竖放一个收纳箱（伸出 7）；中格是马桶，侧放在托板上，拉出 36 到过道，人面朝左坐；右格被冰箱挡住，从上面掀盖拿。",
             "· 马桶带支架高 30.4 + 托板 1.2 + 离地 0.4 = 32.0，盖子底下 32.5，只余 0.5：马桶到货先实测再定托板。",
             "· 我没有的数：三块 D 板现在的左右位置、右前角车身内收多少。这两处的板到车里比着修。",
             "· 床架后沿到尾门的距离还没量，所以头托板和床垫头端怎么绕先不做。"]
    for i, s_ in enumerate(notes):
        o.append(t(nx, 1712 + i * 28, s_, 14, "start", RED if i >= 5 else "#1d1d1d"))
    o.append("</svg>")
    return "\n".join(o)


# ---------------------------------------------------------------- overall
def overall():
    W, H = 3350, 1830
    o = head(W, H, "图 3 / 3 · 整体：俯视 + 侧面 · 单位厘米",
             "y = 从木地板后边缘往车头量的距离。晚上状态（床放平）。")
    S = 5.0
    p = V(o, 330, 150, S, -60, 285)
    o.append(t(p.A(74.5), 125, "① 俯视", 19, bold=True))
    p.box(0, -10, 149, 277, "#f6f4ef", stroke="#6b6b6b", sw=2.5)
    p.box(0, 250, 149, 277, GREY, ["铁台（上面不做东西）", "中间是发动机盖，左边下面是电瓶"], 11, extra='fill-opacity="0.45"')
    p.box(0, 277, 149, 285, "#bdbdbd", ["前排座椅靠背"], 11, extra='fill-opacity="0.5"')
    for a0 in (0, 133):
        p.box(a0, 171, a0 + 16, 235, "#cfcfcf", stroke="#6b6b6b")
    p.box(0, 0, 149, 120, EXIST, stroke="#a08a63", extra='fill-opacity="0.6"')
    p.box(0, 120, 149, 170, PLY18, extra='fill-opacity="0.55"')
    p.box(0, -8, 149, 177, MAT, extra='fill-opacity="0.35" stroke-dasharray="6 4"')
    p.note(74.5, 62, ["固定床 150 × 120（已装好）", "床下：三块 D 板之间是箱子巷道"], 13)
    p.note(24, 145, ["收纳箱"], 12)
    p.note(70.7, 145, ["马桶（收着）"], 12)
    p.note(121, 145, ["储物（掀盖）"], 12)
    p.text(74.5, 126, "座位 / 床脚翻板", 12)
    p.text(40, 173.5, "床垫伸出 7", 11, dy=4)
    p.box(0, 248.8, 149, 250, PLY12, stroke="#7a5a2c", sw=2)
    o.append(rpath(p, [(4.5, 248.8), (4.5, 209.8), (91.5, 209.8), (91.5, 171.2), (144.5, 171.2), (144.5, 248.8)], [0, 1, 6, 0, 0, 0], BEN, extra='fill-opacity="0.6"'))
    p.line(50, 209.8, 50, 248.8)
    p.line(105, 209.8, 105, 248.8)
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{15*S:.1f}" fill="#b8c0c6" stroke="#3a3a3a"/>')
    o.append(f'<circle cx="{p.A(46):.1f}" cy="{p.B(243.5):.1f}" r="{1.6*S:.1f}" fill="#1565c0"/>')
    p.note(27.7, 229.3, ["圆水槽"], 12)
    p.note(77.5, 231, ["中间柜"], 12)
    p.note(125, 231, ["右格：右门拿", "上面：衣柜"], 12)
    p.box(93.5, 170, 146.5, 209.2, "#dfe6ea", ["冰箱（台面下）", "门 ← 朝过道"], 12, sw=2, extra='fill-opacity="0.75"')
    p.box(49, 169, 92.4, 205, "#f4f4f1", ["马桶拉出来", "← 面朝左"], 11, extra='stroke-dasharray="5 4" fill-opacity="0.7"')
    o.append(f'<ellipse cx="{p.A(30):.1f}" cy="{p.B(190):.1f}" rx="{14*S:.1f}" ry="{9*S:.1f}" fill="#fff3c4" stroke="#b08a2a" stroke-dasharray="5 4"/>')
    p.note(30, 190, ["脚"], 11)
    p.box(-40.5, 210.8, 4.5, 248.8, BEN, ["翻板桌", "45 × 36.5", "放炉子"], 12, extra='stroke-dasharray="6 4" fill-opacity="0.45"')
    for a in (0, 149):
        p.line(a, 142, a, 250, "#2e7d32", 7)
    p.text(-8, 150, "左门（进出）", 13, "end", "#2e7d32", True)
    p.text(157, 136, "右门（冰箱背靠，不进出）", 13, "start", "#2e7d32", True)
    p.text(74.5, -5, "尾门这边", 12, fill="#555", bold=True)
    xr = 149
    p.Vd(xr, 250, 277, "铁台 27", off=150)
    p.Vd(xr, 248.8, 250, "1.2", off=110)
    p.Vd(xr, 209.8, 248.8, "橱柜 39", off=150)
    p.Vd(xr, 170, 209.8, "过道 40", off=150)
    p.Vd(xr, 120, 170, "座位段 50", off=150)
    p.Vd(xr, 0, 120, "固定床 120", off=150)
    p.Vd(xr, 0, 170, "床架 170", off=192)
    p.Vd(xr, 170, 250, "床架到铁台 80", off=192)
    p.Vd(xr, 0, 250, "木地板 250", off=234)
    p.Vd(0, 142, 250, "侧门开口 108", off=-150, left=True)
    p.Vd(0, 171, 235, "台阶坑 64", off=-108, left=True, col="#555")
    p.Vd(0, 177, 209.8, "晚上进出口 33", off=-66, left=True)
    p.Vd(0, -8, 177, "床垫睡的长度 185", off=-192, left=True)
    p.H(0, 149, -10, "车内宽 149", off=40, up=False, size=14)
    p.H(0, 93.5, -10, "过道长 93.5", off=72, up=False)
    p.H(93.5, 147.5, -10, "冰箱 + 底板 54", off=72, up=False)
    p.H(0, 16, 171, "16", off=14, up=False, col="#555")

    # long section
    s = V(o, 1800, 330, 4.4, -25, 135)
    o.append(t(s.A(130), 290, "② 侧面（从右边看：车尾在左，车头在右）", 19, bold=True))
    s.line(-25, 0, 171, 0, sw=3)
    s.line(235, 0, 290, 0, sw=3)
    pts = " ".join(f"{s.A(x):.1f},{s.B(z):.1f}" for x, z in ((-12, 0), (-12, 118), (10, 130), (280, 130), (290, 110)))
    o.append(f'<polyline points="{pts}" fill="none" stroke="#6b6b6b" stroke-width="2.5"/>')
    s.box(171, -25.5, 235, 0, "#cfcfcf", ["台阶坑"], 10, stroke="#6b6b6b")
    s.box(0, 0, 120, 40, EXIST, ["床下储物（已装好）", "高 40"], 12, stroke="#a08a63", extra='fill-opacity="0.7"')
    s.box(0, 40, 120, 41.8, EXIST, stroke="#a08a63")
    s.box(120, 0, 170, 32.5, PLY18, ["收纳箱"], 11, extra='fill-opacity="0.25"')
    s.box(120, 32.5, 170, 34.3, PLY18)
    s.box(120, 34.3, 170, 40.8, CUSH)
    s.box(120, 40.8, 170, 42, "#5a3d1e")
    s.box(-8, 42, 177, 54, MAT, ["床垫 12"], 11, extra='fill-opacity="0.65"')
    s.box(169.4, 0, 171.2, 83, BEN)
    s.box(171.2, 1.8, 209.2, 55.3, "#dfe6ea", ["冰箱", "（右边）"], 11, extra='fill-opacity="0.6" stroke-dasharray="5 4"')
    s.box(210.8, 0, 248.8, 72.4, PLY18, ["橱柜"], 12, extra='fill-opacity="0.6"')
    s.box(209.8, 72.4, 248.8, 75, BEN)
    s.box(248.8, 0, 250, 120, PLY12, stroke="#7a5a2c")
    s.box(250, 0, 277, 30, GREY, ["铁台"], 10, extra='fill-opacity="0.45"')
    s.box(277, 30, 285, 110, "#bdbdbd", extra='fill-opacity="0.5"')
    s.text(281, 70, "座椅", 10, rot=-90)
    s.text(-18, 60, "尾门", 12, fill="#555", bold=True, rot=-90)
    s.Vd(-25, 0, 42, "床板 42", off=-4, left=True)
    s.Vd(-25, 0, 54, "床垫面 54", off=-40, left=True)
    s.Vd(60, 54, 130, "床上净高 76", off=0)
    s.Vd(190, 0, 130, "车内高 130（中）", off=0, col="#555")
    s.Vd(290, 0, 75, "台面 75", off=14)
    s.Vd(290, 0, 120, "隔墙 120", off=52)
    s.Vd(171.2, 0, 60, "挡板 60", off=-6, left=True)
    s.H(0, 120, 0, "120", off=20, up=False)
    s.H(120, 170, 0, "50", off=20, up=False)
    s.H(170, 209.8, -25.5, "40", off=20, up=False)
    s.H(209.8, 248.8, -25.5, "39", off=20, up=False)
    s.H(250, 277, 0, "27", off=20, up=False)
    s.H(0, 250, -25.5, "木地板 250", off=54, up=False, size=14)
    s.H(-8, 0, 0, "8", off=20, up=False)
    s.text(-4, -14, "待量", 11, fill=RED)

    # summary tables
    rows = [["位置", "东西", "尺寸（宽 × 深 × 高）", "用途"],
            ["贴隔墙一整排", "橱柜", "140 × 39 × 75", "水槽（左）、锅碗（中）、电池（右，从右门拿）；调料在橱柜顶部一排；右格上面衣柜 40 × 38 × 47"],
            ["橱柜左端外面", "翻板桌", "45 × 36.5", "从左门翻出去放炉子，旁边就是水槽"],
            ["右门口贴床脚", "冰箱 UCF44", "53 × 38 × 53.5", "背靠右门，门朝过道，能全开"],
            ["座位箱中格", "马桶", "41.9 × 35 × 30.4", "侧放在托板上，滑轨拉到过道用，人面朝左"],
            ["床脚", "座位 + 翻板", "149 × 50 × 34.3", "白天坐（靠背 120 度），晚上放平是床；下面敞开放收纳箱"],
            ["车尾到座位箱", "固定床", "150 × 120 × 42", "已装好；床下放箱子"],
            ["铁台后面", "隔墙", "149 × 120，厚 1.2", "橱柜的背板；铁台上方不做东西，检修只掀座椅"]]
    yy = table(o, 1800, 1250, "各部分一览", rows, [150, 130, 200, 640])
    left = ["过道（进出口）：白天 40 × 105，晚上 33（床垫伸出 7）。",
            "右门不进人：冰箱背靠右门。马桶拉出来后从左门拿出去倒。",
            "还没量的：床架后沿到尾门内侧；三块 D 板的左右位置；右前角车身内收多少；离地 35 处右门内侧的位置。",
            "这三张图里所有新做的板都没碰车身铁皮：只拧在木地板、隔墙和已有的床板上。风钩的木方要拧在车身肋上，是唯一的例外。"]
    for i, s_ in enumerate(left):
        o.append(t(1800, yy + 40 + i * 28, "· " + s_, 14, "start", RED if i == 2 else "#1d1d1d"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    for name, fn in (("build-1-cabinets-cn", cabinets), ("build-2-bed-cn", bed), ("build-3-overall-cn", overall)):
        with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(fn())
        print("wrote", name)

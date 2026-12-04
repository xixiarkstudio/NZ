#!/usr/bin/env python3
"""Front zone, option D (QQ's markup on B): toilet at the left door over the covered step well,
tall hanging cabinet between toilet and partition, middle bench kept. All dimensions in cm."""
import os
from front2 import t, mt, r, ln, FONT, RED

OUT = os.path.dirname(os.path.abspath(__file__))
BLUE = "#1f5fa8"


def dh(x0, x1, y, label, up=True, col=RED, size=13):
    ty = y - 6 if up else y + 16
    return (ln(x0, y, x1, y, col, 1) + ln(x0, y - 5, x0, y + 5, col, 1) + ln(x1, y - 5, x1, y + 5, col, 1)
            + t((x0 + x1) / 2, ty, label, size, fill=col, bold=True))


def dv(x, y0, y1, label, left=False, col=RED, size=13):
    tx = x - 7 if left else x + 16
    return (ln(x, y0, x, y1, col, 1) + ln(x - 5, y0, x + 5, y0, col, 1) + ln(x - 5, y1, x + 5, y1, col, 1)
            + t(tx, (y0 + y1) / 2, label, size, fill=col, bold=True, rot=-90))


def plan(o, ox, oy):
    S, YT = 5.6, 280
    X = lambda x: ox + x * S
    Y = lambda y: oy + (YT - y) * S

    def box(x0, y0, x1, y1, fill, lab=None, size=13, **kw):
        s = r(X(x0), Y(y1), (x1 - x0) * S, (y1 - y0) * S, fill, **kw)
        if lab:
            s += mt(X((x0 + x1) / 2), Y((y0 + y1) / 2), lab, size)
        return s

    o.append(t(X(74.5), oy - 60, "① 俯视 · 晚上床放平、马桶拉出", 19, bold=True))
    o.append(box(0, 130, 149, 277, "#f4efe6", sw=2.5, stroke="#6b6b6b"))
    o.append(box(0, 250, 149, 277, "#8d8d8d", ["铁台（上面不做柜子）"], 13, extra='fill-opacity="0.45"'))
    o.append(box(133, 171, 149, 235, "#2b2b2b", extra='fill-opacity="0.8"'))
    # bed
    o.append(box(0, 130, 149, 182, "#8fa6b8", extra='fill-opacity="0.55"'))
    o.append(box(0, 182, 104, 197, "#8fa6b8", extra='fill-opacity="0.25" stroke-dasharray="5 4"'))
    o.append(t(X(80), Y(189) + 4, "晚上床垫伸出 15", 12, fill="#444"))
    o.append(ln(X(0), Y(132), X(149), Y(132), "#555", 1))
    o.append(t(X(95), Y(160), "床脚段（下面是座位箱）", 13))
    o.append(box(0, 143, 41.5, 178, "none", ["马桶收起的位置", "（床脚下面）"], 11, extra='stroke-dasharray="4 4"', stroke="#555"))
    # covered step well
    o.append(box(0, 171, 16, 235, "#b98b56", extra='fill-opacity="0.55" stroke-dasharray="3 3"'))
    # toilet out
    o.append(box(0, 195, 41.5, 230, "#f4f4f1", ["马桶拉出", "人面朝右 →"], 13, extra='stroke-dasharray="7 4"', sw=2))
    o.append(t(X(72), Y(209), "腿和脚伸到这里", 12, fill="#555"))
    # partition + cabinets
    o.append(box(0, 248, 149, 250, "#7a5a2c"))
    o.append(box(0, 230, 60, 248, "#9fc79a", ["B 高柜（挂东西）到顶"], 13, sw=2))
    o.append(box(60, 220, 104, 248, "#e6d3b3", ["中间橱柜", "台面高 70"], 13, sw=2))
    o.append(box(104, 182, 149, 248, "#e6d3b3", sw=2))
    o.append(f'<rect x="{X(111):.1f}" y="{Y(244):.1f}" width="{32*S:.1f}" height="{26*S:.1f}" rx="7" fill="#b8c0c6" stroke="#3a3a3a"/>')
    o.append(mt(X(127), Y(231), ["水槽", "下面：水桶"], 12))
    o.append(t(X(127), Y(195), "水槽柜", 13, bold=True))
    o.append(ln(X(0), Y(142), X(0), Y(250), "#2e7d32", 7))
    o.append(ln(X(149), Y(142), X(149), Y(250), "#2e7d32", 7))
    o.append(t(X(0) - 12, Y(150), "左门", 14, "end", "#2e7d32", True))
    o.append(t(X(149) + 12, Y(150), "右门", 14, "start", "#2e7d32", True))
    # dimensions: left column (y direction at the door)
    xl = X(0) - 28
    o.append(dv(xl, Y(250), Y(248), "2", True))
    o.append(dv(xl, Y(248), Y(230), "柜深 18", True))
    o.append(dv(xl, Y(230), Y(195), "马桶 35", True))
    o.append(dv(xl - 44, Y(248), Y(182), "净 66", True))
    o.append(dv(xl - 88, Y(250), Y(182), "床沿到铁台 68", True))
    o.append(t(xl - 150, Y(160), "台阶坑 16 × 64", 12, "middle", BLUE, True))
    o.append(t(xl - 150, Y(160) + 17, "上面加盖板", 12, "middle", BLUE))
    o.append(ln(xl - 110, Y(162), X(6), Y(176), BLUE, 1))
    # right column
    xr = X(149) + 28
    o.append(dv(xr, Y(248), Y(182), "水槽柜深 66"))
    o.append(dv(xr + 44, Y(182), Y(132), "床脚段 50"))
    # inside
    o.append(dv(X(88), Y(220), Y(197), "23") + dv(X(100), Y(220), Y(182), "白天 38", True))
    o.append(dv(X(97), Y(248), Y(220), "深 28"))
    o.append(dv(X(50), Y(230), Y(182), "进出口 白天 48"))
    # top row (x direction)
    yt = Y(277) - 14
    o.append(dh(X(0), X(60), yt, "高柜宽 60"))
    o.append(dh(X(60), X(104), yt, "橱柜宽 44"))
    o.append(dh(X(104), X(149), yt, "水槽柜宽 45"))
    yb = Y(130) + 22
    o.append(dh(X(0), X(41.5), yb, "马桶 41.5", False))
    o.append(dh(X(41.5), X(104), yb, "放腿 62.5", False))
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
    # tall cabinet
    o.append(box(0, 0, 60, 123, "#dcebd8", sw=2))
    o.append(box(0, 0, 60, 35, "#c9dcc4", ["下格 敞开：放鞋", "晚上马桶抵在这里"], 12))
    o.append(ln(X(30), Z(35), X(30), Z(123), "#3a3a3a", 1.2))
    o.append(t(X(15), Z(118), "左门", 11, fill="#555"))
    o.append(t(X(45), Z(118), "右门", 11, fill="#555"))
    # hanging items
    o.append(f'<circle cx="{X(15):.1f}" cy="{Z(95):.1f}" r="{12.5*S:.1f}" fill="#fff" stroke="#555"/>' + t(X(15), Z(95) + 4, "平底锅", 11))
    o.append(f'<circle cx="{X(45):.1f}" cy="{Z(98):.1f}" r="{10*S:.1f}" fill="#fff" stroke="#555"/>' + t(X(45), Z(98) + 4, "锅盖", 11))
    o.append(box(4, 42, 28, 76, "#fff", ["菜板"], 11, stroke="#555"))
    o.append(box(33, 60, 57, 82, "#fff", ["漏勺 铲 勺"], 11, stroke="#555"))
    o.append(box(33, 40, 57, 56, "#fff", ["抹布 毛巾"], 11, stroke="#555"))
    # bench + sink
    o.append(box(60, 0, 104, 70, "#e6d3b3", ["中间橱柜", "上：抽屉", "下：柜门"], 13, sw=2))
    o.append(box(104, 0, 149, 70, "#e6d3b3", ["水槽柜", "水桶 垃圾桶"], 13, sw=2))
    o.append(box(60, 70, 149, 72, "#b98b56"))
    o.append(box(110, 58, 143, 72, "#b8c0c6", ["水槽"], 11))
    o.append(mt(X(104), Z(100), ["台面上方：隔墙板 + 小窗", "顶柜以后加"], 12, "#777"))
    # dims
    xl = X(0) - 28
    o.append(dv(xl, Z(35), Z(0), "下格 35", True))
    o.append(dv(xl, Z(123), Z(35), "柜门 88", True))
    o.append(dv(xl - 44, Z(125), Z(0), "边上车顶 125", True))
    xr = X(149) + 28
    o.append(dv(xr, Z(70), Z(0), "台面 70"))
    o.append(dv(xr, Z(125), Z(72), "53"))
    o.append(dv(X(74.5), Z(130), Z(72), "中间 58"))
    zb = Z(0) + 22
    o.append(dh(X(0), X(60), zb, "60", False))
    o.append(dh(X(60), X(104), zb, "44", False))
    o.append(dh(X(104), X(149), zb, "45", False))
    o.append(dh(X(0), X(149), zb + 34, "车内宽 149（70 高处约 140，墙往里收）", False))


def build():
    W, H = 2180, 1290
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 44, "方案 D2（床脚段缩到 50）：马桶靠左门，前面做到顶的挂物高柜，中间橱柜保留 · 单位厘米", 26, bold=True)]
    plan(o, 230, 130)
    elev(o, 1260, 130)
    notes = [
        "床脚段从 60 改成 50，床架总长 170，床沿到铁台 68。床垫 185，晚上伸出床沿 15。",
        "高柜 B：宽 60、深 18、从地板到顶。里面不做隔板，隔墙板当背板装挂钩。离地 35 以上是两扇对开门（各宽 30）。",
        "马桶宽 35、深 41.5、高 30。要拉出 52（用 50 的滑轨不够，买 55 或 60 的），拉出后抵住高柜下格，人面朝右坐，腿伸进橱柜前面的过道。",
        "进出口：白天 48；晚上床垫伸出后剩 33。白天座位深度只剩约 36（50 减去翻起的床垫和板 14），偏浅。",
        "台阶坑上面加盖板，和地板平。坑里放一个木盒子托住盖板，不在车身铁皮上打孔。原来放鞋的地方改到高柜下格。",
        "车顶两个角有鼓包，左墙往里收：高柜顶和左侧板要在车里比着画线再锯。",
    ]
    for i, s in enumerate(notes):
        o.append(t(90, 1090 + i * 31, "· " + s, 16, "start", RED if i in (0, 3) else "#1d1d1d"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "front-d2-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote front-d2-cn.svg")

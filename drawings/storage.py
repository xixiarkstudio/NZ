#!/usr/bin/env python3
"""Storage/function sketch: what goes where. NOT to final dimensions - front zone still to be measured. cm."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "WenQuanYi Zen Hei, Arial, sans-serif"
RED = "#b02a2a"


def t(x, y, s, size=13, anchor="middle", fill="#1d1d1d", bold=False):
    fw = ' font-weight="bold"' if bold else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{fw}>{s}</text>'


def mt(x, y, lines, size=13, fill="#1d1d1d", bold=False):
    y0 = y - (len(lines) - 1) * size * 0.62
    return "".join(t(x, y0 + i * size * 1.25 + size * 0.35, s, size, fill=fill, bold=bold and i == 0) for i, s in enumerate(lines))


def r(x, y, w, h, fill, stroke="#3a3a3a", sw=1.2, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def build():
    W, H = 1760, 1280
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 42, "东西放哪：功能草图（前面那一块的尺寸还没量准，量完再改）", 26, bold=True)]
    S = 3.7
    ox, oy = 150, 110
    LEN = 274

    def X(x):
        return ox + x * S

    def Y(y):
        return oy + (LEN - y) * S

    def box(x0, y0, x1, y1, fill, lab=None, size=13, **kw):
        s = r(X(x0), Y(y1), (x1 - x0) * S, (y1 - y0) * S, fill, **kw)
        if lab:
            s += mt(X((x0 + x1) / 2), Y((y0 + y1) / 2), lab, size, bold=True)
        return s

    o.append(t(X(76), oy - 22, "① 俯视（上面是车头）", 17, bold=True))
    o.append(box(0, 0, 153, LEN, "#f4efe6", sw=2.5, stroke="#6b6b6b"))
    o.append(box(0, 250, 153, 274, "#d9d4c8"))
    # step wells
    o.append(box(0, 171, 17, 250, "#3a3a3a", extra='fill-opacity="0.8"'))
    o.append(mt(X(8.5), Y(200), ["鞋", "上下车"], 12, "#fff"))
    # fixed bed lanes
    o.append(box(0, 0, 25, 122, "#e9e2d2", ["左侧槽", "折叠椅×2", "雨伞"], 12))
    o.append(box(129, 0, 153, 122, "#e9e2d2", ["右侧槽", "折叠椅×2", "营地电缆"], 12))
    o.append(box(27, 0, 76, 122, "#d7cfe6", ["巷道 1", "28寸箱（里）", "20寸箱（外）"], 13))
    o.append(box(78, 0, 127, 122, "#d7cfe6", ["巷道 2", "收纳箱 ×2", "（换季、备用）"], 13))
    o.append(t(X(76), Y(8), "固定床下面 · 从尾门取", 12, fill="#666"))
    # foot bays
    o.append(box(1, 122, 44, 182, "#f4f4f1", ["马桶", "（夜里用）"], 13))
    o.append(box(44, 122, 88, 182, "#d7cfe6", ["24寸箱", "或收纳箱"], 13))
    o.append(box(90, 122, 121, 182, "#e9e2d2", ["窄格", "工具箱", "脏衣袋"], 12))
    o.append(t(X(60), Y(126), "床脚下面 · 从过道取", 12, fill="#666"))
    # low cabinet
    o.append(box(121, 122, 153, 182, "#c7a06c", ["矮柜", "上:净水壶", "下:电池(以后)"], 12, sw=2))
    # sink leg + corner
    o.append(box(108, 182, 153, 229, "#e6d3b3", ["水槽", "下:垃圾桶", "洗洁精"], 12, sw=2))
    o.append(box(108, 229, 153, 274, "#bcd9ee", ["转角", "清水桶", "废水桶", "(右门外拿)"], 12, sw=2))
    # front row
    o.append(box(17, 229, 57, 274, "#e6d3b3", ["抽屉 ×2", "锅、碗、餐具"], 12, sw=2))
    o.append(box(57, 229, 108, 274, "#e6d3b3", ["储物柜", "电器、食物", "(以后:冰箱)"], 12, sw=2))
    o.append(mt(X(62), Y(205), ["过道", "折叠凳 · 站着做饭"], 14))
    # flap table
    o.append(r(X(-38), Y(274), 38 * S, 40 * S, "#b98b56", extra='fill-opacity="0.35" stroke-dasharray="5 4"'))
    o.append(mt(X(-19), Y(254), ["翻板桌", "卡式炉", "在这用"], 12))
    o.append(t(X(-6), Y(215), "左门", 13, "end", "#2e7d32", True))
    o.append(t(X(159), Y(215), "右门", 13, "start", "#2e7d32", True))
    o.append(t(X(76), Y(-7), "尾门", 15, bold=True))
    o.append(t(X(76), Y(262) + 5, "座椅后鼓包（柜子压在上面）", 12, fill="#555"))

    # ---------- kitchen elevation
    S2 = 4.6
    ex, ey = 880, 150

    def EX(x):
        return ex + (x - 17) * S2

    def EZ(z):
        return ey + (127 - z) * S2

    def eb(x0, z0, x1, z1, fill, lab=None, size=13, **kw):
        s = r(EX(x0), EZ(z1), (x1 - x0) * S2, (z1 - z0) * S2, fill, **kw)
        if lab:
            s += mt(EX((x0 + x1) / 2), EZ((z0 + z1) / 2), lab, size, bold=True)
        return s

    o.append(t(EX(85), ey - 40, "② 厨房正面（坐在过道往车头看）", 17, bold=True))
    o.append(eb(17, 0, 153, 127, "#f6f4ef", sw=2.5, stroke="#6b6b6b"))
    o.append(eb(19, 3, 55, 22, "#f1e3c8", ["浅抽屉：餐具、开瓶器、打火机"], 11))
    o.append(eb(19, 24, 55, 65, "#f1e3c8", ["深抽屉", "炒锅、汤锅", "碗、盘子"], 12))
    o.append(eb(59, 3, 106, 65, "#f1e3c8", ["储物柜（两层搁板）", "空气炸锅", "电煮锅、烧水壶", "米、面、罐头", "", "以后放前开门冰箱"], 12))
    o.append(eb(108, 0, 153, 67, "#e6d3b3", ["水槽柜", "带盖垃圾桶", "洗洁精、抹布", "后面：两个水桶"], 12, extra='fill-opacity="0.9"'))
    o.append(eb(17, 67, 153, 70, "#b98b56"))
    o.append(eb(114, 56, 147, 70, "#b8c0c6", ["水槽"], 11))
    o.append(eb(60, 76, 104, 96, "#cfe6f5", ["小窗"], 12))
    o.append(eb(17, 107, 153, 126, "#f1e3c8", ["顶柜（以后加）：调料、干货、杯子、纸巾"], 12, extra='stroke-dasharray="7 4"'))
    o.append(mt(EX(38), EZ(84), ["台面：备菜", "卡式炉平时", "收在深抽屉"], 12, "#555"))
    o.append(t(EX(85), EZ(0) + 26, "实线 = 这次做的柜体；虚线 = 以后加装", 13, fill="#555"))

    # ---------- table
    ty = 880
    o.append(t(880, ty - 20, "③ 每样东西去哪", 17, "start", bold=True))
    rows = [
        ("锅、碗、餐具、卡式炉", "厨房抽屉"),
        ("空气炸锅、电煮锅、烧水壶、米面罐头", "厨房储物柜（冰箱来了以后改放顶柜和收纳箱）"),
        ("净水壶", "矮柜顶上，靠着水槽"),
        ("清水桶、废水桶", "转角柜，右门外取"),
        ("垃圾桶、洗洁精", "水槽下面"),
        ("马桶", "床脚左格"),
        ("当季衣服", "右侧墙吊柜（以后加）；现在先放一个收纳箱"),
        ("换季衣服、备用品", "28寸、24寸、20寸箱和 2 个收纳箱，床底"),
        ("折叠椅 ×4、折叠桌、雨伞、电缆", "轮拱上方两条侧槽"),
        ("鞋", "左门台阶坑"),
        ("工具、脏衣袋", "床脚右边窄格"),
    ]
    for i, (a, b) in enumerate(rows):
        yy = ty + 12 + i * 31
        o.append(t(880, yy, a, 14.5, "start", bold=True))
        o.append(t(1210, yy, b, 14.5, "start"))
    o.append(t(880, ty + 12 + len(rows) * 31 + 10, "柜子做好后，床底只放得下 2 到 3 个收纳箱；另外 2 个箱子里的东西要搬进柜子。", 14.5, "start", RED, True))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "storage-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote storage-cn.svg")

#!/usr/bin/env python3
"""Front zone (bed edge to seats) drawn to the measurements of 2026-12-03. cm.
x from left wall, y from rear edge of the ply floor, z up from the ply floor."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "WenQuanYi Zen Hei, Arial, sans-serif"
RED, BLUE = "#b02a2a", "#1f5fa8"

WF = 149                 # width at floor incl. step wells
BED = 192                # bed frame front edge
MAT = 206                # mattress front edge (14 overhang)
PLAT = 250               # rear face of the iron platform
SEATB = 277              # seat-back base
WELL = (171, 235, 16)    # y0, y1, width
BENCH_Y0, BENCH_Y1 = 235, 272
BENCH_H = 70
SINK_X0 = 104


def t(x, y, s, size=14, anchor="middle", fill="#1d1d1d", bold=False, rot=None):
    fw = ' font-weight="bold"' if bold else ""
    tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{fw}{tr}>{s}</text>'


def mt(x, y, lines, size=13, fill="#1d1d1d"):
    y0 = y - (len(lines) - 1) * size * 0.62
    return "".join(t(x, y0 + i * size * 1.25 + size * 0.35, s, size, fill=fill, bold=(i == 0)) for i, s in enumerate(lines))


def r(x, y, w, h, fill, stroke="#3a3a3a", sw=1.3, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def ln(x0, y0, x1, y1, stroke="#3a3a3a", sw=1.5, extra=""):
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def dimh(x0, x1, y, label):
    return (ln(x0, y, x1, y, RED, 1) + ln(x0, y - 5, x0, y + 5, RED, 1) + ln(x1, y - 5, x1, y + 5, RED, 1)
            + t((x0 + x1) / 2, y - 5, label, 13, fill=RED))


def dimv(x, y0, y1, label, side=-1):
    return (ln(x, y0, x, y1, RED, 1) + ln(x - 5, y0, x + 5, y0, RED, 1) + ln(x - 5, y1, x + 5, y1, RED, 1)
            + t(x + side * 7, (y0 + y1) / 2, label, 13, fill=RED, rot=-90))


def build():
    W, H = 1900, 1180
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 42, "前区方案草图（按 12 月 3 日实测）· 单位厘米", 26, bold=True)]

    # ---------------- plan: y 120..290, front at top
    S = 4.6
    ox, oy = 150, 110
    YT = 290

    def X(x):
        return ox + x * S

    def Y(y):
        return oy + (YT - y) * S

    def box(x0, y0, x1, y1, fill, lab=None, size=13, **kw):
        s = r(X(x0), Y(y1), (x1 - x0) * S, (y1 - y0) * S, fill, **kw)
        if lab:
            s += mt(X((x0 + x1) / 2), Y((y0 + y1) / 2), lab, size)
        return s

    o.append(t(X(WF / 2), oy - 24, "① 俯视（上面是车头）", 17, bold=True))
    o.append(box(0, 120, WF, SEATB, "#f4efe6", sw=2.5, stroke="#6b6b6b"))
    # seats
    o.append(r(X(6), Y(SEATB + 11), 62 * S, 10 * S, "#5f6770", extra='rx="6"'))
    o.append(r(X(82), Y(SEATB + 11), 62 * S, 10 * S, "#5f6770", extra='rx="6"'))
    o.append(t(X(37), Y(SEATB + 5), "副驾座椅", 12, fill="#fff"))
    o.append(t(X(113), Y(SEATB + 5), "驾驶座椅", 12, fill="#fff"))
    # platform
    o.append(box(0, PLAT, WF, SEATB, "#8d8d8d", extra='fill-opacity="0.55"'))
    o.append(box(50, PLAT, 100, SEATB, "#6e6e6e", extra='fill-opacity="0.6"'))
    # wells
    for x0 in (0, WF - WELL[2]):
        o.append(box(x0, WELL[0], x0 + WELL[2], WELL[1], "#2b2b2b", extra='fill-opacity="0.8"'))
    o.append(t(X(8), Y(212), "台阶坑", 11, fill="#fff", rot=-90))
    # bed
    o.append(box(0, 120, WF, BED, "#d9b98a", extra='fill-opacity="0.9"'))
    o.append(box(0, 120, WF, MAT, "#8fa6b8", ["床垫", "（脚这头比床架多出 14）"], 13, extra='fill-opacity="0.45" stroke-dasharray="7 4"'))
    o.append(ln(X(0), Y(BED), X(WF), Y(BED), "#7a5a2c", 4))
    o.append(t(X(60), Y(BED) + 18, "床沿", 13, fill="#7a5a2c", bold=True))
    # bench front row
    o.append(box(0, BENCH_Y0, 50, BENCH_Y1, "#e6d3b3", ["左段 宽50", "下:电瓶检修口"], 12, sw=2))
    o.append(box(50, BENCH_Y0, SINK_X0, BENCH_Y1, "#e6d3b3", ["中段 宽54 炉子台面", "下:发动机盖"], 12, sw=2))
    o.append(box(SINK_X0, BENCH_Y0, WF, BENCH_Y1, "#c7a06c", ["衣物高柜 宽45", "45×37 到顶"], 12, sw=2.5))
    # sink leg
    o.append(box(SINK_X0, BED, WF, BENCH_Y0, "#e6d3b3", sw=2))
    o.append(f'<rect x="{X(SINK_X0+7):.1f}" y="{Y(BENCH_Y0-6):.1f}" width="{32*S:.1f}" height="{26*S:.1f}" rx="8" fill="#b8c0c6" stroke="#3a3a3a"/>')
    o.append(mt(X(SINK_X0 + 23), Y(216), ["水槽 32×26", "下:两个水桶"], 12))
    # toilet pulled out
    o.append(box(18, 196, 60, 231, "#f4f4f1", ["马桶拉出", "面朝右"], 12, extra='stroke-dasharray="6 4"'))
    o.append(mt(X(82), Y(214), ["放脚", "46"], 12, "#555"))
    # flap table + doors
    o.append(r(X(-36), Y(BENCH_Y1), 36 * S, (BENCH_Y1 - BENCH_Y0) * S, "#b98b56", extra='fill-opacity="0.35" stroke-dasharray="5 4"'))
    o.append(t(X(-18), Y(253) + 5, "翻板桌", 12))
    o.append(ln(X(0), Y(142), X(0), Y(PLAT), "#2e7d32", 6))
    o.append(ln(X(WF), Y(142), X(WF), Y(PLAT), "#2e7d32", 6))
    o.append(t(X(-8), Y(160), "左门", 13, "end", "#2e7d32", True))
    o.append(t(X(WF + 8), Y(160), "右门", 13, "start", "#2e7d32", True))
    o.append(t(X(WF + 8), Y(214), "站在车外", 12, "start", "#2e7d32"))
    o.append(t(X(WF + 8), Y(214) + 16, "洗东西", 12, "start", "#2e7d32"))
    # dims
    xr = X(WF) + 112
    o.append(dimv(xr, Y(BENCH_Y0), Y(BED), "过道 43", side=1))
    o.append(dimv(xr, Y(BENCH_Y1), Y(BENCH_Y0), "台面深 37", side=1))
    o.append(dimv(xr + 40, Y(PLAT), Y(BED), "床沿到铁台 58", side=1))
    o.append(dimv(xr + 40, Y(SEATB), Y(PLAT), "铁台 27", side=1))
    yb = Y(120) + 30
    o.append(dimh(X(0), X(WF), yb, f"前区宽 {WF}（含两边台阶坑各 16）"))

    # ---------------- elevation, looking toward the front
    S2 = 4.4
    ex, ey = 1130, 150

    def EX(x):
        return ex + x * S2

    def EZ(z):
        return ey + (130 - z) * S2

    def eb(x0, z0, x1, z1, fill, lab=None, size=12, **kw):
        s = r(EX(x0), EZ(z1), (x1 - x0) * S2, (z1 - z0) * S2, fill, **kw)
        if lab:
            s += mt(EX((x0 + x1) / 2), EZ((z0 + z1) / 2), lab, size)
        return s

    o.append(t(EX(WF / 2), ey - 40, "② 从过道往车头看", 17, bold=True))
    pts = [(0, 0), (WF, 0), (WF - 4.5, 70), (WF - 9, 118), (WF - 22, 125), (WF / 2, 130), (22, 125), (9, 118), (4.5, 70)]
    o.append('<polygon points="' + " ".join(f"{EX(a):.1f},{EZ(b):.1f}" for a, b in pts) + '" fill="#f6f4ef" stroke="#6b6b6b" stroke-width="2.5"/>')
    # platform profile (behind the cabinet fronts)
    o.append(eb(2, 0, 50, 30, "#8d8d8d", ["铁台 高30", "（下面是电瓶）"], 11, extra='fill-opacity="0.5"'))
    o.append(eb(50, 0, 100, 43, "#6e6e6e", ["发动机盖", "高43"], 11, extra='fill-opacity="0.5"'))
    o.append(eb(100, 0, 147, 30, "#8d8d8d", ["铁台 高30"], 11, extra='fill-opacity="0.5"'))
    T = BENCH_H - 3
    o.append(eb(3, 32, 49, T - 1, "#f1e3c8", ["深抽屉或柜门", "46 × 深35 × 高34", "锅、碗、卡式炉"], 11))
    o.append(eb(51, 45, 103, T - 1, "#f1e3c8", ["浅柜 52 × 深35 × 高21", "餐具、调料"], 11))
    o.append(eb(SINK_X0, 0, 146, T, "#e6d3b3", ["水槽柜（在近处）", "45 × 43 × 67", "两个水桶", "右门外取"], 11, extra='fill-opacity="0.92"'))
    o.append(eb(3, T, 146, BENCH_H, "#b98b56"))
    o.append(eb(SINK_X0 + 1, BENCH_H, 141, 124, "#c7a06c", ["衣物高柜", "45 × 37 × 54", "四层搁板", "约 90 升"], 12, sw=2.5))
    o.append(eb(60, 78, 98, 98, "#cfe6f5", ["小窗"], 12))
    o.append(eb(10, 107, SINK_X0, 124, "#f1e3c8", ["顶柜 深22 × 高17（推拉门）"], 12, extra='stroke-dasharray="7 4"'))
    o.append(mt(EX(30), EZ(88), ["台面深只有 37"], 12, "#555"))
    o.append(dimv(EX(0) - 16, EZ(BENCH_H), EZ(0), f"台面 {BENCH_H}"))
    o.append(dimv(EX(WF) + 16, EZ(125), EZ(0), "侧边高 125", side=1))
    o.append(dimh(EX(0), EX(WF), EZ(0) + 30, f"地板处宽 {WF} · 离地 70 处宽约 140"))

    # ---------------- notes
    nx, ny = 1110, 860
    o.append(t(nx, ny, "③ 这张图说明的事", 17, "start", bold=True))
    notes = [
        ("床沿到座椅靠背一共只有 85（58 + 27）。厨房压在铁台上，过道留 43。", True),
        ("台面深只有 37。再深过道就不够。卡式炉（约 34 × 28）放得下。", False),
        ("铁台下面是电瓶，上面那一格的底板做成能掀开的，检修不用拆柜子。", False),
        ("冰箱在这一排放不下（铁台占了下半截）。以后要冰箱只能放水槽下面，", False),
        ("  那时水桶要另找位置，台面也要抬到 76。", False),
        ("马桶从床脚下拉到过道，面朝右坐，脚前有 46。用自己的滑轨托盘，", False),
        ("  让马桶横着放（买支架不买带滑轨的套装）。这一条要问检查员。", True),
        ("床垫脚那头多出的 14 会伸进过道，过道实际只剩约 29。", True),
    ]
    for i, (s, b) in enumerate(notes):
        o.append(t(nx, ny + 32 + i * 29, s, 14.5, "start", RED if b else "#1d1d1d", b))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "front-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote front-cn.svg")

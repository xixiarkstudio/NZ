#!/usr/bin/env python3
"""Assembly sheet for the bed, using the boards as measured (mm). Tail at the bottom, left wall at the left."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "WenQuanYi Zen Hei, Arial, sans-serif"
RED = "#b02a2a"
BLUE = "#1f5fa8"
DCOL, CCOL, ECOL, FCOL = "#8c6a36", "#5a3d12", "#a5814a", "#c08a3e"

FW = 1530            # floor width (measured mid-cabin)
CX = FW / 2          # centre line
SET = 20             # set-back from the rear edge of the floor
TY = SET + 1200      # line T: back face of C
D_X = (CX - 527, CX - 9, CX + 509)       # left faces of the D boards
A0 = CX - 750        # left edge of the top panels
B1W, OFFW = 898, 297
E_MID = A0 + B1W - 18
E_RIGHT = A0 + B1W + OFFW - 18
FOOT1 = TY + 18 + 598


def t(x, y, s, size=15, anchor="middle", fill="#1d1d1d", bold=False, rot=None):
    fw = ' font-weight="bold"' if bold else ""
    tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{fw}{tr}>{s}</text>'


def r(x, y, w, h, fill, stroke="#3a3a3a", sw=1.2, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def ln(x0, y0, x1, y1, stroke="#3a3a3a", sw=1.5, extra=""):
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def build():
    W, H = 1800, 1560
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 44, "明天的组装图（按你量的实际尺寸 · 单位毫米）", 28, bold=True)]
    S = 0.52
    ox, oy = 150, 150
    LEN = 2120

    def X(x):
        return ox + x * S

    def Y(y):
        return oy + (LEN - y) * S

    def box(x0, y0, x1, y1, fill, **kw):
        return r(X(x0), Y(y1), (x1 - x0) * S, (y1 - y0) * S, fill, **kw)

    def br(x, y, col="#2f3b44"):
        return f'<rect x="{X(x)-7:.1f}" y="{Y(y)-7:.1f}" width="14" height="14" fill="{col}" stroke="#fff" stroke-width="1"/>'

    o.append(t(X(FW / 2), oy - 34, "俯视图 · 下面是尾门，左边是左墙", 17, bold=True))
    o.append(box(0, 0, FW, LEN, "#f4efe6", sw=2.5, stroke="#6b6b6b"))
    # rear door pillars and the open step well on the left
    for pts in (((0, 0), (110, 0), (0, 125)), ((FW, 0), (FW - 110, 0), (FW, 125))):
        d = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)
        o.append(f'<polygon points="{d}" fill="#6b6b6b"/>')
    for cx0, sgn in ((A0, 1), (A0 + 1500, -1)):
        o.append(ln(X(cx0 + sgn * 100), Y(SET), X(cx0), Y(SET + 120), RED, 3))
    o.append(t(X(A0 + 150), Y(SET + 40), "锯掉这个角", 12, "start", RED, True))
    o.append(t(X(A0 + 1350), Y(SET + 40), "锯掉这个角", 12, "end", RED, True))
    o.append(t(X(60), Y(-30) , "门柱", 12, fill="#444"))
    o.append(t(X(FW - 60), Y(-30), "门柱", 12, fill="#444"))
    o.append(box(0, 1710, 170, LEN, "#2b2b2b", extra='fill-opacity="0.75"'))
    o.append(t(X(85), Y(2060), "台阶坑", 12, fill="#fff"))
    o.append(t(X(85), Y(2010), "从171起", 11, fill="#fff"))
    for x0 in (0, FW - 210):
        o.append(box(x0, 490, x0 + 210, 1190, "#bdbdbd", extra='fill-opacity="0.7"'))
        o.append(t(X(x0 + 105), Y(840) + 5, "轮拱", 13))
    # storage hints
    hint = 'stroke-dasharray="6 4" fill-opacity="0.45"'
    o.append(box(D_X[0] + 28, 400, D_X[1] - 10, 1210, "#c9c2dd", extra=hint))
    o.append(t(X(CX - 268), Y(800), "28寸箱", 13, fill="#55498a"))
    o.append(box(D_X[1] + 28, 540, D_X[2] - 10, 1210, "#c9c2dd", extra=hint))
    o.append(t(X(CX + 250), Y(870), "24寸箱", 13, fill="#55498a"))
    o.append(box(D_X[1] + 28, 110, D_X[2] - 10, 530, "#c9c2dd", extra=hint))
    o.append(t(X(CX + 250), Y(320), "20寸箱", 13, fill="#55498a"))
    o.append(t(X(CX - 268), Y(200), "鞋、脏衣袋", 13, fill="#666"))
    o.append(t(X(A0 + 230), Y(1380), "收纳箱", 14, fill="#666"))
    o.append(t(X(A0 + 660), Y(1380), "收纳箱", 14, fill="#666"))
    # reference lines
    o.append(ln(X(CX), Y(-40), X(CX), Y(LEN) - 0, BLUE, 1.5, 'stroke-dasharray="14 5 3 5"'))
    o.append(t(X(CX) + 6, Y(LEN) - 8, "中线", 14, "start", BLUE, True))
    o.append(ln(X(0), Y(TY), X(FW), Y(TY), BLUE, 1.5, 'stroke-dasharray="14 5 3 5"'))
    o.append(t(X(0) - 8, Y(TY) - 4, "T 线", 15, "end", BLUE, True))
    o.append(t(X(0) - 8, Y(TY) + 16, "离后边缘 1220", 12, "end", BLUE))
    # boards
    names = ("D-左", "D-中", "D-右")
    for xx, nm in zip(D_X, names):
        o.append(box(xx, SET, xx + 18, TY, DCOL))
        o.append(t(X(xx + 9), Y(SET) + 20, nm, 14, fill=DCOL, bold=True))
    o.append(box(A0, TY, A0 + 1499, TY + 18, CCOL))
    o.append(t(X(CX + 130), Y(TY) - 8, "C", 17, fill=CCOL, bold=True))
    o.append(box(A0, TY + 18, A0 + 18, FOOT1, ECOL))
    o.append(box(E_MID, TY + 18, E_MID + 18, FOOT1, ECOL))
    o.append(box(E_RIGHT, TY + 18, E_RIGHT + 18, FOOT1, ECOL))
    o.append(box(A0 + 440, TY + 170, A0 + 458, TY + 170 + 296, FCOL))
    o.append(t(X(180), Y(FOOT1) - 8, "E①（高400）", 13, "start", "#6b4d1c", True))
    o.append(t(X(E_MID) - 6, Y(FOOT1) - 8, "E②（高399）", 13, "end", "#6b4d1c", True))
    o.append(t(X(E_RIGHT) + 26, Y(FOOT1) - 8, "E③（高395）", 13, "start", "#6b4d1c", True))
    o.append(t(X(A0 + 458) + 8, Y(TY + 320) + 5, "F（B1 正中间）", 14, "start", "#8a5a1c", True))
    # panels (dashed)
    dash = 'stroke-dasharray="10 5"'
    for (x0, y0, x1, y1, lab, lx, ly) in (
            (A0, SET, A0 + 1500, SET + 600, "A（600 宽那块）", CX + 250, 60),
            (A0, SET + 600, A0 + 1500, SET + 1196, "A（596 宽那块）", CX - 380, 1150),
            (A0, SET + 1196, A0 + B1W, SET + 1796, "B1", A0 + 450, 1700),
            (A0 + B1W, SET + 1196, A0 + B1W + OFFW, SET + 1796, "余料", A0 + B1W + 150, 1700)):
        o.append(box(x0, y0, x1, y1, "none", stroke=RED, sw=2, extra=dash))
        o.append(t(X(lx), Y(ly), lab, 16, fill=RED, bold=True))
    o.append(box(E_RIGHT + 18, TY + 18, FW, FOOT1, "#e8f1e4", stroke="#5c8a4a", extra='stroke-dasharray="5 4"'))
    o.append(t(X((E_RIGHT + 18 + FW) / 2), Y(TY + 330), "空着", 14, fill="#3f6b2e", bold=True))
    o.append(t(X((E_RIGHT + 18 + FW) / 2), Y(TY + 270), "留给柜子", 14, fill="#3f6b2e", bold=True))
    # brackets installed on site
    for x in (140, 500, 1050):
        o.append(br(A0 + x, TY + 30))
    for x in (D_X[0] + 40, D_X[1] + 40, D_X[2] - 22):
        o.append(br(x, TY - 14, RED))
    for y in (150, 450):
        o.append(br(A0 + 32, TY + 18 + (80 if y == 150 else 280)))
        o.append(br(E_MID - 14, TY + 18 + y))
        o.append(br(E_RIGHT - 14, TY + 18 + y))
    for y in (60, 240):
        o.append(br(A0 + 426, TY + 170 + y))
    # dimensions for D lines
    yb = Y(0) + 40
    for xx, lab in ((D_X[0], "527"), (D_X[2], "509")):
        o.append(ln(X(xx), yb - 6, X(xx), yb + 6, BLUE, 1.5))
    o.append(ln(X(D_X[0]), yb, X(CX), yb, BLUE, 1.5))
    o.append(ln(X(CX), yb, X(D_X[2]), yb, BLUE, 1.5))
    o.append(t(X((D_X[0] + CX) / 2), yb - 7, "527", 15, fill=BLUE, bold=True))
    o.append(t(X((D_X[2] + CX) / 2), yb - 7, "509", 15, fill=BLUE, bold=True))
    o.append(t(X(CX), yb + 22, "D-中的左面在中线左边 9", 13, fill=BLUE))
    o.append(t(X(D_X[0]), yb + 22, "D-左的左面", 13, "end", BLUE))
    o.append(t(X(D_X[2]), yb + 22, "D-右的左面", 13, "start", BLUE))
    o.append(t(X(FW / 2), yb + 52, "尾门", 16, bold=True))
    o.append(t(X(-10), Y(SET / 2) + 5, "后退 20", 12, "end", BLUE))
    # legend
    ly = Y(0) + 110
    o.append(r(ox, ly, 14, 14, "#2f3b44"))
    o.append(t(ox + 22, ly + 12, "明天现场装的角码（拧在板上和地板上）", 14, "start"))
    o.append(r(ox + 330, ly, 14, 14, RED))
    o.append(t(ox + 352, ly + 12, "C 和 D 之间的角码（在巷道里的墙角，离地约 200 高）", 14, "start"))
    o.append(ln(ox, ly + 38, ox + 40, ly + 38, RED, 2, dash))
    o.append(t(ox + 50, ly + 43, "床面板的边", 14, "start"))
    o.append(ln(ox + 180, ly + 38, ox + 220, ly + 38, BLUE, 1.5, 'stroke-dasharray="14 5 3 5"'))
    o.append(t(ox + 230, ly + 43, "要在地板上画的铅笔线", 14, "start"))

    # ---------- steps
    sx = 1010
    lines = [
        ("上午：固定床（约 4.5 小时）", True),
        ("1. 拆旧床，清空，扫地。旧角码和螺丝留着。", False),
        ("2. 画线。在离后边缘 200 和 1220 两处各量出地板正中间，", False),
        ("    用 A 板的长边当直尺连成“中线”。再画 T 线（离后边缘 1220）。", False),
        ("    从中线往左量 527、9，往右量 509，画三条和中线平行的线。", False),
        ("3. 立 D：每块 D 的左面贴着自己的线，车头那一头顶到 T 线", False),
        ("    （D 在门柱里面，碰不到门柱）。", False),
        ("    把角码平的那边用短螺丝拧进地板。", False),
        ("4. 立 C：贴着三块 D 的车头端，左右居中。", False),
        ("    前面用 3 个角码拧到地板；后面用 3 个小角码把 C 和每块 D 连起来。", False),
        ("5. 把箱子推进巷道试一下。", False),
        ("5b. 靠尾门那块 A：两个后角要锯掉才放得进（做法见下）。", True),
        ("    放好后轻轻关尾门，", False),
        ("    确认不顶到门。", False),
        ("6. 盖两块 A：左右居中，先放靠尾门的，再放靠车头的。", False),
        ("    确认铅笔线正对下面的 D，用 3 毫米钻头钻约 40 深，拧长螺丝。", False),
        ("", False),
        ("晚上：床脚段（约 1.5 小时）", True),
        ("7. E①贴左边，放在 B1 左边缘正下方；E②放在 B1 右边缘正下方。", False),
        ("    先把 B1 摆上去比好位置，再用角码把 E 固定到地板。", False),
        ("8. F 放在 B1 正中间下面（左面离 B1 左边缘 440），前后居中。", True),
        ("    余料板摆上去，E③放在它右边缘正下方。", False),
        ("9. B1 和余料都往后顶紧 A 板，钻孔、拧长螺丝进 E 和 F。", False),
        ("10. 磨掉毛刺，铺床垫，两个人坐上去、跪上去试。", False),
        ("", False),
        ("要注意的", True),
        ("· A 板上的线改成：从一头量 232、750、1268（之前的 239、757、1275 作废）。", True),
        ("· 进地板和装角码只用短螺丝（T15 批头）；床面板用长螺丝（T20 批头）。", False),
        ("· C、F、E③ 比别的矮 4–5 毫米，是正常的，不用垫。余料那块会比 B1 低一点。", False),
        ("· F 比 E 矮 4 毫米：在 F 顶上垫一片硬纸板，让它顶住 B1。", False),
        ("· 锯角：先用硬纸板比着门柱剪出形状，再把纸板放到 A 板角上描线，照线锯。", True),
        ("· E① 的车头那一小段悬在左边台阶坑上面，没关系；角码装在有地板的那段。", False),
        ("· D 靠墙那面的角码如果正好对着轮拱、电钻伸不进，就拆下来往车尾方向挪。", False),
        ("· 装完后右前角 约 325 × 600 是空的，这趟放高的东西，以后装柜子。", False),
    ]
    yy = 150
    for s, bold in lines:
        if s:
            o.append(t(sx, yy, s, 16 if (bold and not s.startswith(("·", " "))) else 15, "start",
                       RED if bold else "#1d1d1d", bold and not s.startswith(" ")))
        yy += 31 if s else 16

    # ---------- which board where
    yy += 20
    o.append(t(sx, yy, "哪块板放哪（按你写在板上的尺寸认）", 16, "start", RED, True))
    rows = [("D-左 / D-中 / D-右", "三块 D 随便哪块都行（高 399–400）"),
            ("A 靠尾门", "600 × 1499 那块"), ("A 靠车头", "596 × 1500 那块"),
            ("E①（左墙边）", "596 × 400 那块"), ("E②（B1 右边缘下）", "598 × 399 那块"),
            ("E③（余料右边缘下）", "598 × 395 那块"), ("B2（597 × 598）", "这次不用，留着以后做柜子")]
    for i, (a, b) in enumerate(rows):
        o.append(t(sx, yy + 30 + i * 27, a, 14.5, "start", bold=True))
        o.append(t(sx + 230, yy + 30 + i * 27, b, 14.5, "start"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "assembly-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote assembly-cn.svg")

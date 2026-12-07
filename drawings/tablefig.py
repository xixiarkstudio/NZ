#!/usr/bin/env python3
"""Figure 7: low folding outdoor table from the 18 mm sheet-2 offcut. cm."""
import os
from final1 import V, head, table, t, RED, BLUE, PLY18, OUT

HG = "#555"


def fig():
    W, H = 2300, 1560
    L, WD, LH, LW = 40, 50, 38, 36          # half top length, top width, leg height, leg width
    TH = LH + 1.8
    m = (WD - LW) / 2
    o = head(W, H, "图 7 · 矮折叠桌（用 18 mm 第 2 张的余料）· 单位厘米",
             "桌面两半用合页对折，两条腿往里折平。打开 80 × 50，高 39.8；收起约 40 × 50 × 8，立在副驾驶座椅后面。")
    v = V(o, 200, 190, 11.0, -8, 44)
    o.append(t(v.A(L), 160, "① 侧面：打开", 19, bold=True))
    v.line(-8, 0, 2 * L + 8, 0, sw=3)
    v.box(0, LH, L, TH, PLY18, ["T1"], 11)
    v.box(L, LH, 2 * L, TH, PLY18, ["T1"], 11)
    v.box(0, 0, 1.8, LH, PLY18)
    v.box(2 * L - 1.8, 0, 2 * L, LH, PLY18)
    v.box(L - 5, LH - 1.8, L, LH, "#c9a572")
    v.box(L, LH - 1.8, L + 5, LH, "#c9a572")
    v.box(L - .6, LH - 2.4, L + .6, LH - 1.8, HG)
    v.box(1.8, LH - .8, 2.6, LH, HG)
    v.box(2 * L - 2.6, LH - .8, 2 * L - 1.8, LH, HG)
    v.line(1.8, LH - 4.6, 6.4, LH, RED, 3)
    v.line(2 * L - 1.8, LH - 4.6, 2 * L - 6.4, LH, RED, 3)
    v.text(5, LH - 7, "风钩：钩住腿，撑成 90°", 12, "start", RED)
    v.text(L, LH - 8.5, "中缝合页装在垫块 T3 下面（共 2 个）", 12)
    v.text(4, LH - 11, "↑ 腿的合页在里侧（每条腿 2 个）", 12, "start")
    v.text(5, 14, "腿 T2", 12, "start")
    v.H(0, 2 * L, TH, "桌面 80", off=-34)
    v.H(0, L, TH, "40", off=-12)
    v.H(L, 2 * L, TH, "40", off=-12)
    v.Vd(2 * L, 0, TH, "桌高 39.8", off=44)
    v.Vd(2 * L, 0, LH, "腿 38", off=14)
    v.H(L - 5, L + 5, LH - 1.8, "垫块 5 + 5", off=16, up=False, size=11)
    p = V(o, 1300, 190, 11.0, -8, 52)
    o.append(t(p.A(L), 160, "② 桌面底下（翻过来看）", 19, bold=True))
    p.box(0, 0, L, WD, PLY18, extra='fill-opacity="0.55"')
    p.box(L, 0, 2 * L, WD, PLY18, extra='fill-opacity="0.55"')
    for x0, x1 in ((1.8, 1.8 + LH), (2 * L - 1.8 - LH, 2 * L - 1.8)):
        p.box(x0, m, x1, WD - m, "#e7d3ab", ["腿 T2 折平后", "38 × 36"], 12, extra='stroke-dasharray="6 4"')
    for x0 in (0, 2 * L - 1.8):
        p.box(x0, m, x0 + 1.8, WD - m, PLY18)
    for y0 in (0, WD - 6.5):
        p.box(L - 5, y0, L, y0 + 6.5, "#c9a572")
        p.box(L, y0, L + 5, y0 + 6.5, "#c9a572")
        p.box(L - 1.8, y0 + 0.75, L + 1.8, y0 + 5.75, HG, extra='fill-opacity="0.7"')
    for x0 in (1.8, 2 * L - 2.6):
        for y0 in (m + 4, WD - m - 9):
            p.box(x0, y0, x0 + 0.8, y0 + 5, HG)
    p.line(L, 6.5, L, WD - 6.5, RED, 2, dash="6 4")
    p.text(L, WD + 3.5, "垫块 T3 6.5 × 5（4 块），只在两边，腿从中间折过去", 12, dy=2)
    p.H(0, 2 * L, 0, "80", off=26, up=False)
    p.Vd(0, 0, WD, "桌面宽 50", off=-14, left=True)
    p.Vd(2 * L, m, WD - m, "腿宽 36", off=14)
    p.Vd(2 * L, 0, m, "7", off=14)
    p.H(1.8, 1.8 + LH, 0, "腿折平 38", off=6, up=False, size=11)
    f = V(o, 90, 880, 11.0, -8, 20)
    o.append(t(f.A(L / 2), 850, "③ 收起来（侧面）", 19, bold=True))
    f.box(0, 0, L, 1.8, PLY18, ["T1"], 10)
    f.box(1.8, 1.9, 1.8 + LH, 3.7, "#e7d3ab", ["腿"], 10)
    f.box(1.8, 4.3, 1.8 + LH, 6.1, "#e7d3ab", ["腿"], 10)
    f.box(0, 6.2, L, 8.0, PLY18, ["T1"], 10)
    f.box(L - 5, 1.8, L, 3.6, "#c9a572", extra='fill-opacity="0.5"')
    f.box(L - 5, 4.4, L, 6.2, "#c9a572", extra='fill-opacity="0.5"')
    f.box(L, 3.4, L + .8, 4.6, HG)
    f.H(0, L, 0, "40", off=20, up=False)
    f.Vd(L, 0, 8, "约 8", off=30)
    f.text(L / 2, 13, "桌面底对底合起来，腿夹在中间。", 12)
    f.text(L / 2, 11, "合不严差几毫米，用绑带捆住。", 12)
    rows = [["编号", "名称", "板厚", "尺寸（厘米）", "块数", "说明"],
            ["T1", "桌面（半张）", "18", "40 × 50", "2", "店里裁；两半底面朝里对折"],
            ["T2", "腿", "18", "38 × 36", "2", "店里裁；合页装在腿的里侧，只能往里折"],
            ["T3", "中缝垫块", "18", "6.5 × 5", "4", "!从店里裁的 5 宽那条上自己截 4 段；胶 + 螺丝固定在桌面底下靠中缝的四个角"],
            ["—", "合页 50 mm", "", "", "6", "中缝 2 个（装在垫块下面）；每条腿 2 个"],
            ["—", "风钩 65 mm", "", "", "2", "!一头装腿的里侧，一头装桌面底下；打开时钩上，腿才不会自己折回去"]]
    ny = table(o, 700, 870, "折叠桌板件和五金", rows, [58, 130, 60, 130, 54, 760]) + 30
    for i, s in enumerate(["· 做法：① 四块垫块用胶和螺丝固定（螺丝从垫块往桌面拧，长度不超过 30 mm）。② 两半桌面底朝上并排，中缝对齐，把 2 个合页装在垫块上。",
                           "  ③ 腿立在桌面两头，合页装在里侧。④ 把腿扶到 90°，比着位置装风钩。⑤ 棱和角用砂纸磨圆，六面刷清漆（放室外用）。",
                           "· 这是放饭菜的矮桌，不能坐人、不能踩。中缝的垫块和合页是受力的地方，螺丝要拧满。",
                           "· 腿最长只能是半张桌面减 2（折平要让开中缝），所以桌面 80 时桌高最高 39.8。",
                           "· 收起后立在副驾驶座椅后面的铁台上（40 那边朝下）。座椅靠背到隔墙最窄处要有 9 以上，待量。"]):
        o.append(t(700, ny + i * 26, s, 14, "start"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    open(os.path.join(OUT, "build-7-table-cn.svg"), "w").write(fig())
    print("ok")

#!/usr/bin/env python3
"""Figure 4: water containers. Sink cabinet (R13 curve) holds two 20L cans on dollies;
for the inspection, one more grey in the middle cabinet and one more fresh in the right cell."""
import os, math
from final1 import V, head, table, poly, t, mt, r, ln, RED, BLUE, PLY18, PLY12, BEN, GREY, OUT

WATER, GREYW, TRAY, CURVE = "#cfe3f3", "#c9c4b8", "#e9d6ae", "#e3c9a0"
K3A, K3B = 55.0, 56.8
R, CX, CY = 13.0, 17.5, 223.8          # curve: outer R13, centre
CW, CD, CH = 23.6, 29.6, 38.1          # Rotaform 20L: W x L x H
CAST = 4.4                             # dolly top (castor 3.2 est + 12 ply)
YB = 248.5                             # can back face (0.3 off the partition)
YF = YB - CD                           # can front face 218.9
LX = (6.8, 31.0)                       # can left edges in the sink cabinet


def arc(cx, cy, rr, a0, a1, n=24):
    return [(cx + rr * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + rr * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def mpoly(v, pts, fill, stroke="#3a3a3a", sw=1.3, extra=""):
    return poly([(v.A(x), v.B(y)) for x, y in pts], fill, stroke, sw, extra)


def sink():
    W, H = 1900, 3000
    o = head(W, H, "图 4 · 水桶：水槽柜两个 + 验车时再加两个 · 单位厘米",
             "桶都是 Rotaform 20L（23.6 宽 × 29.6 深 × 38.1 高）。水槽柜左前角弧形 R13。轮子高度、存水弯高度是估的，买到实物再改。")
    o.append('<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2e7d32"/></marker></defs>')
    # ================= plan
    p = V(o, 110, 200, 11.0, -8, 253)
    o.append(t(p.A(70), 150, "① 俯视（台面拿掉，看柜子里面）", 19, bold=True))
    p.box(-8, 248.8, 152, 250, PLY12, stroke="#7a5a2c")
    p.text(80, 251.2, "隔墙 P1", 11)
    p.box(0, 196, 16, 235, "#cfcfcf", stroke="#6b6b6b", extra='stroke-dasharray="6 4"')
    p.text(-1, 199, "左台阶坑", 10, "end", "#555")
    p.line(0, 196, 0, 250, "#2e7d32", 4)
    # pit cover K14 (inside the curve, x 6.3-16)
    pc = [(6.3, 235), (16, 235)] + [pt for pt in arc(CX, CY, R - 1, 263, 201) if pt[0] <= 16.01 and pt[0] >= 6.29]
    o.append(mpoly(p, pc, "#d8c7a4", extra='fill-opacity="0.8" stroke-dasharray="4 3"'))
    p.text(11, 233, "K14 坑盖", 9)
    # panels
    p.box(4.5, CY, 6.3, 248.8, PLY18)
    o.append(mpoly(p, arc(CX, CY, R, 180, 270) + arc(CX, CY, R - 1, 270, 180), "#7a5a2c"))
    p.text(-2, 214, "C1 弧形 R13", 11, "end", "#7a5a2c")
    p.box(17.5, 210.8, 22.5, 212.6, PLY18)
    p.text(20, 207.0, "K13", 9)
    p.box(K3A, 210.8, K3B, 248.8, PLY18)
    p.box(104.1, 210.8, 105.9, 248.8, PLY18)
    p.box(142.7, 210.8, 144.5, 248.8, PLY18)
    p.box(92.4, 210.8, 94.2, 212.8, PLY18)
    p.box(93.5, 196, 146.5, 209.2, "#dfe3e6", ["冰箱"], 11, stroke="#555")
    # sink cabinet doors
    for (a0, a1, hx, sgn) in ((17.7, 36.7, 17.7, 1), (36.9, 55.9, 55.9, -1)):
        p.box(a0, 209.6, a1, 210.8, PLY12)
        w = a1 - a0
        o.append(f'<path d="M {p.A(hx + sgn * w):.1f} {p.B(210.2):.1f} A {w*p.S:.1f} {w*p.S:.1f} 0 0 {1 if sgn > 0 else 0} {p.A(hx):.1f} {p.B(210.2 - w):.1f}" fill="none" stroke="{BLUE}" stroke-width="1.3" stroke-dasharray="6 4"/>')
    p.text(36.8, 199.5, "两扇门各 19", 11, fill=BLUE)
    p.box(56.1, 209.6, 74.6, 210.8, PLY12)
    p.box(74.8, 209.6, 93.3, 210.8, PLY12)
    p.text(74.6, 205.5, "折叠门 2 × 18.5", 11, fill=BLUE)
    # two cans on dollies
    for i, lx in enumerate(LX):
        p.box(lx + 0.5, YF + 0.5, lx + CW - 0.5, YB - 0.5, TRAY, stroke="#7a5a2c", sw=1.6)
        p.box(lx, YF, lx + CW, YB, GREYW if i == 0 else WATER, extra='fill-opacity="0.85"')
    p.note(LX[0] + CW / 2, 240, ["桶 A", "20L"], 13)
    p.note(LX[1] + CW / 2, 240, ["桶 B", "20L"], 13)
    p.text(42.8, 222, "清 / 灰按接管定", 10)
    # batten
    p.box(8.0, 217.1, K3A, 218.9, "#8b5a2b")
    p.text(31, 215.5, "挡条 K16（右头搭扣扣 K3，左头插销插进 K14）", 10, fill="#8b5a2b")
    # sink + tap
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{15*p.S:.1f}" fill="none" stroke="#666" stroke-width="1.2" stroke-dasharray="5 4"/>')
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{1.6*p.S:.1f}" fill="#777"/>')
    p.text(27.7, 232.2, "下水口", 9)
    o.append(f'<circle cx="{p.A(10.5):.1f}" cy="{p.B(243.5):.1f}" r="{1.75*p.S:.1f}" fill="{BLUE}"/>')
    # middle: inspection grey can, on the floor
    p.box(57.3, YF, 57.3 + CW, YB, GREYW, ["验车时", "灰水 20L", "直接放地上"], 12, extra='stroke-dasharray="6 4" fill-opacity="0.7"')
    p.note(92.5, 234, ["锅 碗"], 13)
    # right cell: inspection fresh can
    p.box(110.0, 214.0, 110.0 + CW, 214.0 + CD, WATER, ["验车时", "清水 20L", "平时：电池"], 12, extra='stroke-dasharray="6 4" fill-opacity="0.7"')
    p.box(144.5, 212.8, 146.5, 246.8, "#c0392b", extra='fill-opacity="0.6"')
    p.text(147.5, 230, "K10 侧门 →", 10, "start", RED)
    # hoses
    p.line(29.5, 245.5, 110, 245.5, BLUE, 2.5, dash="8 4")
    p.text(80, 246.6, "清水管：穿 104.1 隔板和 K3 的孔", 9, fill=BLUE)
    p.line(31, 236, 69, 236, "#6d4c41", 2.5, dash="3 3")
    p.text(44, 237.2, "灰水管（验车时，穿 K3）", 9, fill="#6d4c41")
    for hx in (K3A, 104.1):
        p.box(hx - 0.2, 244.5, hx + 2.0, 246.5, "#fff", stroke=BLUE, sw=1.5)
    # moving-out arrows
    for pts in (((LX[1] + CW / 2, 226), (LX[1] + CW / 2, 196)), ((LX[0] + CW / 2, 233), (LX[1] + 6, 233))):
        d = " ".join(f"{'M' if i == 0 else 'L'} {p.A(a):.1f} {p.B(b):.1f}" for i, (a, b) in enumerate(pts))
        o.append(f'<path d="{d}" fill="none" stroke="#2e7d32" stroke-width="3" marker-end="url(#ah)"/>')
    p.text(57, 190.5, "拿桶：先拆挡条，桶 B 直着拉出；再把桶 A 往右推，拉出", 11, "start", "#2e7d32")
    # dims
    p.H(6.3, K3A, 248.8, "水槽柜内 48.7", off=-40)
    p.H(K3B, 104.1, 248.8, "中间柜内 47.3", off=-40)
    p.H(105.9, 142.7, 248.8, "右格内 36.8", off=-40)
    p.H(LX[0], LX[1] + CW, 248.8, "两桶 47.8", off=-14)
    p.H(22.5, K3A, 196, "门洞 32.5", off=0, up=False)
    p.H(K3B, 92.4, 196, "门洞 35.6", off=0, up=False)
    p.Vd(LX[1] + CW, YF, YB, "29.6", off=-6, left=True)
    p.H(4.5, CX, CY, "R13", off=-4, col="#7a5a2c", size=11)

    # ================= front section
    s = V(o, 110, 1360, 11.0, -8, 74)
    o.append(t(s.A(70), 1318, "② 正面剖开（坐在床上往车头看，门和挡条拿掉）", 19, bold=True))
    s.box(0, -25.5, 16, 0, "#cfcfcf", stroke="#6b6b6b")
    s.box(6.3, -1.8, 16, 0, "#d8c7a4")
    s.text(11, -8, "K14", 9)
    s.box(133, -25.5, 149, 0, "#cfcfcf", stroke="#6b6b6b")
    s.line(16, 0, 133, 0, sw=3)
    s.box(4.5, -25.5, 6.3, 68.2, PLY18)
    s.box(K3A, 0, K3B, 68.2, PLY18)
    s.box(104.1, 0, 105.9, 68.2, PLY18)
    s.box(142.7, -25.5, 144.5, 68.2, PLY18)
    s.box(4.5, 68.2, 144.5, 70, BEN)
    s.box(105.9, 0, 142.7, 1.8, PLY18)
    s.box(12.7, 55, 42.7, 70, "#b8c0c6", ["水槽 Ø30 深 15"], 11, extra='fill-opacity="0.8"')
    s.box(25.7, 42.5, 29.7, 55, "none", stroke=RED, sw=2, extra='stroke-dasharray="5 4"')
    s.text(31, 50, "存水弯 + 接管：只有 12.5（等实测）", 11, "start", RED)
    # sink cabinet cans
    for i, lx in enumerate(LX):
        s.box(lx + 0.5, 3.2, lx + CW - 0.5, CAST, TRAY, stroke="#7a5a2c")
        for cx in (lx + 2.5, lx + CW - 2.5):
            o.append(f'<circle cx="{s.A(cx):.1f}" cy="{s.B(1.6):.1f}" r="{1.6*s.S:.1f}" fill="#555"/>')
        s.box(lx, CAST, lx + CW, CAST + CH, GREYW if i == 0 else WATER, ["桶 " + "AB"[i], "20L", "高 38.1"], 13)
    # middle + right
    s.box(57.3, 0, 57.3 + CW, CH, GREYW, ["验车时", "灰水 20L", "放地上"], 12, extra='stroke-dasharray="6 4" fill-opacity="0.7"')
    s.box(110.0, 1.8, 110.0 + CW, 1.8 + CH, WATER, ["验车时", "清水 20L"], 12, extra='stroke-dasharray="6 4" fill-opacity="0.7"')
    s.box(105.9, 42, 142.7, 43.2, PLY12)
    s.text(124.3, 46, "K6 隔板 离地 42（活动）", 10)
    s.text(124.3, 58, "上格（不放调料）", 11)
    s.text(92.5, 30, "锅 碗", 13)
    # hose holes
    for hx in (K3A, 104.1):
        o.append(f'<circle cx="{s.A(hx + 0.9):.1f}" cy="{s.B(62):.1f}" r="{1.5*s.S:.1f}" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
    s.text(80, 63.5, "清水管孔 Ø3（离地约 62）", 10, fill=BLUE)
    s.line(29.7, 44, 69, 39.5, "#6d4c41", 3, dash="3 3")
    s.text(62, 44, "灰水管（验车时）", 10, "start", "#6d4c41")
    # dims
    s.Vd(LX[1] + CW, 0, CAST + CH, f"{CAST + CH:.1f}", off=-12, left=True)
    s.text(LX[1] + CW / 2, -3.5, "滑板 + 轮 共 4.4（估）", 10)
    s.Vd(6.3, 0, 55, "水槽底离地 55", off=40, size=11)
    s.Vd(29.7, CAST + CH, 55, "12.5", off=12)
    s.Vd(57.3 + CW, 0, CH, "38.1", off=12)
    s.Vd(144.5, 0, 68.2, "台面下 68.2", off=14, size=11)
    s.Vd(142.7, 1.8, 42, "40.2", off=-12, left=True, size=11)
    s.H(6.3, K3A, 0, "48.7", off=34, up=False)
    s.H(K3B, 104.1, 0, "47.3", off=34, up=False)
    s.H(105.9, 142.7, 0, "36.8", off=34, up=False)
    s.H(LX[0], LX[0] + CW, 0, "23.6", off=62, up=False)
    s.H(LX[1], LX[1] + CW, 0, "23.6", off=62, up=False)

    # ================= table
    rows = [["桶", "放哪", "怎么放", "什么时候用"],
            ["桶 A 20L", "水槽柜左（在下水口下面）", "直接放地上；滑板 + 轮子以后再加", "平时"],
            ["桶 B 20L", "水槽柜右", "直接放地上；滑板 + 轮子以后再加", "平时"],
            ["灰水 20L", "中间柜左", "直接放地上，不加滑板", "验车 / 3 个人"],
            ["清水 20L", "右格（电池格）", "直接放 K7 上，从 K10 侧门进出", "验车 / 3 个人"]]
    yy = table(o, 60, 2560, "四个桶：Rotaform Jerry Can 20L Industrial，官网 $25.69 一个（Natural 不打孔，12/6 查）", rows, [130, 330, 420, 200], 16, 34)
    notes = ["!盖子不含，要另买（价格没查）。官网标题写 58mm 盖、正文写 63mm 口，买前问清楚。",
             "!桶 A、B 哪个装清水哪个装灰水，等存水弯量完、看怎么好接再定。灰水桶顶要比存水弯出口低。",
             "过绿证时四个桶都直接放地上，不装滑板。桶顶 38.1，存水弯多出 4.4，有 16.9。K3 的位置：做柜子时把两个桶放进去，比着定（图上按两桶 47.2 + 留 1.5 算）。",
             "清水 20 + 20 = 40，灰水 20 + 20 = 40，3 个人够（各要 36）。灰水桶都要有通气管通到车外。"]
    for i, n_ in enumerate(notes):
        col = RED if n_.startswith("!") else "#1d1d1d"
        o.append(t(60, yy + 38 + i * 32, "· " + n_.lstrip("!"), 16, "start", col))
    return o


if __name__ == "__main__":
    o = sink()
    o.append("</svg>")
    with open(os.path.join(OUT, "build-4-sink-cn.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(o))
    print("ok")

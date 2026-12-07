#!/usr/bin/env python3
"""Figure 4: water containers. Sink cabinet (45-degree corner panel) holds two 20L cans on dollies;
for the inspection, one more grey in the middle cabinet and one more fresh in the right cell."""
import os, math
from final1 import V, head, table, poly, t, mt, r, ln, RED, BLUE, PLY18, PLY12, BEN, GREY, OUT

WATER, GREYW, TRAY, CURVE = "#cfe3f3", "#c9c4b8", "#e9d6ae", "#e3c9a0"
K3A, K3B = 55.0, 56.8
R, CX, CY = 8.0, 12.5, 218.8            # 45-degree corner panel: leg 8
CW, CD, CH = 23.0, 29.0, 48.0          # RV Mega 25L jerry can: W x D x H (web page)
CAST = 4.4                             # dolly top (castor 3.2 est + 12 ply)
YB = 248.5                             # can back face (0.3 off the partition)
YF = YB - CD                           # can front face 218.9
LX = (7.2, 31.1)                       # can left edges in the sink cabinet


def arc(cx, cy, rr, a0, a1, n=24):
    return [(cx + rr * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + rr * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def mpoly(v, pts, fill, stroke="#3a3a3a", sw=1.3, extra=""):
    return poly([(v.A(x), v.B(y)) for x, y in pts], fill, stroke, sw, extra)


def sink():
    W, H = 1900, 3000
    o = head(W, H, "图 4 · 水桶：水槽柜两个 + 验车时再加两个 · 单位厘米",
             "水槽柜两个 RV Mega 25L（网页尺寸 23 宽 × 29 深 × 48 高）。验车时中间柜加两个 12L 小桶（图上大小是示意）。")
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
    pc = [(6.3, 235), (16, 235), (16, 212.6), (6.3, 212.6)]
    o.append(mpoly(p, pc, "#d8c7a4", extra='fill-opacity="0.8" stroke-dasharray="4 3"'))
    p.text(11, 233, "K14 坑盖", 9)
    # panels
    p.box(4.5, 210.8, 6.3, 248.8, PLY18)
    p.box(6.3, 210.8, 22.5, 212.6, PLY18)
    p.text(12, 207.0, "K13（固定）", 9)
    p.box(K3A, 210.8, K3B, 248.8, PLY18)
    p.box(104.1, 210.8, 105.9, 248.8, PLY18)
    p.box(142.7, 210.8, 144.5, 248.8, PLY18)
    p.box(92.4, 210.8, 94.2, 212.8, PLY18)
    p.box(93.5, 196, 146.5, 209.2, "#dfe3e6", ["冰箱"], 11, stroke="#555")
    # sink cabinet doors
    p.box(17.7, 209.6, 36.7, 210.8, PLY12)
    p.box(36.9, 209.6, 55.9, 210.8, PLY12)
    p.text(36.8, 199.5, "折叠门 2 × 19（合页在 K3，往右折；左片按钮锁扣 K13）", 11, fill=BLUE)
    p.box(56.1, 209.6, 74.6, 210.8, PLY12)
    p.box(74.8, 209.6, 93.3, 210.8, PLY12)
    p.text(74.6, 205.5, "对开门 2 × 18.5", 11, fill=BLUE)
    # two cans on dollies
    for i, lx in enumerate(LX):
        p.box(lx, YF, lx + CW, YB, GREYW if i == 0 else WATER, extra='fill-opacity="0.85"')
    p.note(LX[0] + CW / 2, 240, ["桶 A", "25L"], 13)
    p.note(LX[1] + CW / 2, 240, ["桶 B", "25L"], 13)
    p.text(42.8, 222, "清 / 灰按接管定", 10)
    # batten
    p.box(8.0, 217.1, K3A, 218.9, "#8b5a2b")
    p.text(31, 215.5, "挡条 K16（右头搭扣扣 K3，左头插销插进 K14）", 10, fill="#8b5a2b")
    # sink + tap
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{15*p.S:.1f}" fill="none" stroke="#666" stroke-width="1.2" stroke-dasharray="5 4"/>')
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{1.6*p.S:.1f}" fill="#777"/>')
    p.text(27.7, 232.2, "下水口", 9)
    o.append(f'<circle cx="{p.A(46):.1f}" cy="{p.B(243.5):.1f}" r="{1.75*p.S:.1f}" fill="{BLUE}"/>')
    # middle: inspection grey can, on the floor
    p.box(57.3, 224.5, 79.3, YB, GREYW, ["验车时", "灰水 12L", "（示意）"], 12, extra='stroke-dasharray="6 4" fill-opacity="0.7"')
    p.box(80.3, 224.5, 102.3, YB, WATER, ["验车时", "清水 12L", "（示意）"], 12, extra='stroke-dasharray="6 4" fill-opacity="0.7"')
    p.text(79, 217, "锅 碗（上面是餐具抽屉 D1，见图 4-2）", 11)
    # right cell: inspection fresh can
    p.note(124.3, 230, ["电池"], 13)
    p.box(144.5, 212.8, 146.5, 246.8, "#c0392b", extra='fill-opacity="0.6"')
    p.text(147.5, 230, "K10 侧门 →", 10, "start", RED)
    # hoses
    p.line(46, 247.6, 91, 247.6, BLUE, 2.5, dash="8 4")
    p.text(107, 247.2, "← 清水管（验车时）：穿 K3 的孔", 9, "start", BLUE)
    p.line(31, 229, 62, 229, "#6d4c41", 2.5, dash="3 3")
    p.text(44, 227.6, "灰水管（验车时，穿 K3）", 9, fill="#6d4c41")
    for hx in (K3A,):
        p.box(hx - 0.2, 246.6, hx + 2.0, 248.6, "#fff", stroke=BLUE, sw=1.5)
    # moving-out arrows
    for pts in (((LX[1] + CW / 2, 226), (LX[1] + CW / 2, 196)), ((LX[0] + CW / 2, 233), (LX[1] + 6, 233))):
        d = " ".join(f"{'M' if i == 0 else 'L'} {p.A(a):.1f} {p.B(b):.1f}" for i, (a, b) in enumerate(pts))
        o.append(f'<path d="{d}" fill="none" stroke="#2e7d32" stroke-width="3" marker-end="url(#ah)"/>')
    p.text(57, 190.5, "拿桶：先拆挡条，桶 B 直着拉出；再把桶 A 往右推，拉出（门合页要能开到 110° 以上）", 11, "start", "#2e7d32")
    # dims
    p.H(6.3, K3A, 248.8, "水槽柜内 48.7", off=-40)
    p.H(K3B, 104.1, 248.8, "中间柜内 47.3", off=-40)
    p.H(105.9, 142.7, 248.8, "右格内 36.8", off=-40)
    p.H(LX[0], LX[1] + CW, 248.8, "两桶 46.9", off=-14)
    p.H(22.5, K3A, 196, "门洞 32.5", off=0, up=False)
    p.H(K3B, 92.4, 196, "门洞 35.6", off=0, up=False)
    p.Vd(LX[1] + CW, YF, YB, "29", off=-6, left=True)

    # ================= front section
    s = V(o, 110, 1360, 11.0, -8, 79)
    o.append(t(s.A(70), 1318, "② 正面剖开（坐在床上往车头看，门和挡条拿掉）", 19, bold=True))
    s.box(0, -25.5, 16, 0, "#cfcfcf", stroke="#6b6b6b")
    s.box(6.3, -1.8, 16, 0, "#d8c7a4")
    s.text(11, -8, "K14", 9)
    s.box(133, -25.5, 149, 0, "#cfcfcf", stroke="#6b6b6b")
    s.line(16, 0, 133, 0, sw=3)
    s.box(4.5, -25.5, 6.3, 72.4, PLY18)
    s.box(K3A, 0, K3B, 72.4, PLY18)
    s.box(104.1, 0, 105.9, 72.4, PLY18)
    s.box(142.7, -25.5, 144.5, 72.4, PLY18)
    s.box(4.5, 72.4, 144.5, 75, BEN)
    s.box(105.9, 0, 142.7, 1.8, PLY18)
    s.box(12.7, 60, 42.7, 75, "#b8c0c6", ["水槽 Ø30 深 15"], 11, extra='fill-opacity="0.8"')
    s.box(25.7, 48, 29.7, 60, "none", stroke=RED, sw=2, extra='stroke-dasharray="5 4"')
    s.text(34, 56.5, "存水弯横着装：有 12", 11, "start", RED)
    # sink cabinet cans
    for i, lx in enumerate(LX):
        s.box(lx, 0, lx + CW, CH, GREYW if i == 0 else WATER, ["桶 " + "AB"[i], "25L", "高 48"], 13)
    # middle + right
    s.box(57.3, 0, 79.3, 30, GREYW, ["验车时", "灰水 12L", "（示意）"], 12, extra='stroke-dasharray="6 4" fill-opacity="0.7"')
    s.box(80.3, 0, 102.3, 30, WATER, ["验车时", "清水 12L", "（示意）"], 12, extra='stroke-dasharray="6 4" fill-opacity="0.7"')
    s.box(92.4, 62.2, 94.2, 72.4, PLY18)
    s.box(56.8, 63.4, 92.4, 65.2, PLY18)
    s.box(56.8, 62.2, 58.6, 65.2, PLY18)
    s.box(90.6, 62.2, 92.4, 65.2, PLY18)
    s.box(56.8, 66.5, 58.6, 68.5, PLY18)
    s.box(90.6, 66.5, 92.4, 68.5, PLY18)
    s.box(57.1, 65.2, 92.1, 66.4, TRAY)
    s.text(74.6, 69, "抽屉板 D1（35 × 31），上面净高 6", 11)
    s.text(74.6, 60.3, "上下木条 D4 夹住板（不用滑轨）", 10)
    s.text(124.3, 20, "电池", 13)
    s.box(105.9, 42, 142.7, 43.2, PLY12)
    s.text(124.3, 46, "K6 隔板 离地 42（活动）", 10)
    s.text(124.3, 58, "上格（不放调料）", 11)
    s.text(80, 44, "锅 碗", 13)
    # hose holes
    for hx in (K3A,):
        o.append(f'<circle cx="{s.A(hx + 0.9):.1f}" cy="{s.B(58):.1f}" r="{1.5*s.S:.1f}" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
    s.text(59.5, 57.5, "← 清水管孔 Ø3（离地约 58，在抽屉下面）", 10, "start", BLUE)
    s.line(29.7, 53, 68, 32, "#6d4c41", 3, dash="3 3")
    s.text(60, 50, "灰水管（验车时）", 10, "start", "#6d4c41")
    # dims
    s.Vd(LX[1] + CW, 0, CH, "48", off=-12, left=True)
    s.Vd(6.3, 0, 60, "水槽底离地 60", off=40, size=11)
    s.Vd(29.7, CH, 60, "12", off=12)
    s.Vd(144.5, 0, 72.4, "台面下 72.4", off=14, size=11)
    s.Vd(142.7, 1.8, 42, "40.2", off=-12, left=True, size=11)
    s.H(6.3, K3A, 0, "48.7", off=34, up=False)
    s.H(K3B, 104.1, 0, "47.3", off=34, up=False)
    s.H(105.9, 142.7, 0, "36.8", off=34, up=False)
    s.H(LX[0], LX[0] + CW, 0, "23", off=62, up=False)
    s.H(LX[1], LX[1] + CW, 0, "23", off=62, up=False)

    # ================= table
    rows = [["桶", "放哪", "怎么放", "什么时候用"],
            ["桶 A 25L", "水槽柜左（在下水口下面）", "直接放地上", "平时"],
            ["桶 B 25L", "水槽柜右", "直接放地上", "平时"],
            ["灰水 12L", "中间柜左", "直接放地上，不加滑板", "验车 / 3 个人"],
            ["清水 12L", "中间柜右", "直接放地上；验车时把水龙头的吸水管换到这个桶", "验车 / 3 个人"]]
    yy = table(o, 60, 2560, "大桶：RV Mega「25 litre Jerry Can with Cap」SKU 8009975，$29.99，带盖。小桶：Bunnings Marquee 12L 带龙头 I/N 0211092，$22.60（12/7 查）", rows, [130, 330, 420, 200], 16, 34)
    notes = ["!大桶尺寸是网页写的（高 48 × 宽 23 × 深 29），到货先量；只能网购。小桶 12L 的尺寸网页没写，到店量：每个宽 23 以内就能并排放。放不下就叠放：灰水在下，上面加一块活动隔板放清水（每个桶高 28 以内）。",
             "!存水弯横着装（U 弯和清洗盖朝下）：水槽下水口 → 存水弯 → 软管 → 灰水桶。桶 A、B 哪个装灰水，接管时看怎么顺再定。",
             "桶都直接放地上。桶顶 48，到水槽底 12。以后要加滑板和轮子（约 4.4 高）就只剩 7.6，加之前先试。两桶宽 46，柜内净宽 48.7。",
             "清水 25 + 12 = 37，灰水 25 + 12 = 37，3 个人各要 36，刚好够（10L 的不够）。两个桶能不能合起来算没有明文，要问检查员。灰水桶都要有通气管通到车外。"]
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

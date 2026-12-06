#!/usr/bin/env python3
"""Figure 4: four water containers under the counter (sink cabinet + middle cabinet)."""
import os
from final1 import V, head, table, poly, t, mt, r, ln, RED, BLUE, PLY18, PLY12, BEN, GREY, OUT

WATER, GREYW, TRAY = "#cfe3f3", "#c9c4b8", "#e9d6ae"
K3A, K3B = 55.0, 56.8           # new middle upright
CAST = 4.4                      # dolly top above floor (castor 3.2 est + 12 ply)


def sink():
    W, H = 1900, 3160
    o = head(W, H, "图 4 · 橱柜下面放 4 个水桶（方案）· 单位厘米",
             "清水 25 + 11，灰水 25 + 11。水槽柜不做弧形。轮子高度、存水弯高度是估的，买到实物再改。")
    o.append('<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2e7d32"/></marker></defs>')
    # ================= plan
    p = V(o, 140, 190, 14.0, -8, 253)
    o.append(t(p.A(50), 150, "① 俯视（台面拿掉，看柜子里面）", 19, bold=True))
    p.box(-8, 248.8, 110, 250, PLY12, stroke="#7a5a2c")
    p.text(50, 251.2, "隔墙 P1", 11)
    p.box(0, 196, 16, 235, "#cfcfcf", stroke="#6b6b6b", extra='stroke-dasharray="6 4"')
    p.text(8, 198, "台阶坑", 10, fill="#555")
    p.line(0, 196, 0, 250, "#2e7d32", 4)
    p.text(-4, 222, "左门", 12, fill="#2e7d32", rot=-90)
    p.box(4.5, 210.8, 6.3, 248.8, PLY18)
    p.box(K3A, 210.8, K3B, 248.8, PLY18)
    p.box(104.1, 210.8, 105.9, 248.8, PLY18)
    p.box(92.4, 210.8, 94.2, 212.8, PLY18)
    p.box(93.5, 196, 110, 209.2, "#dfe3e6", ["冰箱"], 11, stroke="#555")
    # sink cabinet doors (two, hinged at ends)
    for (a0, a1, hx, sgn) in ((4.8, 29.8, 4.8, 1), (30.0, 55.9, 55.9, -1)):
        p.box(a0, 209.6, a1, 210.8, PLY12)
        w = a1 - a0
        o.append(f'<path d="M {p.A(hx + sgn * w):.1f} {p.B(210.2):.1f} A {w*p.S:.1f} {w*p.S:.1f} 0 0 {1 if sgn > 0 else 0} {p.A(hx):.1f} {p.B(210.2 - w):.1f}" fill="none" stroke="{BLUE}" stroke-width="1.3" stroke-dasharray="6 4"/>')
    p.text(30, 202, "水槽柜两扇门，各 25", 11, fill=BLUE)
    # bifold middle
    p.box(56.0, 209.6, 74.6, 210.8, PLY12)
    p.box(74.8, 209.6, 93.3, 210.8, PLY12)
    p.text(74.6, 207.2, "中间柜折叠门 2 × 18.6", 11, fill=BLUE)
    # grey 25 on slide-out tray (sink cabinet)
    p.box(6.3, 216, 7.6, 247.5, "#777")
    p.box(53.7, 216, K3A, 247.5, "#777")
    p.box(7.6, 216.5, 53.7, 247.3, TRAY, stroke="#7a5a2c", sw=1.6)
    p.box(8.25, 217.4, 53.05, 246.4, GREYW)
    p.note(40.5, 238, ["灰水 25（躺着放）", "44.8 × 29 × 高 28.5"], 14)
    p.text(30.5, 214.3, "抽拉托板 + 两条锁定滑轨（拉出来悬在台阶坑上，不碰地）", 12, fill="#7a5a2c")
    # middle: fresh 25 dolly, grey11 dolly + shelf + fresh11
    p.box(57.0, 213.0, 86.5, 243.0, TRAY, stroke="#7a5a2c", sw=1.6)
    p.box(57.5, 213.5, 86.0, 242.5, WATER, ["清水 25", "28.5 × 29 × 高 44.8", "直着拉出"], 14)
    p.box(87.0, 213.3, 104.0, 248.3, TRAY, stroke="#7a5a2c", sw=1.6)
    p.box(87.5, 213.8, 103.5, 247.8, GREYW, ["灰水 11", "16 × 34", "上面隔板放", "清水 11"], 13)
    p.box(56.8, 211.0, 92.4, 212.8, "#8b5a2b")
    p.text(70, 211.9, "挡条 + 两头搭扣", 9, fill="#fff", dy=3)
    # hose channel
    p.line(27.7, 246.5, 95, 246.5, "#6d4c41", 3, dash="8 4")
    p.text(70, 247.5, "灰水管（走清水桶后面）", 9, fill="#6d4c41")
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{15*p.S:.1f}" fill="none" stroke="#666" stroke-width="1.2" stroke-dasharray="5 4"/>')
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{2*p.S:.1f}" fill="#777"/>')
    o.append(f'<circle cx="{p.A(10.5):.1f}" cy="{p.B(243.5):.1f}" r="{1.75*p.S:.1f}" fill="{BLUE}"/>')
    # arrows
    for pts in (((30.5, 225), (30.5, 192)), ((71.7, 225), (71.7, 192)), ((95.5, 222), (80, 222), (80, 192))):
        d = " ".join(f"{'M' if i == 0 else 'L'} {p.A(a):.1f} {p.B(b):.1f}" for i, (a, b) in enumerate(pts))
        o.append(f'<path d="{d}" fill="none" stroke="#2e7d32" stroke-width="3" marker-end="url(#ah)"/>')
    p.text(102, 190.5, "灰水 11：先拉走清水 25，再往左推、拉出", 10, "end", "#2e7d32")
    # dims
    p.H(6.3, K3A, 248.8, "水槽柜内净宽 48.7", off=-30)
    p.H(K3B, 104.1, 248.8, "中间柜内净宽 47.3", off=-30)
    p.H(4.5, K3B, 248.8, "", off=-58)
    p.text(30.6, 253.6, "K3 从 49.1 挪到 55（水槽柜加宽 5.9）", 11, fill=RED)
    p.H(K3B, 92.4, 196, "门洞净宽 35.6", off=0, up=False)
    p.Vd(105.9, 210.8, 248.8, "柜深 38", off=40)
    # ================= front section
    s = V(o, 140, 1300, 14.0, -8, 74)
    o.append(t(s.A(50), 1262, "② 正面剖开（坐在床上往车头看，门拿掉）", 19, bold=True))
    s.box(0, -25.5, 16, 0, "#cfcfcf", stroke="#6b6b6b")
    s.line(16, 0, 110, 0, sw=3)
    s.box(4.5, -25.5, 6.3, 68.2, PLY18)
    s.box(K3A, 0, K3B, 68.2, PLY18)
    s.box(104.1, 0, 105.9, 68.2, PLY18)
    s.box(4.5, 68.2, 110, 70, BEN)
    s.box(12.7, 55, 42.7, 70, "#b8c0c6", ["水槽 Ø30 深 15"], 11, extra='fill-opacity="0.8"')
    # drain + trap (est)
    s.box(26.2, 50, 29.2, 55, "#999")
    s.box(24.2, 37, 31.2, 50, "#9e9e9e", ["存水弯", "约 13（估）"], 9)
    s.line(31.2, 40, 36, 40, "#6d4c41", 4)
    s.box(36, 38.5, 39, 41.5, "#455a64")
    s.text(39.5, 43, "Y 三通 + 2 个阀", 10, "start", "#455a64")
    s.line(37.5, 38.5, 37.5, 31.8, "#6d4c41", 4)
    s.line(39, 40, K3A, 37, "#6d4c41", 4)
    s.line(K3B, 37, 87, 31, "#6d4c41", 4, dash="8 4")
    # grey 25 on tray
    s.box(7.6, 2.0, 53.7, 3.2, TRAY, stroke="#7a5a2c")
    s.box(8.25, 3.2, 53.05, 31.7, GREYW, ["灰水 25（躺着）", "高 28.5"], 14)
    s.box(6.3, 1.4, 7.6, 4.4, "#777")
    s.box(53.7, 1.4, K3A, 4.4, "#777")
    # middle
    s.box(57.0, 0, 86.5, CAST, TRAY, stroke="#7a5a2c")
    s.box(57.5, CAST, 86.0, CAST + 44.8, WATER, ["清水 25", "高 44.8"], 14)
    s.box(K3B, 50.6, 86.6, 51.8, PLY12)
    s.text(71.7, 59, "上面放锅（高 16.4）", 11)
    s.box(87.0, 0, 104.0, CAST, TRAY, stroke="#7a5a2c")
    s.box(87.5, CAST, 103.5, CAST + 24, GREYW, ["灰水 11", "高 24"], 11)
    s.box(86.6, 32.8, 104.1, 34.0, PLY12)
    s.box(87.5, 34.0, 103.5, 58.0, WATER, ["清水 11", "高 24"], 11)
    for (cx) in (59.5, 84, 89.5, 101.5):
        o.append(f'<circle cx="{s.A(cx):.1f}" cy="{s.B(1.6):.1f}" r="{1.6*s.S:.1f}" fill="#555"/>')
    s.text(71.7, 40, "灰水管在清水桶后面穿过去（虚线）", 13, "middle", "#6d4c41")
    # dims
    s.Vd(K3A, 0, 31.7, "31.7", off=-44, left=True)
    s.Vd(42.7, 55, 68.2, "", off=0)
    s.Vd(12.7, 55, 70, "水槽底 55", off=-60, left=True)
    s.Vd(86.5, 0, CAST + 44.8, f"{CAST + 44.8:.1f}", off=-8, left=True)
    s.Vd(104.1, CAST + 24, 32.8, "管从这里进", off=0)
    s.Vd(105.9, 0, 68.2, "台面下 68.2", off=40)
    s.text(95.5, 61, "顶 58", 12)
    s.text(37.5, 34.5, "管口约 34", 10, "start", "#6d4c41")
    # ================= table
    rows = [["桶", "买哪个", "尺寸（宽 × 深 × 高）", "价格", "放哪"],
            ["清水 25", "Kiwi Self Contained 25L Campervan Water Tank", "28.5 × 29 × 44.8（站着）", "$42.99", "中间柜左，托板直着拉出"],
            ["灰水 25", "同上，再买一个（店家写可做清水或灰水）", "躺着：44.8 × 29 × 28.5", "$42.99", "水槽柜，抽拉托板"],
            ["清水 11", "Camping Water Jug with Tap 11L（The Warehouse 网店）", "16 × 34 × 24", "$32.39", "中间柜右，隔板上"],
            ["灰水 11", "同上，再买一个", "16 × 34 × 24", "$32.39", "中间柜右，地上托板"]]
    yy = table(o, 60, 2780, "四个桶（尺寸、价格都是商品网页写的）", rows, [100, 560, 260, 90, 320], 16, 34)
    notes = ["!Kiwi Camping 没有 12 升的桶（它家只有 10、20、22 升），所以小桶用 11 升：清水 25 + 11 = 36，灰水 25 + 11 = 36，正好够 3 人。",
             "!灰水 25 要躺着放才矮得下来；躺着以后盖子朝哪边、能不能接管子，买前要看实物（网页没写盖子位置）。",
             "灰水桶顶必须比存水弯出口低，管子才往下流。存水弯高度是估的。",
             "水槽柜的灰水桶用抽拉托板 + 锁定滑轨，不用轮子：柜子左边一截正对台阶坑，轮子会掉进去。",
             "下水口下面接 Y 三通：一路进灰水 25，一路穿过 K3、走清水桶后面进灰水 11。先用灰水 25，满了关阀换另一路。",
             "两个灰水桶都要有通气管穿地板通到车外（绿证要求）。"]
    for i, n_ in enumerate(notes):
        col = RED if n_.startswith("!") else "#1d1d1d"
        o.append(t(60, yy + 40 + i * 32, "· " + n_.lstrip("!"), 16, "start", col))
    return o


if __name__ == "__main__":
    o = sink()
    o.append("</svg>")
    with open(os.path.join(OUT, "build-4-sink-cn.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(o))
    print("ok")

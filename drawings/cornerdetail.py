#!/usr/bin/env python3
"""Figure 6: how the 45-degree corner panels join (sink cabinet C1, wardrobe C3). cm."""
import os
from final1 import V, head, poly, t, mt, RED, BLUE, PLY18, PLY12, BEN, OUT

BLOCK, CUT = "#c9a572", "#c0392b"


def mp(v, pts, fill, stroke="#3a3a3a", sw=1.6, extra=""):
    return poly([(v.A(x), v.B(y)) for x, y in pts], fill, stroke, sw, extra)


def corner():
    W, H = 2200, 1640
    o = head(W, H, "图 6 · 斜板怎么拼：只锯斜板自己的两条长边（45°），别的板都是直边 · 单位厘米",
             "从上往下看的放大图。斜板的 45° 斜边平贴在旁边那块板的端头上，外面只看到一条细缝，再用砂纸把棱磨圆。")
    # ---------------- sink cabinet corner (plan, big)
    p = V(o, 90, 150, 46.0, 1.5, 226.5)
    o.append(t(p.A(12.5), 128, "① 水槽柜左前角（俯视放大）", 20, bold=True))
    p.line(0, 206.5, 0, 226.5, "#2e7d32", 6)
    p.text(0.4, 207.3, "左门", 13, "start", "#2e7d32", bold=True)
    # corner plate C2 (behind)
    # K2a, K13
    p.box(4.5, 218.8, 6.3, 226.5, PLY18)
    p.text(5.4, 224.6, "K2a", 12, rot=-90)
    p.box(12.5, 210.8, 22.5, 212.6, PLY18, ["门柱 K13（18 mm，直边）"], 12)
    p.text(3.9, 224.6, "左端板 K2a（18 mm，直边）", 12, rot=-90)
    # C1 with bevels
    o.append(mp(p, [(4.5, 218.8), (12.5, 210.8), (12.5, 212.5), (6.2, 218.8)], PLY12, sw=2.2))
    p.text(8.0, 214.2, "斜板 C1（12 mm）", 13, rot=45, bold=True)
    # hinges on the inside (leaf on each board, pin at the inner corner)
    for pts in ([(6.3, 220.9), (6.3, 218.75), (7.85, 217.2)], [(11.0, 214.05), (12.45, 212.6), (14.6, 212.6)]):
        o.append('<polyline points="' + " ".join(f"{p.A(x + 0.12):.1f},{p.B(y + 0.12):.1f}" for x, y in pts) + '" fill="none" stroke="#444" stroke-width="7"/>')
        o.append(f'<circle cx="{p.A(pts[1][0] + 0.12):.1f}" cy="{p.B(pts[1][1] + 0.12):.1f}" r="8" fill="#444"/>')
    p.note(13.5, 218.6, ["灰色 = 合页，装在里面", "一片拧在斜板上，一片拧在旁边的板上", "每条缝 3 个（上、中、下）"], 13)
    # bevel faces highlighted
    p.line(4.5, 218.8, 6.2, 218.8, CUT, 5)
    p.line(12.5, 210.8, 12.5, 212.5, CUT, 5)
    p.text(9.2, 222.4, "← 红线 = 锯成 45° 的斜边", 13, "start", CUT)
    p.text(9.2, 221.6, "    平贴在 K2a 的端头上（涂胶）", 13, "start", CUT)
    p.text(13.0, 209.9, "↑ 这条斜边平贴在 K13 的端头上", 13, "start", CUT)
    # outside seam markers
    for (a, b) in ((4.5, 218.8), (12.5, 210.8)):
        o.append(f'<circle cx="{p.A(a):.1f}" cy="{p.B(b):.1f}" r="13" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    p.text(4.0, 217.9, "外面只有一条细缝", 13, "end", BLUE)
    p.text(4.0, 217.2, "装好后把棱磨圆", 13, "end", BLUE)
    # door
    p.box(22.7, 209.6, 26.5, 210.8, PLY12)
    p.text(24.6, 209.0, "折叠门 →", 12)
    # countertop outline
    p.line(4.5, 226.5, 4.5, 221.8, "#7a5a2c", 2, dash="8 5")
    o.append(f'<path d="M {p.A(4.5):.1f} {p.B(221.8):.1f} A {12*p.S:.1f} {12*p.S:.1f} 0 0 0 {p.A(16.5):.1f} {p.B(209.8):.1f} L {p.A(26.5):.1f} {p.B(209.8):.1f}" fill="none" stroke="#7a5a2c" stroke-width="2" stroke-dasharray="8 5"/>')
    p.text(20, 208.9, "虚线 = 上面的台面（圆角 R12）", 12, fill="#7a5a2c")
    # dims
    p.H(4.5, 12.5, 207.6, "8", off=0, up=False)
    p.Vd(1.6, 210.8, 218.8, "8", off=40, left=True)
    p.text(7.2, 213.0, "外面宽 11.3", 13, fill=RED, rot=45)
    p.H(4.5, 6.2, 218.8, "1.7", off=-10, size=12)

    # ---------------- wardrobe corner
    w = V(o, 1330, 150, 36.0, 97.5, 228.0)
    o.append(t(w.A(109), 128, "② 衣柜左前角（俯视放大，站在台面上）", 20, bold=True))
    pts = [(102.2, 226.4), (102.2, 223.75), (104.1, 221.85)]
    o.append('<polyline points="' + " ".join(f"{w.A(x + 0.15):.1f},{w.B(y + 0.15):.1f}" for x, y in pts) + '" fill="none" stroke="#444" stroke-width="7"/>')
    o.append(f'<circle cx="{w.A(102.35):.1f}" cy="{w.B(223.9):.1f}" r="8" fill="#444"/>')
    w.note(111.5, 222.5, ["合页 2 个：斜板连左侧板 W1a", "门这一边没有板可连：", "斜板上头用 1 个合页连顶板 W2，", "下头用 1 个合页连台面（都装在里面）"], 13)
    w.box(101, 223.8, 102.2, 228, PLY12)
    w.text(100.5, 226.3, "左侧板 W1a（12 mm，直边）", 12, rot=-90)
    o.append(mp(w, [(101, 223.8), (114, 210.8), (114, 212.5), (102.7, 223.8)], PLY12, sw=2.2))
    w.text(106.6, 216.4, "斜板 C3（12 mm）", 13, rot=45, bold=True)
    w.line(101, 223.8, 102.7, 223.8, CUT, 5)
    w.line(114, 210.8, 114, 212.5, CUT, 5)
    w.text(103.2, 224.6, "← 45° 斜边贴 W1a 端头", 13, "start", CUT)
    w.text(114.5, 213.4, "← 45° 斜边，门边挨着它", 13, "start", CUT)
    w.box(114.2, 209.6, 120, 210.8, PLY12)
    w.text(117.2, 208.9, "衣柜门 W5 →", 12)
    for (a, b) in ((101, 223.8), (114, 210.8)):
        o.append(f'<circle cx="{w.A(a):.1f}" cy="{w.B(b):.1f}" r="13" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    w.H(101, 114, 208.2, "13", off=0, up=False)
    w.Vd(98.6, 210.8, 223.8, "13", off=0, left=True)
    w.text(105.2, 214.8, "外面宽 18.4", 13, fill=RED, rot=45)

    # ---------------- heights (looking straight at C1)
    e = V(o, 1560, 960, 6.4, -6, 74)
    o.append(t(e.A(8), 940, "③ 水槽柜斜板的高度（正对斜板看）", 20, bold=True))
    e.box(-6, -25.5, 22, 0, "#e3e3e3", stroke="#888")
    e.text(17, -14, "台阶坑", 12, fill="#555")
    e.line(-6, 0, 30, 0, "#3a3a3a", 3)
    e.text(26, 1.5, "车地板", 12)
    e.box(0, -25.5, 11.3, 67.4, PLY12, ["斜板 C1", "11.3 × 92.9", "两条长边 45°"], 13, sw=2)
    e.box(-3, 67.4, 22, 70, BEN)
    e.text(-5, 71.5, "台面（26）", 12, "start")
    for z, lab in ((-18, "合页（坑里）"), (22, "合页（中间）"), (58, "合页（上面）")):
        for a in (0.2, 9.1):
            e.box(a, z, a + 2, z + 5, "#666")
        e.text(14, z + 1.5, "← " + lab + "：左右各 1 个，装在里面", 12, "start")
    e.Vd(0, -25.5, 67.4, "斜板高 92.9", off=-22, left=True)
    e.Vd(0, -25.5, 0, "坑里 25.5", off=-62, left=True)
    e.Vd(0, 0, 67.4, "地板上 67.4", off=-62, left=True)
    e.H(0, 11.3, -25.5, "11.3", off=16, up=False)

    # ---------------- steps
    x0, y0 = 90, 1150
    o.append(t(x0, y0, "怎么做", 20, "start", bold=True))
    steps = ["1. 斜板先按“外面宽”裁成长条（C1 11.3 宽，C3 18.4 宽），长边都留成直边。",
             "2. 曲线锯底板拧到 45°（Black+Decker BDCJS18 说明书：底板有 22.5° 和 45° 两个卡位）。",
             "3. 夹一根直木条当靠尺，沿两条长边各锯一刀 45°：外面（好看的那面）宽度不变，里面变窄。先在废料上试一刀。",
             "4. 锯条用细齿的，摆动档拨到 0，慢慢推。锯完用砂纸包木块把斜边磨平。",
             "5. 斜边涂胶，贴到旁边板的端头上；里面用合页把斜板和旁边的板连起来（不用木块）。两边都连上以后斜板就动不了了。",
             "6. 合页螺丝不能长过 10 mm，不然会从 12 mm 板的外面穿出来。外面两条缝如果有小缝，用木粉腻子填平；最后把两条棱用砂纸磨成小圆角，看起来就顺了，也不刮手。",
             "锯歪了也不怕：斜边在里面，外面只看到一条缝；缝大了用腻子补，再磨圆。"]
    for i, s in enumerate(steps):
        o.append(t(x0, y0 + 40 + i * 34, s, 16, "start", RED if i == 6 else "#1d1d1d"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "build-6-corner-cn.svg"), "w", encoding="utf-8") as f:
        f.write(corner())
    print("wrote build-6-corner-cn")

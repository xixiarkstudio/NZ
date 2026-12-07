#!/usr/bin/env python3
"""Figure 8: each cabinet outside / inside, and the whole partition board. cm. Numbers come from final1.py."""
import os, math
from final1 import r1_pts, V, head, table, poly, t, RED, BLUE, PLY18, PLY12, BEN, GREY, OUT

S = 5.4
TOP = 138
WATER, GREYW, FR = "#cfe3f3", "#c9c4b8", "#dfe6ea"
GOLD = "#c9a227"


def dot(o, v, a, b, rr=6):
    o.append(f'<circle cx="{v.A(a):.1f}" cy="{v.B(b):.1f}" r="{rr}" fill="{GOLD}" stroke="#3a3a3a" stroke-width="1.5"/>')


def ttl(o, v, a, s, sub=None):
    o.append(t(v.A(a), v.B(TOP) + 16, s, 16, bold=True))
    if sub:
        o.append(t(v.A(a), v.B(TOP) + 36, sub, 12, fill="#555"))


def floor(v, a0, a1):
    v.line(a0, 0, a1, 0, sw=3)


def sink_cab(o, ox, oy):
    # ---- outside
    v = V(o, ox, oy, S, -2, TOP)
    ttl(o, v, 30, "外面（门关着）", "坐在床上往车头看")
    v.box(0, -25.5, 16, 0, "#cfcfcf", stroke="#6b6b6b")
    floor(v, 16, 60)
    v.box(4.5, -25.5, 6.3, 72.4, PLY18)
    v.box(6.3, 0, 22.5, 72.4, PLY18, ["K13", "固定"], 10)
    v.box(55, 0, 56.8, 72.4, PLY18)
    v.box(17.7, 0.8, 36.7, 72.1, PLY12, ["左片", "19 × 71.3"], 11)
    v.box(36.9, 0.8, 55.9, 72.1, PLY12, ["右片", "19 × 71.3"], 11)
    v.box(4.5, 72.4, 56.8, 75, BEN)
    for z in (8, 34, 60):
        v.box(36.5, z - 2.5, 37.1, z + 2.5, "#555")
        v.box(55.2, z - 2.5, 55.8, z + 2.5, "#555")
    dot(o, v, 20, 55)
    v.text(20, 49, "按钮锁", 10)
    v.text(46.4, 20, "合页在 K3", 10)
    v.text(46.4, 15, "往右折", 10)
    v.H(4.5, 55.9, 75, "51.4", off=-12)
    v.H(6.3, 17.7, 0, "11.4", off=16, up=False, size=11)
    v.H(17.7, 55.9, 0, "门 38.2", off=16, up=False, size=11)
    v.Vd(56.8, 0, 75, "台面上皮 75", off=16)
    v.text(8, -12, "台阶坑", 10)
    # ---- inside
    w = V(o, ox + 400, oy, S, -2, TOP)
    ttl(o, w, 30, "里面（门打开）", "净 48.7 宽 × 38 深 × 72.4 高")
    w.box(0, -25.5, 16, 0, "#cfcfcf", stroke="#6b6b6b")
    w.box(6.3, -1.8, 16, 0, "#d8c7a4")
    floor(w, 16, 60)
    w.box(4.5, -25.5, 6.3, 72.4, PLY18)
    w.box(55, 0, 56.8, 72.4, PLY18)
    w.box(6.3, 0, 22.5, 72.4, PLY18, extra='fill-opacity="0.25" stroke-dasharray="5 4"')
    w.box(4.5, 72.4, 56.8, 75, BEN)
    w.box(7.2, 0, 30.2, 48, GREYW, ["桶 A", "25L"], 12)
    w.box(31.1, 0, 54.1, 48, WATER, ["桶 B", "25L"], 12)
    w.box(12.7, 60, 42.7, 75, "#b8c0c6", ["水槽 Ø30 深 15"], 10, extra='fill-opacity="0.85"')
    w.box(25.7, 48, 29.7, 60, "none", stroke=RED, sw=2, extra='stroke-dasharray="5 4"')
    w.text(31, 54, "存水弯横着装", 10, "start", RED)
    w.box(8, 0, 55, 6, "#8b5a2b", extra='fill-opacity="0.35" stroke-dasharray="4 3"')
    w.text(31, 8.5, "挡条 K16（在桶前面）", 10, fill="#8b5a2b")
    w.text(11, -8, "K14 坑盖", 9)
    w.H(6.3, 55, 75, "净 48.7", off=-12)
    w.H(22.5, 55, 0, "门洞 32.5", off=16, up=False, size=11)
    w.Vd(56.8, 0, 48, "桶 48", off=14, size=11)
    w.Vd(56.8, 48, 60, "12", off=14, size=11)
    w.Vd(56.8, 60, 75, "15", off=14, size=11)


def mid_cab(o, ox, oy):
    v = V(o, ox, oy, S, 52, TOP)
    ttl(o, v, 80.5, "外面（门关着）", "坐在床上往车头看")
    floor(v, 52, 110)
    v.box(55, 0, 56.8, 72.4, PLY18)
    v.box(104.1, 0, 105.9, 72.4, PLY18)
    v.box(92.4, 0, 94.2, 72.4, PLY18)
    v.box(56.1, 0.8, 74.6, 64.2, PLY12, ["左扇", "18.5 × 63.4"], 11)
    v.box(74.8, 0.8, 93.3, 64.2, PLY12, ["右扇", "18.5 × 63.4"], 11)
    v.box(56.1, 64.5, 93.3, 72.1, PLY12)
    v.text(64.5, 67.6, "抽屉 D2 37.2 × 7.6", 10)
    dot(o, v, 74.7, 68.3)
    v.box(55, 72.4, 105.9, 75, BEN)
    o.append(poly([(v.A(x_), v.B(z_)) for x_, z_ in r1_pts() if x_ <= 105.9] + [(v.A(105.9), v.B(0.3))], "#f0e2c8", extra='fill-opacity="0.9"'))
    v.text(97, 40, "冰箱罩 R1 在前面（靠床那头）", 10, rot=-90)
    for z in (8, 31, 55):
        v.box(92.7, z - 2.5, 93.3, z + 2.5, "#555")
        v.box(56, z - 2.5, 56.6, z + 2.5, "#555")
    dot(o, v, 72.6, 59)
    dot(o, v, 76.8, 59)
    v.text(65.3, 20, "合页在 K3", 10)
    v.text(84, 20, "合页在 K12", 10)
    v.text(74.7, 51, "两把按钮锁", 10)
    v.H(55, 105.9, 75, "50.9", off=-22)
    v.H(56.1, 93.3, 0, "门 37.2", off=16, up=False, size=11)
    w = V(o, ox + 370, oy, S, 52, TOP)
    ttl(o, w, 80.5, "里面（门打开）", "净 47.3 宽 × 38 深 × 72.4 高")
    floor(w, 52, 110)
    w.box(55, 0, 56.8, 72.4, PLY18)
    w.box(104.1, 0, 105.9, 72.4, PLY18)
    w.box(92.4, 0, 94.2, 72.4, PLY18, extra='fill-opacity="0.3" stroke-dasharray="5 4"')
    w.box(55, 72.4, 105.9, 75, BEN)
    w.box(57.3, 0, 79.3, 30, GREYW, ["验车时", "灰水 12L"], 11, extra='stroke-dasharray="6 4" fill-opacity="0.6"')
    w.box(80.3, 0, 102.3, 30, WATER, ["验车时", "清水 12L"], 11, extra='stroke-dasharray="6 4" fill-opacity="0.6"')
    w.box(92.4, 62.2, 94.2, 72.4, PLY18)
    w.box(56.8, 63.4, 92.4, 65.2, PLY18)
    w.box(56.8, 62.2, 58.6, 65.2, PLY18)
    w.box(90.6, 62.2, 92.4, 65.2, PLY18)
    w.box(56.8, 66.5, 58.6, 68.5, PLY18)
    w.box(90.6, 66.5, 92.4, 68.5, PLY18)
    w.box(57.1, 65.2, 92.1, 66.4, "#e9d6ae")
    w.text(74.6, 69, "抽屉板 D1（35 × 31），上面净高 6", 10)
    w.text(74.6, 60.3, "横条 D3 平放；上下木条 D4 夹住板", 10, fill=RED)
    w.text(75, 47, "锅 碗", 14)
    w.text(75, 40, "没有隔板", 11, fill=RED)
    w.text(99.2, 50, "这 9.9 在门柱后面", 10, rot=-90)
    w.text(98.5, 66, "K12", 9)
    w.H(56.8, 104.1, 75, "净 47.3", off=-12)
    w.H(56.8, 92.4, 0, "门洞 35.6", off=16, up=False, size=11)
    w.Vd(105.9, 0, 72.4, "72.4", off=14, size=11)


def right_cab(o, ox, oy):
    # outside from bed
    v = V(o, ox, oy, S, 98, TOP)
    ttl(o, v, 124, "外面", "坐在床上往车头看")
    v.box(133, -25.5, 149, 0, "#cfcfcf", stroke="#6b6b6b")
    floor(v, 98, 133)
    v.box(142.7, -25.5, 144.5, 72.4, PLY18)
    v.box(104.1, 0, 105.9, 72.4, PLY18)
    v.box(105.1, 0.3, 144.4, 72.1, PLY12, ["右格前板 K9", "39.3 × 71.8", "固定，不是门", "（冰箱在它前面）"], 11)
    v.box(101, 72.4, 144.5, 75, BEN)
    v.box(101, 75, 141, 122, PLY12)
    v.box(101.2, 75, 140.8, 85, PLY12, ["固定板 W6 39.6 × 10"], 10)
    v.box(101.2, 85.3, 120.8, 120.2, "#e8d5b0", ["折叠门 W5", "左片", "19.6 × 34.9"], 10)
    v.box(121.2, 85.3, 140.8, 120.2, "#e8d5b0", ["右片", "19.6 × 34.9", "合页在右侧板", "往右折"], 10)
    for zz in (90, 115):
        v.box(120.7, zz - 2.5, 121.3, zz + 2.5, "#555")
        v.box(140.5, zz - 2.5, 141.1, zz + 2.5, "#555")
    dot(o, v, 103.7, 95.5)
    v.H(101, 141, 122, "衣柜 40", off=-10)
    v.Vd(144.5, 75, 122, "47", off=14)
    v.Vd(144.5, 0, 75, "75", off=14)
    v.H(105, 144.5, 0, "39.5", off=44, up=False)
    # inside section from bed
    w = V(o, ox + 330, oy, S, 98, TOP)
    ttl(o, w, 124, "里面（剖开）", "右格净 36.8 宽 × 38 深")
    w.box(133, -25.5, 149, 0, "#cfcfcf", stroke="#6b6b6b")
    floor(w, 98, 133)
    w.box(142.7, -25.5, 144.5, 72.4, PLY18)
    w.box(104.1, 0, 105.9, 72.4, PLY18)
    w.box(105.9, 0, 142.7, 1.8, PLY18)
    w.box(105.9, 42, 142.7, 43.2, PLY12)
    w.box(101, 72.4, 144.5, 75, BEN)
    w.text(124.3, 20, "电池", 13)
    w.text(124.3, 46.5, "K6 隔板（活动）", 10)
    w.text(124.3, 58, "上格", 12)
    w.text(124.3, 4.5, "", 9)
    w.box(101, 75, 102.2, 120.8, PLY12)
    w.box(139.8, 75, 141, 120.8, PLY12)
    w.box(101, 120.8, 141, 122, PLY12)
    w.box(102.2, 95.4, 139.8, 96.6, PLY12)
    w.text(121, 85, "叠好的衣服", 11)
    w.text(121, 108, "叠好的衣服", 11)
    w.text(121, 99.5, "W3 隔板（活动）", 10)
    w.H(105.9, 142.7, 0, "净 36.8", off=44, up=False)
    w.H(102.2, 139.8, 122, "净 37.6", off=-10)
    w.Vd(144.5, 1.8, 42, "40.2", off=14, size=11)
    w.Vd(144.5, 43.2, 72.4, "29.2", off=14, size=11)
    w.Vd(144.5, 75, 95.4, "20.4", off=14, size=11)
    w.Vd(144.5, 96.6, 120.8, "24.2", off=14, size=11)
    # from the right door
    d = V(o, ox + 660, oy, S, 206, TOP)
    ttl(o, d, 230, "从右门外看", "右端板 K2 和门 K10")
    d.box(171 + 35, -25.5, 235, 0, "#cfcfcf", stroke="#6b6b6b")
    d.line(235, 0, 254, 0, sw=3)
    o.append(poly([(d.A(210.8), d.B(-25.5)), (d.A(235), d.B(-25.5)), (d.A(235), d.B(0)), (d.A(248.8), d.B(0)),
                   (d.A(248.8), d.B(72.4)), (d.A(210.8), d.B(72.4))], PLY18))
    d.box(211.8, 1, 247.8, 67, PLY12, ["门 K10", "36 × 66", "开口 34 × 64"], 11)
    d.box(209.8, 72.4, 248.8, 75, BEN)
    d.box(210.8, 75, 248.8, 122, PLY12, ["衣柜侧板 W1", "38 × 45.8"], 11)
    d.box(248.8, 0, 250, 120, PLY12, stroke="#7a5a2c")
    d.text(252.5, 60, "隔墙", 10, rot=-90)
    d.text(222, -12, "台阶坑", 10)
    d.H(210.8, 248.8, 122, "深 38", off=-10)
    d.H(211.8, 247.8, -25.5, "36", off=16, up=False, size=11)
    d.Vd(210.8, 1, 67, "66", off=-10, left=True, size=11)


def fridge(o, ox, oy):
    # from the aisle, looking toward the right door: cabinets on the left, bed on the right
    v = V(o, ox, oy, S, 160, TOP, flip=222)
    ttl(o, v, 190, "从过道看（面朝右门）", "左边是橱柜，右边是床")
    v.line(164, 0, 222, 0, sw=3)
    v.box(171.2, 0, 209.2, 1.8, PLY18)
    v.box(171.2, 1.8, 209.2, 55.3, FR, ["冰箱门", "最大 38 宽", "× 53.5 高"], 12, sw=2)
    v.box(171.2, 55.3, 209.6, 72.4, PLY12, ["R4 通风前框", "38.4 × 17.1"], 10)
    for k in range(6):
        o.append(f'<circle cx="{v.A(176 + k * 5.8):.1f}" cy="{v.B(59):.1f}" r="5" fill="#fff" stroke="#555"/>')
    v.box(171.2, 72.4, 209.8, 75, BEN)
    v.box(169.4, 0, 171.2, 83, BEN)
    v.box(209.8, 0, 222, 72.4, PLY12, extra='fill-opacity="0.35" stroke-dasharray="5 4"')
    v.box(209.8, 72.4, 222, 75, BEN, extra='fill-opacity="0.5"')
    v.text(216, 36, "橱柜的门", 10, rot=-90)
    v.text(167, 40, "R1（侧边）", 10, rot=-90)
    v.H(171.2, 209.2, 0, "38", off=16, up=False)
    v.Vd(169.4, 0, 83, "R1 高 83", off=-14, left=True)
    v.Vd(169.4, 0, 55.3, "55.3", off=-48, left=True, size=11)
    # R1 from the bed
    w = V(o, ox + 395, oy, S, 85, TOP)
    ttl(o, w, 116, "冰箱罩 R1（从床上看）", "18 相思木；上边和左边是大波浪；方格每格 5")
    w.line(85, 0, 147, 0, sw=3)
    o.append(poly([(w.A(x_), w.B(z_)) for x_, z_ in r1_pts()], BEN, stroke="#3a3a3a", sw=2.5))
    for k in range(12):
        gx = 87.5 + 5 * k
        w.line(gx, 0, gx, 85, "#ffffff", 0.8)
        if k % 2 == 0:
            w.text(gx, 87, str(5 * k), 10, fill="#555")
    for k in range(18):
        w.line(87.5, 5 * k, 144.5, 5 * k, "#ffffff", 0.8)
        if k % 2 == 0:
            w.text(146, 5 * k, str(5 * k), 10, "start", "#555", dy=4)
    w.box(87.5, 0, 144.5, 83, "none", stroke="#555", extra='stroke-dasharray="6 4"')
    w.text(119, 30, "店里裁的方板 57 × 83", 11, fill="#fff")
    w.line(91.5, 75, 144.5, 75, "#7a5a2c", 1.5, dash="6 4")
    w.text(120, 72, "台面高 75", 10, fill="#3a2a10")
    w.H(87.5, 144.5, 0, "板宽 57", off=34, up=False)
    w.H(91.5, 144.5, 0, "下半截 53", off=14, up=False, size=11)
    w.text(116, 60, "← 左边这里鼓出 4", 11, fill="#fff")
    w.text(116, 50, "板高 83", 11, fill="#fff")

def partition(o, ox, oy):
    SP = 6.6
    v = V(o, ox, oy, SP, -6, 134)
    o.append(t(v.A(74.5), oy - 12, "隔墙 P1 整板（坐在床上往车头看）：12 mm，149 × 120，立在木地板上、铁台后沿", 18, bold=True))
    o.append(poly([(v.A(0), v.B(0)), (v.A(4.5), v.B(70)), (v.A(7.5), v.B(125)), (v.A(74.5), v.B(130)), (v.A(141.5), v.B(125)),
                   (v.A(144.5), v.B(70)), (v.A(149), v.B(0))], "none", stroke="#6b6b6b", sw=2.5, extra='stroke-dasharray="10 6"'))
    v.text(74.5, 127, "虚线 = 车身内壁（两边和上边按车身现场修）", 11, fill="#555", dy=14)
    v.box(0, 0, 149, 120, PLY12, stroke="#7a5a2c", sw=2.5)
    # iron platform behind (other side)
    v.box(0, 0, 50, 30, GREY, ["背面：铁台 高 30"], 10, extra='fill-opacity="0.3" stroke-dasharray="4 3"')
    v.box(50, 0, 100, 43, GREY, ["背面：发动机盖 高约 43"], 10, extra='fill-opacity="0.3" stroke-dasharray="4 3"')
    v.box(100, 0, 149, 30, GREY, ["背面：铁台 高 30"], 10, extra='fill-opacity="0.3" stroke-dasharray="4 3"')
    # cabinets in front (covered zone)
    v.box(4.5, 72.4, 144.5, 75, BEN, extra='fill-opacity="0.6"')
    v.text(60, 66, "台面以下被橱柜挡住（竖板在虚线位置）", 12, fill="#7a5a2c")
    for a in (4.5, 55, 104.1, 142.7):
        v.box(a, 0, a + 1.8, 72.4, "none", stroke="#7a5a2c", extra='stroke-dasharray="5 4"')
    # oval
    o.append(f'<ellipse cx="{v.A(78):.1f}" cy="{v.B(91):.1f}" rx="{22*SP:.1f}" ry="{13*SP:.1f}" fill="#cfe6f5" stroke="#3a3a3a" stroke-width="2"/>')
    v.note(78, 91, ["椭圆开口 44 × 26", "通驾驶室（曲线锯）"], 12)
    # wardrobe
    v.box(101, 75, 141, 120, "none", ["衣柜贴在这里", "40 × 47"], 12, stroke="#7a5a2c", sw=2, extra='stroke-dasharray="8 5"')
    # spice rack
    v.box(7.5, 106, 101, 112.6, "#c9a572", extra='fill-opacity="0.7"')
    v.box(7.5, 94.4, 33.5, 100, "#c9a572", extra='fill-opacity="0.7"')
    v.text(70, 115.5, "调料架 S1（底板离地 106，挡条到 112.6）", 11)
    v.text(20.5, 91.5, "加高段：底板离地 94.4", 11)
    o.append(f'<circle cx="{v.A(46):.1f}" cy="{v.B(77)}" r="6" fill="{BLUE}"/>')
    v.text(20, 80, "手压泵水龙头（装在台面上，离隔墙 5.3）→", 10, "start", BLUE)
    # dims
    v.H(0, 149, 0, "149", off=24, up=False, size=14)
    v.Vd(149, 0, 120, "120", off=22, size=14)
    v.Vd(149, 75, 120, "台面以上露出 45", off=52)
    v.H(0, 56, 84, "56", off=0, size=11)
    v.H(100, 149, 84, "49", off=0, size=11)
    v.H(56, 100, 78, "44", off=16, up=False, size=11)
    v.Vd(56, 78, 104, "26", off=-10, left=True, size=11)
    v.Vd(0, 0, 78, "开口下沿离地 78", off=-14, left=True)
    v.Vd(0, 104, 120, "16", off=-14, left=True)
    v.Vd(0, 0, 75, "台面 75", off=-52, left=True)
    v.H(0, 101, 122, "101", off=-10, size=11)
    v.H(101, 141, 122, "40", off=-10, size=11)
    v.H(141, 149, 122, "8", off=-10, size=11)


def fig():
    W, H = 2960, 2300
    o = head(W, H, "图 8 · 每个柜子的外面和里面 + 隔墙整板 · 单位厘米",
             "金色圆点 = 按钮锁。黑色小条 = 合页。虚线的桶 = 验车时才放。红色 = 尺寸或要确认的地方。")
    y1 = 150
    cards = [(40, 790, "A 水槽柜（左门口）"), (850, 760, "B 中间柜"), (1630, 1230, "C 右格 + 上面的衣柜")]
    for x, w_, name in cards:
        o.append(f'<rect x="{x}" y="{y1 - 44}" width="{w_}" height="990" fill="#fbfaf6" stroke="#c9c2b2"/>')
        o.append(t(x + 14, y1 - 16, name, 20, "start", bold=True))
    sink_cab(o, 70, y1)
    mid_cab(o, 880, y1)
    right_cab(o, 1660, y1)
    y2 = 1190
    o.append(f'<rect x="40" y="{y2 - 44}" width="780" height="990" fill="#fbfaf6" stroke="#c9c2b2"/>')
    o.append(t(54, y2 - 16, "D 冰箱位（右门口，贴床脚）", 20, "start", bold=True))
    fridge(o, 60, y2)
    o.append(f'<rect x="830" y="{y2 - 44}" width="1150" height="1060" fill="#fbfaf6" stroke="#c9c2b2"/>')
    partition(o, 900, y2 + 20)
    rows = [["柜子", "外面（宽 × 深 × 高）", "里面净尺寸", "门", "放什么"],
            ["A 水槽柜", "51.4 × 39 × 75", "48.7 × 38 × 72.4", "折叠门 2 片 19 × 71.3；门洞 32.5", "水槽、2 个 25L 桶"],
            ["B 中间柜", "50.9 × 39 × 75", "47.3 × 38 × 72.4", "抽屉面板 37.2 × 7.6 + 对开门 2 扇 18.5 × 63.4", "!锅碗；餐具抽屉；验车时 2 个 12L 桶"],
            ["C 右格", "39.5 × 39 × 75", "36.8 × 38；下 40.2 高，上 29.2 高", "!只能从右门开 K10（36 × 66）", "电池；上格"],
            ["C 衣柜", "40 × 38 × 47", "37.6 × 38；下 20.4 高，上 24.2 高", "一扇门 39.6 × 45.3，合页在右", "叠好的衣服"],
            ["D 冰箱位", "R1 57 × 83（波浪边）", "冰箱最大 38 宽 × 53 深 × 53.5 高", "冰箱自己的门，朝过道", "冰箱（以后买）"]]
    ny = table(o, 2040, y2 - 10, "各柜尺寸一览", rows, [100, 170, 250, 250, 130], 13, 30) + 34
    for i, s in enumerate(["要你确认的：",
                           "① B 中间柜不加隔板；上面是餐具抽屉（面板露在外面，带锁），下面对开门，右扇只能开到约 90°。",
                           "② B 的右边约 10 在门柱 K12 后面，要伸手进去够。",
                           "③ C 右格前面是固定板，只能绕到右门外开 K10 拿。",
                           "④ 衣柜只能放叠好的衣服，挂不了。",
                           "⑤ 所有柜子都没有底板和背板：底是车地板，背是隔墙。",
                           "   只有右格有底板 K7（盖住台阶坑）。"]):
        o.append(t(2040, ny + i * 28, s, 15, "start", RED if i == 0 else "#1d1d1d", i == 0))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    open(os.path.join(OUT, "build-8-layout-cn.svg"), "w").write(fig())
    print("ok")

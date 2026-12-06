#!/usr/bin/env python3
"""Figure 5: colour schemes. Each card: cabinet wall (seen from the bed) + seat (seen from the aisle) + swatches.
Colours are design intent only, not paint codes."""
import os
from front2 import FONT
OUT = os.path.dirname(os.path.abspath(__file__))


def T(x, y, s, size=14, anchor="middle", fill="#2a2a2a", bold=False):
    w = ' font-weight="700"' if bold else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{w}>{s}</text>'


def card(o, cx, cy, c, uid):
    W, H = 1000, 1340
    o.append(f'<rect x="{cx}" y="{cy}" width="{W}" height="{H}" rx="28" fill="#fffdf9" filter="url(#card)"/>')
    o.append(T(cx + 40, cy + 58, c["name"], 30, "start", "#2a2a2a", True))
    o.append(T(cx + 40, cy + 92, c["mood"], 17, "start", "#7a7068"))
    # wood grain pattern
    for key in ("wood", "top", "curve"):
        col = c[key]
        if col.startswith("#") and c.get(key + "_grain", key != "curve" or c["curve_is_wood"]):
            o.append(f'<pattern id="g{key}{uid}" width="60" height="9" patternUnits="userSpaceOnUse">'
                     f'<rect width="60" height="9" fill="{col}"/><path d="M0 3 Q15 1 30 3 T60 3" stroke="#00000014" fill="none"/>'
                     f'<path d="M0 7 Q20 8 40 6 T60 7" stroke="#ffffff22" fill="none"/></pattern>')
    def F(key):
        if key in ("wood", "top") or (key == "curve" and c["curve_is_wood"]):
            return f"url(#g{key}{uid})"
        return c[key]
    S, ox, oy = 5.0, cx + 127, cy + 130
    X = lambda a: ox + a * S
    Z = lambda b: oy + (130 - b) * S
    def R(a0, b0, a1, b1, fill, rx=0, stroke="#00000030", sw=1.2, extra=""):
        o.append(f'<rect x="{X(a0):.1f}" y="{Z(b1):.1f}" width="{(a1-a0)*S:.1f}" height="{(b1-b0)*S:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
    # van shell + wall
    o.append(f'<polygon points="{X(0)},{Z(0)} {X(4.5)},{Z(70)} {X(7.5)},{Z(125)} {X(74.5)},{Z(130)} {X(141.5)},{Z(125)} {X(144.5)},{Z(70)} {X(149)},{Z(0)}" fill="{c["shell"]}"/>')
    R(4.5, 70, 144.5, 120, c["part"], stroke="none")
    # oval opening
    o.append(f'<ellipse cx="{X(78):.1f}" cy="{Z(91):.1f}" rx="{22*S:.1f}" ry="{13*S:.1f}" fill="#33404d" stroke="{c["trim"]}" stroke-width="9"/>')
    o.append(f'<ellipse cx="{X(78):.1f}" cy="{Z(93):.1f}" rx="{17*S:.1f}" ry="{8*S:.1f}" fill="#ffffff10"/>')
    # spice rack
    R(7.5, 106, 101, 107.2, F("wood"), stroke="none")
    jar = c["jars"]
    for k in range(16):
        a = 10.5 + k * 5.6
        R(a - 2.2, 107.2, a + 2.2, 116.5, "#ffffffaa", rx=4, stroke="#0000002a")
        R(a - 2.2, 107.2, a + 2.2, 112, jar[k % len(jar)], rx=3, stroke="none")
        R(a - 2.3, 116.5, a + 2.3, 118, c["lid"], rx=2, stroke="none")
    R(7.5, 107.2, 101, 110.6, c["rail"], rx=3, stroke="#00000025")
    # wardrobe
    o.append(f'<path d="M {X(101)} {Z(70)} L {X(101)} {Z(122)} L {X(114)} {Z(122)} L {X(114)} {Z(70)} Z" fill="{F("curve")}" stroke="#00000030"/>')
    o.append(f'<rect x="{X(101):.1f}" y="{Z(122):.1f}" width="{13*S:.1f}" height="{52*S:.1f}" fill="url(#shadeL{uid})"/>')
    R(114.2, 70.3, 141, 121.7, c["door2"], rx=3)
    R(101, 121, 141, 122.4, F("wood"), stroke="none")
    # counter + lower cabinets
    R(4.5, 0, 144.5, 68.2, c["door"], stroke="none")
    o.append(f'<path d="M {X(4.5)} {Z(0)} L {X(4.5)} {Z(68.2)} L {X(17.5)} {Z(68.2)} L {X(17.5)} {Z(0)} Z" fill="{F("curve")}" stroke="#00000030"/>')
    o.append(f'<rect x="{X(4.5):.1f}" y="{Z(68.2):.1f}" width="{13*S:.1f}" height="{68.2*S:.1f}" fill="url(#shadeL{uid})"/>')
    for a0, a1 in ((17.7, 36.7), (36.9, 55.9), (56.1, 74.6), (74.8, 93.3)):
        R(a0, 1.5, a1, 67.6, c["door"], rx=3, stroke="#00000035")
        R(a0 + 0.6, 66.2, a1 - 0.6, 67.2, "#ffffff22", rx=2, stroke="none")
    R(93.5, 1.5, 144.5, 67.6, c["fridge"], rx=10, stroke="#00000035")
    R(4.5, 68.2, 144.5, 70.6, F("top"), rx=2, stroke="#00000030")
    R(4.5, -1.5, 144.5, 1.5, c["kick"], stroke="none")
    for (a, b) in ((20, 55), (91.2, 55), (116.5, 95.5)):
        o.append(f'<circle cx="{X(a):.1f}" cy="{Z(b):.1f}" r="7" fill="{c["metal"]}" stroke="#00000055"/>')
    # sink + tap
    o.append(f'<rect x="{X(12.7):.1f}" y="{Z(71.5):.1f}" width="{30*S:.1f}" height="{1.5*S:.1f}" rx="3" fill="#c9cdd1"/>')
    o.append(f'<path d="M {X(10.5)} {Z(70.6)} L {X(10.5)} {Z(83)} Q {X(10.5)} {Z(86)} {X(14)} {Z(86)} L {X(19)} {Z(86)}" stroke="#8c9399" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # floor
    o.append(f'<rect x="{X(-6)}" y="{Z(-1.5)}" width="{161*S}" height="10" fill="{c["floor"]}" rx="4"/>')
    o.append(T(X(74.5), Z(-1.5) + 40, "橱柜这面墙（坐在床上看）", 15, fill="#7a7068"))
    # ---- seat from the aisle: fridge side on the left, left door on the right
    sy = cy + 1085
    SX = lambda a: cx + 127 + (149 - a) * S
    SZ = lambda b: sy - b * S
    o.append(f'<rect x="{SX(149):.1f}" y="{SZ(34.3):.1f}" width="{149*S:.1f}" height="{34.3*S:.1f}" fill="{c["seatbox"]}" stroke="#00000030"/>')
    for a in (0.5, 45.9, 93.7, 146.7):
        o.append(f'<rect x="{SX(a+1.8):.1f}" y="{SZ(32.5):.1f}" width="{1.8*S:.1f}" height="{32.5*S:.1f}" fill="#00000022"/>')
    o.append(f'<rect x="{SX(149):.1f}" y="{SZ(34.3):.1f}" width="{149*S:.1f}" height="{1.8*S:.1f}" fill="{F("wood")}"/>')
    for (a0, a1, col, who) in ((94.6, 149, c["kid"], "小珵"), (47.3, 94.6, c["qq"], "QQ"), (0, 47.3, c["li"], "Li")):
        x0 = SX(a1) + 3
        w = (a1 - a0) * S - 6
        o.append(f'<rect x="{x0:.1f}" y="{SZ(40.5):.1f}" width="{w:.1f}" height="{6.2*S:.1f}" rx="16" fill="{col}"/>')
        o.append(f'<rect x="{x0:.1f}" y="{SZ(40.5):.1f}" width="{w:.1f}" height="{6.2*S:.1f}" rx="16" fill="url(#cush{uid})"/>')
        o.append(f'<line x1="{x0+14:.1f}" y1="{SZ(37.4):.1f}" x2="{x0+w-14:.1f}" y2="{SZ(37.4):.1f}" stroke="#ffffff30" stroke-width="2" stroke-dasharray="6 5"/>')
        o.append(T(x0 + w / 2, SZ(50), who, 16, fill="#5a524b", bold=True))
    o.append(f'<rect x="{SX(155)}" y="{SZ(0)}" width="{161*S}" height="10" fill="{c["floor"]}" rx="4"/>')
    o.append(T(SX(74.5), SZ(0) + 38, "座位（站在过道往车尾看：左边是冰箱那头，右边是左门）", 15, fill="#7a7068"))
    # swatches
    yy = cy + 1190
    for i, (key, label) in enumerate(c["swatch"]):
        xx = cx + 40 + (i % 4) * 235
        y2 = yy + (i // 4) * 56
        fill = c[key]
        o.append(f'<rect x="{xx}" y="{y2}" width="40" height="40" rx="10" fill="{fill}" stroke="#00000025"/>')
        o.append(T(xx + 52, y2 + 26, label, 15, "start"))


SCHEMES = [
    dict(name="A · 薰衣草原木", mood="温馨、柔和：浅紫柜门 + 原木弧形，晚上开暖光最好看",
         shell="#efe7dc", part="#f7f0e6", trim="#c79b6b", door="#b8a2cf", door2="#d5c6e3", fridge="#b8a2cf",
         wood="#d8b483", top="#c3925f", curve="#d8b483", curve_is_wood=True, rail="#c3925f", lid="#7d6a92",
         jars=["#e9d8a6", "#c97b4a", "#8fa36a", "#b94e3f"], metal="#c9a227", kick="#8d7a95", floor="#9a8f86",
         seatbox="#d8b483", li="#2b2a2e", qq="#6d4a8c", kid="#e8823a",
         swatch=[("door", "柜门 浅紫"), ("door2", "衣柜门 更浅紫"), ("curve", "弧形 原木"), ("top", "台面 深原木"),
                 ("part", "隔墙 奶油白"), ("li", "Li 黑"), ("qq", "QQ 紫"), ("kid", "小珵 橙")]),
    dict(name="B · 李子 + 南瓜", mood="特别、有个性：深李子紫柜门，橙色弧形和椭圆口当亮点",
         shell="#efe7dc", part="#f6efe4", trim="#e8823a", door="#5b3550", door2="#5b3550", fridge="#5b3550",
         wood="#c9955c", top="#a86f3d", curve="#e8823a", curve_is_wood=False, rail="#5b3550", lid="#e8823a",
         jars=["#f1d9a8", "#d98a54", "#9fb07a", "#c45a46"], metal="#d4b25a", kick="#3d2437", floor="#8f857c",
         seatbox="#5b3550", li="#2b2a2e", qq="#9c6bc0", kid="#e8823a",
         swatch=[("door", "柜门 李子紫"), ("curve", "弧形 南瓜橙"), ("top", "台面 胡桃木色"), ("part", "隔墙 暖白"),
                 ("metal", "锁 香槟金"), ("li", "Li 黑"), ("qq", "QQ 亮紫"), ("kid", "小珵 橙")]),
    dict(name="C · 黑 + 原木 + 金", mood="酷、耐脏：哑光黑柜门 + 原木弧形，Li 会喜欢",
         shell="#ece6dd", part="#f4efe8", trim="#d8b483", door="#26262a", door2="#26262a", fridge="#26262a",
         wood="#d8b483", top="#d8b483", curve="#d8b483", curve_is_wood=True, rail="#26262a", lid="#26262a",
         jars=["#f0e2c0", "#cc7a3e", "#93a86c", "#a8443a"], metal="#c9a227", kick="#111", floor="#8a827a",
         seatbox="#d8b483", li="#2b2a2e", qq="#e7a1b8", kid="#e8823a",
         swatch=[("door", "柜门 哑光黑"), ("curve", "弧形 原木"), ("part", "隔墙 暖白"), ("metal", "锁 黄铜"),
                 ("rail", "调料架 黑"), ("li", "Li 黑"), ("qq", "QQ 粉"), ("kid", "小珵 橙")]),
    dict(name="D · 奶油 + 紫边", mood="明亮、显大：奶油白柜门，紫色弧形，橙色椭圆口",
         shell="#efe9e0", part="#f8f3ea", trim="#e8823a", door="#efe4d2", door2="#efe4d2", fridge="#efe4d2",
         wood="#d8b483", top="#c9955c", curve="#7b56a3", curve_is_wood=False, rail="#7b56a3", lid="#7b56a3",
         jars=["#f1d9a8", "#d98a54", "#9fb07a", "#c45a46"], metal="#26262a", kick="#7b56a3", floor="#9a8f86",
         seatbox="#efe4d2", li="#2b2a2e", qq="#7b56a3", kid="#e8823a",
         swatch=[("door", "柜门 奶油白"), ("curve", "弧形 紫"), ("trim", "椭圆口 橙"), ("top", "台面 原木"),
                 ("metal", "锁 黑"), ("li", "Li 黑"), ("qq", "QQ 紫"), ("kid", "小珵 橙")]),
]

if __name__ == "__main__":
    W, H = 2160, 2920
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         '<defs><filter id="card" x="-5%" y="-5%" width="110%" height="110%"><feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#5a4630" flood-opacity="0.18"/></filter>']
    for i in range(4):
        o.append(f'<linearGradient id="shadeL{i}" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity="0.22"/><stop offset="0.6" stop-color="#000" stop-opacity="0.02"/><stop offset="1" stop-color="#fff" stop-opacity="0.12"/></linearGradient>')
        o.append(f'<linearGradient id="cush{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.28"/><stop offset="0.5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.18"/></linearGradient>')
    o.append('</defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="#f3ede4"/>')
    o.append(T(W / 2, 62, "图 5 · 颜色方案 A–D", 34, bold=True))
    o.append(T(W / 2, 100, "坐垫按你们说的：Li 黑（靠左门）· QQ 紫或粉（中间）· 小珵 橙（冰箱那头）。颜色是示意，买漆前拿 Resene 试色小罐在车里白天、晚上各看一次。", 17, fill="#7a7068"))
    for i, c in enumerate(SCHEMES):
        card(o, 60 + (i % 2) * 1040, 140 + (i // 2) * 1390, c, i)
    o.append("</svg>")
    with open(os.path.join(OUT, "build-5-colors-cn.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(o))
    print("ok")

#!/usr/bin/env python3
"""Bed-foot flip board: how it is lifted, where it stops (120 deg), latch and optional gas strut. Side view, cm."""
import os, math
from front2 import t, mt, r, ln, FONT, RED
from front4 import dh, dv, BLUE

OUT = os.path.dirname(os.path.abspath(__file__))
S = 5.0
HY, HZ = 120, 42          # hinge
FY, FZ = 135, 16          # strut fixed end (inside seat box end panel)
PD = 10                   # strut point on board, from hinge


def poly(pts, fill, stroke="#3a3a3a", sw=1.3, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def panel(o, ox, oy, ang, title, strut=True):
    X = lambda y: ox + (y - 72) * S
    Z = lambda z: oy + (130 - z) * S
    a = math.radians(ang)
    d = (math.cos(a), math.sin(a))            # along board
    n = (-math.sin(a), math.cos(a))           # mattress side of board
    P = lambda s, k=0: (X(HY + d[0] * s + n[0] * k), Z(HZ + d[1] * s + n[1] * k))

    o.append(t(ox + 280, oy - 18, title, 19, bold=True))
    o.append(r(X(72), Z(130), 113 * S, 130 * S, "#fbfaf7", stroke="#bbb", sw=1))
    o.append(ln(X(72), Z(0), X(185), Z(0), "#3a3a3a", 3))
    o.append(t(X(180), Z(0) + 18, "地板", 12, "end", "#555"))
    o.append(t(X(75), Z(124), "← 车尾", 12, "start", "#555"))
    o.append(t(X(183), Z(124), "车头 →", 12, "end", "#555"))
    # fixed bed
    o.append(r(X(72), Z(40), 48 * S, 40 * S, "#e9dcc3", stroke="#a08a63", sw=1, extra='fill-opacity="0.6"'))
    o.append(t(X(96), Z(18), "床下（D 板）", 12, fill="#7a6a4a"))
    o.append(r(X(72), Z(42), 48 * S, 2 * S, "#c9a572"))
    o.append(r(X(72), Z(54), 48 * S, 12 * S, "#8fa6b8", extra='fill-opacity="0.7"'))
    o.append(t(X(92), Z(47), "床垫 12", 12))
    # seat box
    o.append(r(X(120), Z(34), 50 * S, 34 * S, "#c9a572", extra='fill-opacity="0.75"'))
    o.append(t(X(152), Z(10), "座位箱（储物）", 13))
    # cushions
    if ang == 0:
        o.append(r(X(120), Z(38), 50 * S, 4 * S, "#d98f6c"))
        o.append(r(X(120), Z(42), 50 * S, 4 * S, "#e7b49b"))
        o.append(t(X(150), Z(35.2), "坐垫 4", 11))
        o.append(t(X(150), Z(39.2), "靠垫 4", 11))
    else:
        o.append(r(X(120), Z(38), 50 * S, 4 * S, "#d98f6c"))
        o.append(t(X(152), Z(35.2), "坐垫 4", 11))
        if ang == 120:
            o.append(poly([P(0, -0.4), P(50, -0.4), P(50, -4.4), P(0, -4.4)], "#e7b49b"))
            x, y = P(27, -2.4)
            o.append(t(x, y + 4, "靠垫 4", 11, rot=60))
    # folded mattress + board
    o.append(poly([P(0, 0.7), P(57, 0.7), P(57, 12.7), P(0, 12.7)], "#8fa6b8", extra='fill-opacity="0.6"'))
    o.append(poly([P(0, 0), P(50, 0), P(50, 0.9), P(0, 0.9)], "#5a3d1e", sw=1))
    # hinge
    o.append(f'<circle cx="{X(HY):.1f}" cy="{Z(HZ):.1f}" r="6" fill="#fff" stroke="{RED}" stroke-width="2.5"/>')
    # front block on the body rib + cabin hook (rigid bar): stop and lock in one
    by, bz = 111.5, 86
    o.append(r(X(by - 2.2), Z(bz + 2.2), 4.4 * S, 4.4 * S, "#f3d6d6", stroke=RED, sw=2))
    if ang == 120:
        ex, ez = P(46, -0.4)
        o.append(ln(X(by), Z(bz), ex, ez, RED, 5))
        o.append(f'<circle cx="{ex:.1f}" cy="{ez:.1f}" r="5" fill="#fff" stroke="{RED}" stroke-width="2.5"/>')
    else:
        o.append(ln(X(by), Z(bz), X(by), Z(bz - 15), RED, 5))
    # strut
    if strut:
        px, pz = HY + d[0] * PD, HZ + d[1] * PD
        L = math.hypot(px - FY, pz - FZ)
        o.append(ln(X(FY), Z(FZ), X(px), Z(pz), BLUE, 4))
        for (cx, cz) in ((FY, FZ), (px, pz)):
            o.append(f'<circle cx="{X(cx):.1f}" cy="{Z(cz):.1f}" r="4.5" fill="{BLUE}"/>')
        o.append(t(X(FY) + 12, Z(FZ - 1), f"气撑此时长 {L:.1f}", 13, "start", BLUE, True))
    return X, Z, P


def latch(o, ox, oy):
    o.append(t(ox, oy, "风钩怎么用（左右各一个，代替上一条说的拉紧搭扣）", 19, "start", bold=True))
    for i, (ttl, closed) in enumerate((("① 板还没到位：钩子垂在木方上", False), ("② 板掀到 120 度：把钩子搭进板上的环", True))):
        x0, y0 = ox + i * 430, oy + 30
        o.append(t(x0, y0 + 4, ttl, 14, "start", bold=True))
        o.append(r(x0 + 250, y0 + 30, 70, 70, "#f3d6d6", stroke=RED, sw=2))
        o.append(t(x0 + 285, y0 + 118, "木方（拧在车身肋上）", 12))
        o.append(t(x0 + 285, y0 + 134, "在板的前面，不碰床垫", 12))
        o.append(f'<circle cx="{x0+285}" cy="{y0+65}" r="6" fill="#fff" stroke="#333" stroke-width="3"/>')
        if closed:
            o.append(r(x0 + 40, y0 + 20, 16, 110, "#5a3d1e", extra=f'transform="rotate(-30 {x0+48} {y0+75})"'))
            o.append(t(x0 + 60, y0 + 150, "翻板上角（背面垫小木块）", 12))
            o.append(ln(x0 + 285, y0 + 65, x0 + 82, y0 + 50, RED, 6))
            o.append(f'<circle cx="{x0+78}" cy="{y0+50}" r="7" fill="#fff" stroke="#333" stroke-width="3"/>')
            o.append(t(x0 + 180, y0 + 44, "钩杆 150 毫米（硬的）", 12, fill=RED, bold=True))
            o.append(t(x0 + 78, y0 + 30, "环", 12))
        else:
            o.append(ln(x0 + 285, y0 + 65, x0 + 285, y0 + 100, RED, 6))
            o.append(r(x0 + 110, y0 + 20, 16, 110, "#5a3d1e", extra=f'transform="rotate(10 {x0+118} {y0+75})"'))
            o.append(t(x0 + 118, y0 + 150, "翻板（还在往后走）", 12))
    o.append(t(ox, oy + 216, "· 钩杆是硬的：板往后倒它拉住，板往前弹它顶住。所以它既是限位，也是锁。", 14, "start"))
    o.append(t(ox, oy + 242, "· 放下床：一只手把钩子从环里挑出来，板就能放平。", 14, "start"))
    o.append(t(ox, oy + 268, "· Mitre 10：Jaeco 风钩 150 毫米不锈钢 $18.15 一个，买 2 个。木方和环的位置现场比着拧。", 14, "start"))
    o.append(t(ox, oy + 294, "· 为什么改：木方如果放在板后面，那里正好是折过去的床垫，顶不到板。", 14, "start", fill=RED))


def build():
    W, H = 1930, 1330
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 40, "床脚翻板怎么操作 · 侧视（从左门往里看）· 单位厘米", 25, bold=True),
         t(W / 2, 68, "一个动作从平掀到 120 度，中间不用换手。蓝色 = 气撑（以后想加再加）。红圈 = 合页。红色 = 风钩和它的木方。", 15, fill="#444")]
    oy = 120
    # 1 night
    X, Z, P = panel(o, 40, oy, 0, "① 晚上：放平睡觉")
    o.append(dv(X(174), Z(34), Z(0), "座位箱 34"))
    o.append(dv(X(174), Z(42), Z(34), "8"))
    o.append(dh(X(120), X(170), Z(64), "翻板 50（7 厚胶合板）"))
    o.append(dh(X(170), X(177), Z(58), "7"))
    o.append(t(X(182), Z(58) + 16, "床垫伸出", 11, "end", RED))
    o.append(dv(X(78), Z(42), Z(0), "床板面 42", left=True))
    o.append(mt(X(150), Z(84), ["手从这里（床垫脚头下面）", "抓住板的前边往上掀"], 13, "#1d1d1d"))
    o.append(ln(X(165), Z(74), X(169), Z(45), "#1d1d1d", 1.5))
    o.append(mt(X(100), Z(100), ["木方和风钩在侧墙上", "（离地约 86，平时钩子垂着）"], 12, RED))
    # 2 mid
    X, Z, P = panel(o, 660, oy, 60, "② 往上掀：一只手，一直推过竖直")
    o.append(mt(X(152), Z(100), ["0–90 度：要用力（估约 3 公斤）", "过了 90 度：板自己往后倒"], 13))
    o.append(mt(X(150), Z(64), ["合页处床垫", "被压扁（先放点气）"], 12, "#444"))
    # 3 day
    X, Z, P = panel(o, 1280, oy, 120, "③ 白天：掀到 120 度，搭上风钩")
    o.append(dv(X(178), Z(38), Z(0), "坐面 38"))
    o.append(dv(X(83), Z(85.3), Z(42), "板上边比床板高 43", left=True))
    o.append(dh(X(95), X(120), Z(112), "往后 25"))
    o.append(dh(X(125), X(170), Z(46), "座深约 45"))
    o.append(t(X(146), Z(70), "120°", 20, fill=RED, bold=True))
    o.append(f'<path d="M {X(140):.1f} {Z(42):.1f} A {20*S:.1f} {20*S:.1f} 0 0 0 {X(110):.1f} {Z(59.3):.1f}" fill="none" stroke="{RED}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    o.append(mt(X(152), Z(104), ["风钩（硬杆）", "一头在木方，一头钩住板"], 13, RED))
    o.append(ln(X(140), Z(99), X(106), Z(85), RED, 1.5))
    o.append(dv(X(183), Z(125), Z(38), "头顶净高 87（边）", left=True, col="#555"))

    ny = 830
    latch(o, 60, ny)
    nx = 980
    o.append(t(nx, ny, "气撑（先不买；以后想加，板和箱子都不用改）", 19, "start", bold=True))
    notes = [
        "· 气撑只是一根会伸长的杆。板掀多大角度，它就跟着伸多长，不是只能到 90 度。",
        "· 上端拧在翻板上：离合页 10。下端拧在座位箱的端板内侧：合页往车头 15、往下 26。",
        "· 这样装：放平时长 26.5，掀到 120 度时长 40，正好伸到头 → 选伸直 400、行程 150 毫米的。",
        "· 左右各一根，每根约 70–80 牛（估，要等称了床垫才准）。太大的话板晚上会自己翘起来。",
        "· 代价：气撑要穿过座位箱顶面，箱顶两端各开一条槽，垫子两端各短 3。",
        "· 我的建议：先不装。板加床垫脚这一截估约 6 公斤，手上约 3 公斤，单手能掀。",
    ]
    for i, s in enumerate(notes):
        o.append(t(nx, ny + 34 + i * 28, s, 14, "start"))
    o.append(t(nx, ny + 224, "要你确认 / 量的", 19, "start", bold=True))
    asks = [
        "· 垫子：现在后面那 14 不再被床垫占着，两块 150 × 50 × 4 的垫子就够（晚上叠放，白天一坐一靠）。",
        "  你原来的三块垫子方案也能用。选哪个你定。",
        "· 车身越往上越窄（70 高处约 140）。板的上边要收窄，否则掀不起来：请量离地 85 高处的车内宽。",
        "· 图里板的重量、掀的力气、气撑牛数都是估的。",
    ]
    for i, s in enumerate(asks):
        o.append(t(nx, ny + 258 + i * 28, s, 14, "start"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "flip-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote flip-cn.svg")

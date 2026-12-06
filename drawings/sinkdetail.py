#!/usr/bin/env python3
"""Figure 4: sink cabinet interior (water containers on dollies) + middle cabinet bifold door."""
import os, math
from final1 import V, head, table, poly, rpath, t, mt, r, ln, RED, BLUE, PLY18, PLY12, BEN, GREY, OUT

# ---- container sizes (cm) – from product pages, see notes
FR = dict(name="清水桶", W=19.0, D=33.0, H=45.0)      # right, tall
GR = dict(name="灰水桶", W=19.0, D=27.0, H=28.0)      # left, low
CAST, BASE, RIM = 3.2, 1.2, 3.0                       # castor height (est), dolly ply, rim strip height
DW = 21.0                                              # dolly width
WATER = "#cfe3f3"; GREYW = "#c9c4b8"


def dolly_plan(v, x0, y0, w, d, tank, col, lab):
    v.box(x0, y0, x0 + w, y0 + d, PLY12, stroke="#7a5a2c", sw=1.6)
    for (cx, cy) in ((x0 + 2.5, y0 + 2.5), (x0 + w - 2.5, y0 + 2.5), (x0 + 2.5, y0 + d - 2.5), (x0 + w - 2.5, y0 + d - 2.5)):
        v.o.append(f'<circle cx="{v.A(cx):.1f}" cy="{v.B(cy):.1f}" r="{1.3*v.S:.1f}" fill="none" stroke="#555" stroke-width="1.2"/>')
    tx = x0 + (w - tank["W"]) / 2; ty = y0 + (d - tank["D"]) / 2
    v.box(tx, ty, tx + tank["W"], ty + tank["D"], col, extra='fill-opacity="0.85"')
    v.note(x0 + w / 2, y0 + d / 2, lab, 11)


def sink():
    W, H = 2200, 1900
    o = head(W, H, "图 4 · 水槽柜里的水桶 + 中间柜折叠门 · 单位厘米",
             "水桶放在带轮子的托板上，从柜门推进拉出。尺寸来自商品网页；托板轮子高度是估的，买到轮子再定。")
    # ======== plan at floor level
    p = V(o, 120, 170, 13.0, -6, 252)
    o.append(t(p.A(25), 140, "① 水槽柜俯视（台面拿掉，看地面）", 19, bold=True))
    # partition, wall, pit
    p.box(-6, 248.8, 56, 250, PLY12, stroke="#7a5a2c")
    p.box(-6, 205, 0, 250, "#e5e1d8", stroke="none")
    p.line(0, 205, 0, 250, "#2e7d32", 4)
    p.text(-3, 230, "左门", 12, fill="#2e7d32", rot=-90)
    p.box(0, 205, 16, 235, "#cfcfcf", stroke="#6b6b6b", extra='stroke-dasharray="6 4"')
    p.text(8, 207.5, "台阶坑", 10, fill="#555")
    # pit cover inside cabinet
    o.append(poly([(p.A(6.3), p.B(235)), (p.A(16), p.B(235)), (p.A(16), p.B(213)), (p.A(9), p.B(218))], "#d7c39d", extra='fill-opacity="0.9" stroke-dasharray="3 2"'))
    p.text(12.5, 231, "坑盖板 K8", 10)
    p.text(12.5, 228.5, "和地板一样平", 10)
    # carcass
    p.box(4.5, 228.8, 6.3, 248.8, PLY18)
    for rr, sw in ((18, 3.2), (17, 1.0)):
        o.append(f'<path d="M {p.A(4.5 + 18 - rr):.1f} {p.B(228.8):.1f} A {rr*p.S:.1f} {rr*p.S:.1f} 0 0 1 {p.A(22.5):.1f} {p.B(228.8 - rr):.1f}" fill="none" stroke="#7a5a2c" stroke-width="{sw}"/>')
    p.box(49.1, 210.8, 50.9, 248.8, PLY18)
    p.box(22.5, 210.8, 23.7, 213.8, PLY18)           # receiving block for clip
    p.text(17, 209, "弧形板 C1", 10, fill="#7a5a2c")
    # door + swing (hinge right)
    p.box(22.7, 209.6, 49.9, 210.8, PLY12)
    o.append(f'<path d="M {p.A(22.7):.1f} {p.B(210.2):.1f} A {27.2*p.S:.1f} {27.2*p.S:.1f} 0 0 0 {p.A(49.9):.1f} {p.B(183):.1f}" fill="none" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    p.line(49.9, 210.8, 49.9, 183, BLUE, 2.5)
    p.text(46, 196, "门开 90°", 11, "end", BLUE)
    # batten
    p.box(23.7, 211, 49.1, 212.8, "#8b5a2b")
    p.text(36.4, 214.2, "挡条 K14（拿掉才能拉出）", 10, fill="#8b5a2b")
    for xc in (24.6, 48.2):
        p.box(xc - 0.8, 211.2, xc + 0.8, 212.6, "#222")
    p.text(24.4, 216.4, "搭扣", 10, "start")
    p.text(48.5, 216.4, "搭扣", 10, "end")
    # dollies
    dR_x = 49.1 - 0.2 - DW; dR_y = 248.8 - 0.3 - (FR["D"] + 1.6)
    dL_x = 6.5; dL_y = 248.8 - 0.3 - (GR["D"] + 1.6)
    dolly_plan(p, dR_x, dR_y, DW, FR["D"] + 1.6, FR, WATER, ["②", FR["name"], f'{FR["W"]:g} × {FR["D"]:g}', "直着拉出"])
    dolly_plan(p, dL_x, dL_y, DW, GR["D"] + 1.6, GR, GREYW, ["①", GR["name"], f'{GR["W"]:g} × {GR["D"]:g}', "先往右再拉出"])
    # check left dolly corner vs curve
    cx, cy = 22.5 - dL_x, 228.8 - dL_y
    gap = 17 - math.hypot(cx, cy)
    p.text(dL_x + 1, dL_y - 1.6, f"托板角离弧形板还有 {gap:.1f}", 10, "start", RED)
    # sink outline + drain + tap
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{15*p.S:.1f}" fill="none" stroke="#666" stroke-width="1.2" stroke-dasharray="5 4"/>')
    o.append(f'<circle cx="{p.A(27.7):.1f}" cy="{p.B(229.3):.1f}" r="{2*p.S:.1f}" fill="#777"/>')
    o.append(f'<circle cx="{p.A(10.5):.1f}" cy="{p.B(243.5):.1f}" r="{1.75*p.S:.1f}" fill="{BLUE}"/>')
    p.text(13, 245.6, "水龙头", 10, "start", BLUE)
    # moving arrows
    def arrow(pts, col):
        d = " ".join(f"{'M' if i == 0 else 'L'} {p.A(a):.1f} {p.B(b):.1f}" for i, (a, b) in enumerate(pts))
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3" marker-end="url(#ah)"/>')
    o.append('<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2e7d32"/></marker></defs>')
    arrow([(dR_x + DW / 2 + 3, dR_y + 6), (dR_x + DW / 2 + 3, 188)], "#2e7d32")
    arrow([(dL_x + DW / 2, dL_y + 8), (dR_x + DW / 2 - 3, dL_y + 8), (dR_x + DW / 2 - 3, 188)], "#2e7d32")
    p.text(30, 186, "绿线 = 拉出的路线：先拉右边②，再把①往右推，然后直着拉出", 11, "middle", "#2e7d32")
    # dims
    p.H(6.3, 49.1, 248.8, "柜内净宽 42.8", off=-26)
    p.H(dL_x, dL_x + DW, dL_y, f"托板 {DW:g}", off=6, up=False)
    p.H(dR_x, dR_x + DW, dR_y, f"托板 {DW:g}", off=6, up=False)
    p.H(22.5, 49.1, 205, "门洞净宽 26.6", off=0, up=False)
    p.Vd(50.9, 210.8, 248.8, "柜深 38", off=36)
    p.Vd(dR_x + DW, dR_y, 248.5, f"{FR['D'] + 1.6:g}", off=-14, left=True)
    p.Vd(dL_x, dL_y, 248.5, f"{GR['D'] + 1.6:g}", off=14)
    return o, p


if __name__ == "__main__":
    o, p = sink()
    o.append("</svg>")
    with open(os.path.join(OUT, "build-4-sink-cn.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(o))
    print("ok")

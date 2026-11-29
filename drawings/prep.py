#!/usr/bin/env python3
"""Prep sheet for the day before assembly: bracket positions on the three D boards and marking lines on the A panels.
Dimensions in mm."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "WenQuanYi Zen Hei, Arial, sans-serif"
RED = "#b02a2a"
WOOD = "#d9b98a"
DARK = "#8c6a36"
BR = "#5f6f7a"


def t(x, y, s, size=15, anchor="middle", fill="#1d1d1d", bold=False):
    fw = ' font-weight="bold"' if bold else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{fw}>{s}</text>'


def r(x, y, w, h, fill, stroke="#3a3a3a", sw=1.3, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def ln(x0, y0, x1, y1, stroke="#3a3a3a", sw=1.5, extra=""):
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def build():
    W, H = 1500, 1720
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         t(W / 2, 44, "今天的准备：D 板装角码、A 板画线（单位毫米）", 28, bold=True)]

    # ---------- 1. how a bracket sits
    o.append(t(70, 100, "① 角码怎么装（从板的一头看）", 19, "start", bold=True))
    bx, by = 150, 130
    o.append(ln(60, by + 170, 520, by + 170, "#6b6b6b", 4))
    o.append(t(70, by + 192, "地面", 14, "start", "#6b6b6b"))
    o.append(r(bx + 120, by, 36, 170, WOOD))
    o.append(t(bx + 138, by + 80, "D", 20, fill="#5a3d12", bold=True))
    o.append(t(bx + 138, by - 10, "上边", 13, fill="#666"))
    for side in (-1, 1):
        x0 = bx + 120 if side < 0 else bx + 156
        o.append(r(x0 - 5 if side < 0 else x0, by + 116, 5, 54, BR))
        o.append(r(x0 - 59 if side < 0 else x0, by + 165, 59, 5, BR))
    o.append(t(bx + 235, by + 140, "角码立着的一边贴板面", 14, "start"))
    o.append(t(bx + 235, by + 162, "平的一边贴地，和板的底边齐平", 14, "start"))
    notes = ["做法：把 D 板底边朝下立在平地上，一人扶住；",
             "角码放在地上靠紧板面，用短螺丝（6g×16，T15 批头）拧进板里。",
             "短螺丝不用先钻孔，直接拧。电钻扭力调到 6–8，贴紧就停。",
             "角码上朝板面的孔都要拧上螺丝。平的那一边今天不动，明天拧进车地板。"]
    for i, s in enumerate(notes):
        o.append(t(640, 150 + i * 30, s, 15, "start", RED if i == 2 else "#1d1d1d"))

    # ---------- 2. three D boards
    o.append(t(70, 370, "② 三块 D 板：角码位置（从板的“尾门端”量到角码中心）", 19, "start", bold=True))
    o.append(t(70, 398, "先在每块 D 上用铅笔写：哪头是“尾”（朝尾门）、哪边是“上”。用大的那种角码（44.5×27×27），共 12 个。", 15, "start"))
    S = 0.78
    ox = 260

    def board(y, name, top_label, top_pos, bot_label, bot_pos):
        o.append(t(70, y + 12, name, 20, "start", "#5a3d12", bold=True))
        o.append(r(ox, y, 1200 * S, 22, WOOD))
        o.append(t(ox - 12, y + 16, "尾", 15, "end", RED, bold=True))
        o.append(t(ox + 1200 * S + 12, y + 16, "车头", 14, "start", "#666"))
        o.append(t(ox + 600 * S, y + 16, "D（1200 长）", 13, fill="#5a3d12"))
        for p in top_pos:
            o.append(r(ox + p * S - 17, y - 22, 34, 22, BR))
            o.append(ln(ox + p * S, y - 22, ox + p * S, y - 34, RED, 1))
            o.append(t(ox + p * S, y - 40, str(p), 15, fill=RED, bold=True))
        for p in bot_pos:
            o.append(r(ox + p * S - 17, y + 22, 34, 22, BR))
            o.append(ln(ox + p * S, y + 44, ox + p * S, y + 56, RED, 1))
            o.append(t(ox + p * S, y + 72, str(p), 15, fill=RED, bold=True))
        o.append(t(ox + 1200 * S - 6, y - 30, top_label, 14, "end", "#333"))
        o.append(t(ox + 1200 * S - 6, y + 64, bot_label, 14, "end", "#333"))

    board(500, "D-左", "↑ 靠左墙的一面", (200, 400), "↓ 朝箱子巷道的一面", (300, 1000))
    board(680, "D-中", "↑ 左面", (200, 1000), "↓ 右面", (300, 900))
    board(860, "D-右", "↑ 朝箱子巷道的一面", (300, 1000), "↓ 靠右墙的一面", (200, 400))
    o.append(t(70, 968, "“左、右”是指：站在尾门外、面朝车里时的左和右。", 15, "start", RED))
    o.append(t(70, 996, "两面的角码故意错开，螺丝才不会在板里顶到一起。靠墙一面的两个都在尾门那一头，是为了避开轮拱（那里伸不进电钻）。", 15, "start"))
    o.append(t(70, 1024, "C、E、F 的角码今天先不装，明天在车里现场装。", 15, "start", bold=True))

    # ---------- 3. A panel
    o.append(t(70, 1100, "③ 两块 A 板：今天只画线，不钻孔", 19, "start", bold=True))
    S2 = 0.6
    ax, ay = 300, 1170
    o.append(r(ax, ay, 1500 * S2, 600 * S2, WOOD))
    o.append(t(ax + 750 * S2, ay + 600 * S2 + 26, "A（1500 × 600），两块画法一样", 14, fill="#5a3d12"))
    o.append(t(ax - 14, ay + 300 * S2 + 5, "左墙这头", 14, "end", "#666"))
    for p in (239, 757, 1275):
        o.append(ln(ax + p * S2, ay, ax + p * S2, ay + 600 * S2, RED, 2, 'stroke-dasharray="9 5"'))
        o.append(t(ax + p * S2, ay - 12, str(p), 16, fill=RED, bold=True))
        for q in (75, 225, 375, 525):
            o.append(f'<circle cx="{ax + p * S2:.1f}" cy="{ay + q * S2:.1f}" r="5" fill="#fff" stroke="{RED}" stroke-width="2"/>')
    for q in (75, 225, 375, 525):
        o.append(t(ax + 1500 * S2 + 14, ay + q * S2 + 5, str(q), 14, "start", RED))
    o.append(t(ax + 1500 * S2 + 14, ay - 12, "离板边", 13, "start", RED))
    o.append(t(ax, ay - 40, "从左墙这头量：", 14, "start", RED))
    a_notes = ["在板的上面，从同一头量 239、757、1275，各画一条横穿板子的铅笔线（三条线 = 三块 D 的位置）。",
               "每条线上点 4 个记号：离板边 75、225、375、525。",
               "今天不要钻。明天 D 板固定好、A 板盖上去之后，先看线是不是正对着下面的 D，对准了再用 3 毫米钻头",
               "连板带 D 一起钻下去（钻约 40 深），然后拧长螺丝（8g×40，T20 批头）。"]
    for i, s in enumerate(a_notes):
        o.append(t(70, 1600 + i * 28, s, 15, "start", RED if i == 2 else "#1d1d1d"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    with open(os.path.join(OUT, "prep-cn.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote prep-cn.svg")

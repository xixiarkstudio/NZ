#!/usr/bin/env python3
"""Cutting sheets for the store: one sheet per A4 landscape page, vector, labels in mm, English.
Writes shopping/cut-sheets.html (turned into cut-sheets.pdf by shopping/cutpdf.js)."""
import os, re
from cutplan import S18A, S18B, S12A, S12B, A26, A18, check

HERE = os.path.dirname(os.path.abspath(__file__))
SHOP = os.path.join(HERE, "..", "shopping")
EN = {"头托板（长度以后定）": "STRIP - leave whole", "P1 隔墙": "P1", "K1 台面长段": "K1-A", "K1 转角段": "K1-B",
      "S1 底板条": "S1", "S1 挡条": "S1", "K4（自己锯到 45）": "K4", "T3 条": "T3 strip"}
SHEETS = [("18 mm sheet 1", "Tigerply 18 mm, 2400 x 1200", S18A, 240, 120, "#d9b98a"),
          ("18 mm sheet 2", "Tigerply 18 mm, 2400 x 1200", S18B, 240, 120, "#d9b98a"),
          ("12 mm sheet 1", "Tigerply 12 mm, 2400 x 1200", S12A, 240, 120, "#efe0c4"),
          ("12 mm sheet 2", "Tigerply 12 mm, 2400 x 1200", S12B, 240, 120, "#efe0c4"),
          ("Acacia panel 2200 x 600 x 26", "SpecRite brown acacia, 2200 x 600 x 26", A26, 220, 60, "#c9a070"),
          ("Acacia panel 1200 x 600 x 18", "SpecRite brown acacia, 1200 x 600 x 18", A18, 120, 60, "#c9a070")]


def mm(v):
    return f"{round(v * 10):d}"


def svg(parts, L, Wd, fill):
    check(parts, L, Wd)
    W, H = L * 10, Wd * 10
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 {W + 8} {H + 8}" font-family="Arial, Helvetica, sans-serif">',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="#eeeeea" stroke="#333" stroke-width="5"/>']
    for (n, x, y, l, w) in parts:
        X, Y, LL, WW = x * 10, y * 10, l * 10, w * 10
        o.append(f'<rect x="{X:.0f}" y="{Y:.0f}" width="{LL:.0f}" height="{WW:.0f}" fill="{fill}" stroke="#222" stroke-width="3"/>')
        name, dim = EN.get(n, n), f"{mm(l)} x {mm(w)}"
        if WW >= 150:
            fs = min(46, LL / (max(len(name), len(dim)) * 0.62))
            o.append(f'<text x="{X + LL / 2:.0f}" y="{Y + WW / 2 - fs * 0.25:.0f}" font-size="{fs:.0f}" text-anchor="middle" font-weight="bold">{name}</text>')
            o.append(f'<text x="{X + LL / 2:.0f}" y="{Y + WW / 2 + fs * 0.95:.0f}" font-size="{fs:.0f}" text-anchor="middle">{dim}</text>')
        else:
            s = f"{name}   {dim}"
            fs = min(46, WW * 0.62, LL / (len(s) * 0.58))
            o.append(f'<text x="{X + LL / 2:.0f}" y="{Y + WW / 2 + fs * 0.36:.0f}" font-size="{fs:.0f}" text-anchor="middle"><tspan font-weight="bold">{name}</tspan>   {dim}</text>')
    o.append("</svg>")
    return "\n".join(o)


def steps():
    s = open(os.path.join(SHOP, "list.html")).read()
    return {m.group(1): m.group(2) for m in re.finditer(r'<div class="en"><b>([^<]+)</b><br>\n(.*?)</div>', s, re.S)}


def main():
    st = steps()
    h = ['<!doctype html><html><head><meta charset="utf-8"><style>',
         '@page{size:A4 landscape;margin:9mm}body{font-family:Arial,Helvetica,sans-serif;margin:0;color:#111}',
         '.pg{page-break-after:always}.pg:last-child{page-break-after:auto}h1{font-size:17pt;margin:0 0 1mm}',
         '.sub{font-size:10.5pt;margin:0 0 2mm}.rule{font-size:11pt;font-weight:bold;border:0.5mm solid #b00;color:#b00;padding:1.5mm 2.5mm;margin:0 0 2.5mm}',
         'svg{width:100%;display:block}.st{font-size:12pt;line-height:1.45;margin-top:3mm}.ft{font-size:9.5pt;color:#444;margin-top:2mm}',
         '</style></head><body>']
    for i, (title, sub, parts, L, Wd, fill) in enumerate(SHEETS):
        assert title in st, title
        box = "max-width:%dmm" % (228 if L == 240 else (270 if L == 220 else 240))
        h.append(f'<div class="pg"><h1>{i + 1} / {len(SHEETS)} &nbsp; {title}</h1><div class="sub">{sub}. All sizes in mm: length x width. Grey = offcut.</div>')
        h.append('<div class="rule">Please cut every piece to the exact size shown. The saw cut should come out of the offcut, not out of the piece. Please keep all offcuts for me.</div>')
        h.append(f'<div style="{box}">{svg(parts, L, Wd, fill)}</div>')
        h.append(f'<div class="st">{st[title]}</div></div>')
    h.append("</body></html>")
    open(os.path.join(SHOP, "cut-sheets.html"), "w").write("\n".join(h))
    print("ok")


if __name__ == "__main__":
    main()

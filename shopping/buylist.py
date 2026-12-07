#!/usr/bin/env python3
"""Buy list by shop with picture + link per item -> buy-list.html (then node buylist.js -> buy-list.pdf)."""
import json, os, re, subprocess, html
D = os.path.dirname(os.path.abspath(__file__))
BUN = json.load(open(os.path.join(D, 'bunnings-products.json'), encoding='utf8'))
def bun(code):
    for h, (lab, im) in BUN.items():
        if h.endswith('_p' + code):
            name = lab.split(', ')[0]
            price = float(re.search(r'Price \$([\d.,]+)', lab).group(1).replace(',', ''))
            return name, price, 'https://www.bunnings.co.nz' + h, im
    raise SystemExit('missing ' + code)
def img(key, url):
    if not url: return ''
    p = os.path.join(D, 'img', key + '.jpg')
    if 'mitre10' in url: return ''
    if not os.path.exists(p) or os.path.getsize(p) < 1500:
        u = url + ('?t=w300dpr1' if 'bunnings' in url else '')
        subprocess.run(['curl', '-sL', '-m', '40', '-o', p, u])
    return 'img/' + key + '.jpg' if os.path.exists(p) and os.path.getsize(p) > 1500 else ''
# code, qty, 中文说明
B = [
 ('0170556', 2, '18 mm 胶合板（裁板单：18 mm sheet 1、2）'),
 ('0170555', 2, '12 mm 胶合板（裁板单：12 mm sheet 1、2）'),
 ('0445845', 1, '棕色相思木台面板 26 厚：台面 + 调料架'),
 ('0446778', 1, '棕色相思木板 18 厚：冰箱挡板 R1 + 翻板桌 K4'),
 ('0794476', 2, '刷子 50 mm'),
 ('0328966', 1, '小滚筒套装'),
 ('0472187', 2, '砂纸（混合粗细 15 张装）；数量是估的'),
 ('4169773', 27, '合页：柜门 14（水槽柜 4、中间柜 4、衣柜 4、右端门 K10 2）+ 折叠桌 6 + 座位盖 4 + 翻板 F1 3'),
 ('2433594', 2, '合页用的短沉头螺丝 12 mm（12 mm 板不会穿）。到店先拿一个合页试，头会不会从孔里漏过去；会漏就问店员换粗一号的 12 mm'),
 ('3962401', 5, '角码 40 个（估）：座位竖板 8、橱柜竖板 12、隔墙 6、冰箱罩和底板 8、衣柜 6'),
 ('2433803', 2, '角码拧在 18 mm 板上用，16 mm 长'),
 ('0920256', 1, '角码拧在 12 mm 板上用（隔墙、衣柜），12 mm 长'),
 ('2434150', 1, '18 mm 板对接（板面拧进板边），40 mm 长；数量是估的'),
 ('2434126', 1, '12 mm 板拧到 18 mm 板边，30 mm 长；数量是估的'),
 ('0830569', 1, '木工胶：台面两块拼接、木条'),
 ('3970376', 2, '翻板桌 K4（45 × 36.5）的折叠支架，装在左端板外面；用了它就不用合页。承重网页没看到，到店看包装'),
 ('0164116', 2, '翻板 F1 两头的 150 mm 风钩（撑住靠背）'),
 ('0311925', 2, '折叠桌两条腿的 65 mm 风钩'),
 ('0133207', 2, '插销：马桶托板 1 + 右端门 K10 1。挡条 K16 还要 2 个，可以以后再买'),
 ('3977208', 1, '马桶托板底下的滑片（钉的）。看钉子长度，不能长过 12 mm'),
 ('0128932', 1, '厨卫硅胶：页面有两个颜色，拿半透明 Translucent（I/N 0128934）'),
 ('1660573', 1, '胶枪（打硅胶用）'),
 ('0220786', 1, '快速夹 2 个：锯板时夹住'),
 ('0211092', 2, '12 L 带龙头水桶：验车时加的清水、灰水各一个。到店量尺寸'),
 ('0231464', 1, '凸轮扣绑带 2 条'),
]
rows = []; total = 0
for code, q, note in B:
    name, price, url, im = bun(code)
    total += price * q
    rows.append((img('b' + code, im), name, 'I/N ' + code, url, price, q, note))
EXTRA_B = [('Bondall Monocel Waterbased Clear 1L Satin（水性透明清漆）', 29.00, 3,
            '12/6 查到 $29.00；今天在网站上没搜到这款的页面，没有链接和图片，到店问店员。要水性、无味的',
            'https://www.bunnings.co.nz/search/products?q=monocel%20waterbased%20clear'),
           ('店里裁板费', None, None, '没核实，估 $40', '')]
total_b = total + 29 * 3 + 40
def tr(im, name, code, url, price, q, note):
    pic = f'<img src="{im}">' if im else ''
    link = f'<a href="{url}">{html.escape(url)}</a>' if url else ''
    p = f'${price:.2f}' if price is not None else '估'
    s = f'${price*q:.2f}' if price is not None and q else ''
    return (f'<tr><td class="c"></td><td class="p">{pic}</td><td><b>{html.escape(name)}</b> <span class="small">{code}</span><br>{note}'
            f'<br><span class="l">{link}</span></td><td class="n">{p}</td><td class="n">{q or ""}</td><td class="n">{s}</td></tr>')
H = '<tr><th class="c">✓</th><th>图</th><th>东西</th><th class="n">单价</th><th class="n">数量</th><th class="n">小计</th></tr>'
o = ['''<!doctype html><html lang="zh"><head><meta charset="utf-8"><title>采购清单（按店）</title><style>
@page{size:A4;margin:10mm}
body{font-family:"WenQuanYi Zen Hei",sans-serif;font-size:10pt;color:#111;margin:0}
h1{font-size:16pt;margin:0 0 2mm} h2{font-size:12.5pt;margin:5mm 0 1.5mm;padding:1.5mm 2mm;background:#e8e8e8;break-after:avoid}
table{width:100%;border-collapse:collapse} tr{break-inside:avoid}
th,td{border:0.3mm solid #666;padding:1.2mm 1.6mm;text-align:left;vertical-align:top;line-height:1.4}
th{background:#f4f4f4} td.n,th.n{text-align:right;white-space:nowrap} td.c{width:6mm} td.p{width:24mm;padding:0.6mm}
td.p img{width:24mm;height:24mm;object-fit:contain;display:block}
.small{font-size:8.5pt;color:#333} .l{font-size:7.5pt;word-break:break-all} a{color:#0645ad}
.en{font-family:monospace;border:0.3mm solid #999;padding:1.5mm 2mm;margin:1.5mm 0} .sum td{font-weight:bold}
p,li{margin:1mm 0;line-height:1.45} ul{margin:1mm 0;padding-left:5mm}
</style></head><body>
<h1>采购清单（按店）</h1>
<p class="small">2026-12-08 查价，NZD 含 GST。Bunnings 的价格、链接、图片是今天从 bunnings.co.nz 搜索页读的；门店库存没查。标“估”的是估的。</p>
<h2>1. Bunnings Queenstown（148/150 Frankton-Ladies Mile Hwy，03 746 7400）</h2>
<table>''' + H]
for r in rows[:4]: o.append(tr(*r))
for name, price, q, note, url in EXTRA_B[1:]: o.append(tr('', name, '', url, price, q, note))
for r in rows[4:6]: o.append(tr(*r))
name, price, q, note, url = EXTRA_B[0]; o.append(tr('', name, '', url, price, q, note))
for r in rows[6:]: o.append(tr(*r))
o.append(f'<tr class="sum"><td></td><td></td><td colspan="3">小计（含清漆 $87、裁板费估 $40）</td><td class="n">约 ${total_b:.0f}</td></tr></table>')
o.append('''<p>问店员：</p>
<div class="en">Do you have Bondall Monocel Waterbased Clear, 1 litre, satin? I need a water-based clear coat with low odour.</div>
<div class="en">Which screws fit this hinge? I need them 12 mm long, countersunk.</div>
<div class="en">Could you cut these sheets on the panel saw from my cutting list? How much is it per cut?</div>''')
# Mitre 10
M = [('m269162', 'https://ccapi.mitre10.co.nz/medias/sys_master/productimages/h16/h0c/10937923633182/Mitre10-300x300_Mitre10-WorkingFormat_269162xlg/Mitre10-300x300-Mitre10-WorkingFormat-269162xlg.jpg',
      'Black+Decker 18V POWERCONNECT Cordless Pendulum Jigsaw Skin Only', 'SKU 269162',
      'https://www.mitre10.co.nz/shop/black-decker-18v-powerconnect-cordless-pendulum-jigsaw-skin-only/p/269162', 89.99, 1, '曲线锯，只有机身，用你现有的电池'),
     ('m277302', 'https://ccapi.mitre10.co.nz/medias/sys_master/productimages/h17/hc4/8815843770398/Mitre10-300x300_Mitre10-WorkingFormat_277302xlg/Mitre10-300x300-Mitre10-WorkingFormat-277302xlg.jpg',
      'Number 8 Jigsaw Blade Set 14 Piece Assorted', 'SKU 277302',
      'https://www.mitre10.co.nz/shop/number-8-jigsaw-blade-set-14-piece-assorted/p/277302', 12.75, 1, '曲线锯条 14 支')]
o.append('<h2>2. Mitre 10 Cromwell（20 Elspeth Street）</h2><table>' + H)
for k, iu, name, code, url, price, q, note in M: o.append(tr(img(k, iu), name, code, url, price, q, note))
o.append(tr('', '灰水管、管夹', '', '', None, None, '等水槽柜装好、量了长度再买；估 $30'))
o.append('<tr class="sum"><td></td><td></td><td colspan="3">小计</td><td class="n">约 $133</td></tr></table>')
# online
O = [('o-toilet', 'https://cdn.shopify.com/s/files/1/0966/9931/8553/files/10_litre_portable_toilet_and_fix-a-potty_bracket_for_Green_certification.png?v=1782257847&width=300',
      '10L Portable Toilet + Fix-a-Potty Bracket', 'Kiwi Self Contained',
      'https://www.kiwiselfcontained.co.nz/products/10l-portable-toilet-and-fix-a-potty-bracket', 189.99, 1, '马桶 + 固定架；运费结账时才算（估 $15）'),
     ('o-tap', 'https://cdn.shopify.com/s/files/1/0966/9931/8553/files/Untitled_design_984d5e95-6831-4cc4-9044-c2af4c34b439.png?v=1788394567&width=300',
      'Manual Fresh Water Pump Tap + 1m Food-Grade Hose Kit', 'Kiwi Self Contained，SKU KSC-FW-PUMP-1M',
      'https://www.kiwiselfcontained.co.nz/products/manual-pump-tap-1m-food-grade-hose-kit', 44.99, 1, '手压泵水龙头。下单前问卖家：能不能装 26 mm 厚的台面'),
     ('o-can', 'https://cdn.shopify.com/s/files/1/2528/9006/files/8009975.jpg?v=1753233852&width=300',
      'Jerry Can 25 Litre - Black Cap', 'RV Mega，SKU 8009975',
      'https://rvmega.co.nz/products/jerry-can-25-litre-black-cap', 39.95, 2, '水槽柜里的清水、灰水桶。今天网页价 $39.95（12/7 查是 $29.99，涨了）；运费估 $15'),
     ('', '', 'Push Button Lock LA5097', 'Jaycar，货号 LA5097',
      'https://www.jaycar.co.nz/search?q=LA5097', 11.90, 5, '按钮锁：水槽柜 1、中间柜门 2、抽屉 1、衣柜 1。价格是 12/6 查的，今天网站打不开没复核；运费估 $10')]
o.append('<h2>3. 网购（点链接下单）</h2><table>' + H)
for k, iu, name, code, url, price, q, note in O: o.append(tr(img(k, iu) if k else '', name, code, url, price, q, note))
o.append('<tr class="sum"><td></td><td></td><td colspan="3">小计（含运费估 $40）</td><td class="n">约 $414</td></tr></table>')
o.append('<div class="en">Will this pump tap fit a 26 mm thick benchtop? What is the maximum benchtop thickness?</div>')
o.append(f'<h2>合计</h2><p>Bunnings 约 ${total_b:.0f} + Mitre 10 约 $133 + 网购约 $414 = 约 ${total_b+133+414:.0f}。坐垫还没定（等试坐 Farmlands 垫子），没算在内。</p></body></html>')
open(os.path.join(D, 'buy-list.html'), 'w', encoding='utf8').write('\n'.join(o))
print('bunnings', round(total, 2), 'with paint+cut', round(total_b, 2))

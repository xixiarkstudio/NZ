#!/usr/bin/env python3
"""Cut the three build drawings into single-view images with a title bar (for phone viewing)."""
import os
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
FONT = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = {
 'build-1-cabinets-cn.png': [('1-1-橱柜正面', (0,90,1260,1290), '图 1-1 橱柜正面（坐在床上往车头看）'), ('1-2-橱柜俯视', (1280,90,2790,800), '图 1-2 橱柜俯视（从上往下看）'),
                             ('1-3-水槽柜侧面', (90,1440,925,2530), '图 1-3 水槽柜侧面（从左门外看）'), ('1-4-冰箱侧面', (930,1440,1800,2530), '图 1-4 冰箱和右格侧面（从右门外看）'),
                             ('1-5-橱柜板件清单', (1820,1440,2790,2560), '图 1-5 橱柜、隔墙、冰箱 板件清单')],
 'build-2-bed-cn.png': [('2-1-床侧面晚上', (150,110,1500,1030), '图 2-1 床侧面：晚上放平'), ('2-2-床侧面白天', (1520,110,2600,1030), '图 2-2 床侧面：白天掀起'),
                        ('2-3-座位箱俯视', (150,1060,1300,1640), '图 2-3 座位段俯视（盖子拿掉）'), ('2-4-座位箱正面', (1300,1060,2400,1610), '图 2-4 座位段正面（从过道看）：箱子 + 马桶'),
                        ('2-5-床板件清单', (170,1650,1320,2040), '图 2-5 座位段和翻板 板件清单'), ('2-6-床说明', (1330,1650,2620,1930), '图 2-6 床的说明')],
 'build-3-overall-cn.png': [('3-1-整体俯视', (380,90,1690,1780), '图 3-1 整车俯视（从上往下看）'), ('3-2-整体侧面', (1700,250,3330,1180), '图 3-2 整车侧面（从右边看）'),
                            ('3-3-各部分一览', (1780,1220,3330,1520), '图 3-3 各部分一览表')],
     'build-4-sink-cn.png': [('4-1-水桶俯视', (30,120,1900,930), '图 4-1 水桶怎么放：俯视'), ('4-2-水桶正面', (30,1295,1900,2545), '图 4-2 水桶怎么放：正面剖开'), ('4-3-水桶清单', (30,2540,1900,2960), '图 4-3 四个桶放哪')],
     'build-6-cut-cn.png': [('6-1-裁板-18mm', (60,130,2440,860), '图 6-1 裁板：18 mm 两张'), ('6-2-裁板-12mm', (60,945,2440,1690), '图 6-2 裁板：12 mm 两张'), ('6-3-裁板-相思木', (60,1765,2440,2230), '图 6-3 裁板：相思木两块'), ('6-4-自己锯的', (60,2255,1400,2760), '图 6-4 自己要锯的地方')],
     'build-7-table-cn.png': [('7-1-折叠桌', (0,90,2300,1540), '图 7 矮折叠桌（余料做）')],
     'build-5-colors-cn.png': [('5-1-颜色方案A', (50,130,1070,1490), '图 5-1 颜色方案 A：薰衣草原木'), ('5-2-颜色方案B', (1090,130,2110,1490), '图 5-2 颜色方案 B：李子 + 南瓜'), ('5-3-颜色方案C', (50,1520,1070,2880), '图 5-3 颜色方案 C：黑 + 原木 + 金'), ('5-4-颜色方案D', (1090,1520,2110,2880), '图 5-4 颜色方案 D：奶油 + 紫边')],
}
os.makedirs(os.path.join(HERE, 'parts'), exist_ok=True)
for f, lst in JOBS.items():
    im = Image.open(os.path.join(HERE, f)).convert('RGB')
    for name, (a, b, c, d), ttl in lst:
        cr = im.crop((a * 2, b * 2, c * 2, d * 2))
        bar = 150
        out = Image.new('RGB', (cr.width, cr.height + bar), '#ffffff')
        dr = ImageDraw.Draw(out)
        dr.rectangle([0, 0, cr.width, bar], fill='#1f3b57')
        fnt = ImageFont.truetype(FONT, 84)
        while dr.textlength(ttl, font=fnt) > cr.width - 60:
            fnt = ImageFont.truetype(FONT, fnt.size - 6)
        dr.text((30, (bar - fnt.size) / 2 - 6), ttl, font=fnt, fill='#ffffff')
        out.paste(cr, (0, bar))
        out.save(os.path.join(HERE, 'parts', name + '.png'))
print('ok')

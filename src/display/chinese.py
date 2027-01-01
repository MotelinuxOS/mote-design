"""Mote Display SC outlines: original Mote Grid Han glyphs plus GB2312 coverage from Noto Sans SC.

Rebuild:
  curl -L -o /tmp/NotoSansSC.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf"
  python3 src/display/chinese.py --noto /tmp/NotoSansSC.ttf
  python3 src/display/web-subset.py --site ../mote-site
"""
import argparse
import copy
import os
from pathlib import Path
from math import hypot
from zipfile import ZipFile, ZIP_DEFLATED
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser()
parser.add_argument('--noto', default=os.environ.get('MOTE_NOTO_SANS_SC', ''),
                    help='Noto Sans SC variable or static TTF (SIL OFL 1.1)')
parser.add_argument('--weight', type=int, default=460, help='Noto Sans SC weight for extended glyphs')
args = parser.parse_args()
if not args.noto or not Path(args.noto).exists():
    raise SystemExit('Pass --noto /path/to/NotoSansSC[wght].ttf (SIL OFL 1.1); see README')

# Top-left origin. A space lifts the pen. Keep counters open at display sizes.
forms={
    '轻': '1262 401767 454f 1c6a 82e2b578 95e8 8aea babe 7efe',
    '量': '3034c4c030 32c2 16e6 383cccc838 3aca 787f 2ddd 1fef',
    '桌': '7074 72d2 2428d8d424 26d6 1beb 797f 6b3e1f 9bceef',
    '面': '12e2 8265 151eeee515 555e a5ae 58a8 5bab',
    '自': '8153 333ecec333 37c7 3aca',
    '由': '707e 151eeee515 19e9',
    '组': '401668 731b6a 1e6c 8e82d2de 86d6 8ada 7efe',
    '合': '7116 71e6 46b6 393ecec939',
    '工': '22d2 727e 1eee',
    '具': '3b31c1cb 34c4 37c7 39c9 1beb 5d2f adde',
    '开': '12e2 525b3e1f b2bf 18e8',
    '发': '2115 15e5 b1d3 71581e 58d8ac6e2f 689bceef',
    '进': '1133 16363c1e 3c6eee 54e4 58e8 717a5d b1bd',
    '度': '7183 1e23e3 46e6 6469c9c4 5bdb9e4f 6b9def',
    '常': '2234 7174 d2b4 1614e4e6 4649b9b646 2e2bdbde 797f',
    '见': '2a22d2da 75794d1e 999eeeec',
    '问': '131f 1122 52e2eece 565bbbb656',
    '题': '1116767111 1474 1878 484d 4b7b 2a1e 2c5eee 92e2 c2b5 9b95e5eb b8bb8d dbed',
    '设': '1234 16363e6b 768383c3c6f6 78e8bc6f 88acef',
    '计': '1234 16363e6b 67f7 a1af',
    '资': '1132 1463 7164 82e2d4 a38666 a3c5f6 2b28d8db 7a7c5e1f 9def',
    '源': '1133 1537 1e3a 4e62e2 b295 858adad585 88d8 babf9f 8c6e dcef',
    '中': '141aeae414 707f',
    '文': '7183 14e4 4479bcef b4885c1f',
    '字': '7183 1613e3e6 46b6787e5e 1aea',
    '体': '5117 343f 55f5 a1af a55b4c a5ec 7dcd',
    '下': '12e2 727f 86d9',
    '载': '1272 4145 15e5 9199bcdfef c1e3 2898 461a9a 575e 1d9c e77f',
    '系': '21d1 7136b5 a339c8 b6e9 797f5f 4b1e abde',
    '统': '401668 631b6a 1e6c b1c3 83e3 b388e8 d6f9 a98d6f c9cefe',
    '壁': '1812727515 3739797737 b1c2 92e2 9395 d3d5 85f5 b5b9 87e7 3bcb 797e 1eee',
    '纸': '401668 631b6a 1e6c 8e83e1 88e8 b2cbdfee 8eab 9dbf',
    '主': '6173 24d4 38c8 747e 1eee',
    '页': '12e2 8265 2c25d5dc 787b4e1f 9def',
    '一': '18e8',
    '二': '23d3 1ded',
    '三': '22d2 38c8 1eee',
    '人': '71764b1e 778abded',
    '大': '16e6 71764b1e 768abded',
    '小': '717e5e 461b a6eb',
    '上': '717e 76d6 1eee',
    '口': '222eded222',
    '日': '333ecec333 38c8',
    '月': '1f3b31d1debe 36d6 3ada',
    '山': '717d 252dddd5',
    '水': '717e5e 16664a1d 77d3 77bbee',
    '田': '222eded222 28d8 727e',
    '木': '15e5 717f 75591d 75a9ed',
    '白': '8153 333ecec333 38c8',
    '云': '32c2 17e7 772ddd a9ef',
    '天': '22d2 17e7 72784c1e 788bceee',
    '火': '2457 d4a7 71774c1e 778bceef',
    '，': '7b7d5f',
    '。': '6c6e9e9c6c',
    '、': '6b9e',
    '：': '7475 7a7b',
    '网': '1e12e2eece 347b 743b 84cb c48b',
    '好': '411a6d 1666 661e 82e2b6be9e 78e8',
    '你': '5117 343f 8175 73e3d6 a6ae8e 887c c8ed',
    '我': '1261 414e2e 16e6 1b7a 9198bbdfef b1d3 d78e',
    '爱': '12d1 2345 7385 d3b5 1816e6e8 48d8 564a1e 4aca8d4f 5a9def',
    '用': '1e3b31d1debe 36d6 3ada 818e',
    '生': '414417 34d4 28c8 717e 1eee',
    '本': '15e5 717f 75591d 75a9ed 4bcb',
    '平': '12e2 18e8 727f 3356 d3a6',
    '台': '8127d7 b4e8 393ecec939',
    '界': '2228d8d222 25d5 7278 681c 98ec 5a5c3f aaaf',
    '世': '15e5 323ded 717aaa a1aa',
    '安': '7182 1613e3e6 18e8 653bbcde b87d2f',
    '装': '1133 1644 4147 9196 73e3 76d6 18e8 7799 893c1c 5b5f8e 899bdf dbac',
    '新': '3142 1373 2436 6456 1777 474e3e 291d 597c 7e92e1 96e6 c6cf',
    '空': '7182 1613e3e6 5518 a5d8 39c9 797e 1eee',
    '间': '131f 1122 52e2eece 555baba555 58a8',
    '机': '1676 414e 461b 476a 6e8282c2cefefc',
    '光': '7177 2356 c396 17e7 574b1e 979eeeec',
    '星': '3237c7c232 35c5 493b1d 3ada 4cca 787e 1eee',
}
def glyph(ch,strokes):
    pen=TTGlyphPen(None)
    r=33 if len(strokes)>40 else 40 if len(strokes)>25 else 45
    if ch in "量壁":r=28
    def outline(points):
        pen.moveTo(points[0])
        for p in points[1:]:pen.lineTo(p)
        pen.closePath()
    for path in strokes.split():
        assert len(path)%2==0 and len(path)>=4,(ch,path)
        points=[(80+56*int(x,16),770-56*int(y,16)) for x,y in zip(path[::2],path[1::2])]
        for (x,y),(a,b) in zip(points,points[1:]):
            length=hypot(a-x,b-y)
            if not length:continue
            dx,dy=(a-x)*r/length,(b-y)*r/length
            outline([(x-dy,y+dx),(a-dy,b+dx),(a+dy,b-dx),(x+dy,y-dx)])
        for x,y in points:
            outline([(x+u*r,y+v*r) for u,v in [(-1,.6),(-.6,1),(.6,1),(1,.6),(1,-.6),(.6,-1),(-.6,-1),(-1,-.6)]])
    g=pen.glyph()
    g.flags[0]|=64
    return g
root = Path(__file__).resolve().parents[2]
font = TTFont(root / 'downloads/MoteDisplay-Regular.ttf')
font.recalcTimestamp = False
for ch, path in forms.items():
    name = 'uni%04X' % ord(ch)
    g = glyph(ch, path)
    font['glyf'][name] = g
    g.recalcBounds(font['glyf'])
    font['hmtx'][name] = (1000, g.xMin)
    for table in font['cmap'].tables:
        if table.isUnicode():
            table.cmap[ord(ch)] = name
for rec in font['name'].names:
    value = rec.toUnicode().replace('Mote Display', 'Mote Display SC').replace('MoteDisplay-', 'MoteDisplaySC-').replace('0.200', '0.400')
    rec.string = value.encode(rec.getEncoding())
font['name'].setName('Copyright 2026 Mote contributors. Extended Han glyphs derived from Noto Sans SC (Copyright 2014-2021 Adobe), SIL OFL 1.1.', 0, 3, 1, 1033)
font['name'].setName('SIL Open Font License 1.1; original Mote glyphs and Latin retain their notices. See MoteDisplaySC-NOTICE.txt.', 13, 3, 1, 1033)
font['head'].fontRevision = 0.4

# Extended simplified Chinese coverage: all of GB2312 (6763 Hanzi + symbols) plus
# common punctuation/arrows used by Mote sites. Glyphs come from Noto Sans SC at a
# weight matched to the original Mote grid strokes and are rescaled into the same
# 16 x 16 glyph box (x 80..920, y -70..770).
extra = set('·×—↓↗−–…　“”‘’「」『』《》〈〉【】（）→←↑')
gb2312 = set()
for hi in range(0xA1, 0xF8):
    for lo in range(0xA1, 0xFF):
        try:
            ch = bytes([hi, lo]).decode('gb2312')
        except UnicodeDecodeError:
            continue
        gb2312.add(ch)
target = sorted(ord(c) for c in (gb2312 | extra))
noto = TTFont(args.noto)
if 'fvar' in noto:
    noto = instantiateVariableFont(noto, {'wght': args.weight}, inplace=False)
ncmap = noto.getBestCmap()
existing = set(font.getBestCmap())
scale = 840 / 920
def transform(x, y):
    return round(500 + (x - 500) * scale), round(350 + (y - 380) * scale)
added = 0
missing = []
for cp in target:
    if cp in existing:
        continue
    glyph_name = ncmap.get(cp)
    if not glyph_name:
        missing.append(chr(cp))
        continue
    source = copy.deepcopy(noto['glyf'][glyph_name])
    if source.isComposite():
        missing.append('composite:' + chr(cp))
        continue
    if source.numberOfContours > 0:
        coords = source.coordinates
        for i, (x, y) in enumerate(coords):
            coords[i] = transform(x, y)
    name = 'mote%04X' % cp
    font['glyf'][name] = source
    font['hmtx'][name] = noto['hmtx'][glyph_name][:]
    for table in font['cmap'].tables:
        if table.isUnicode():
            table.cmap[cp] = name
    added += 1
if missing:
    raise SystemExit('Noto source is missing: ' + ''.join(missing))
font.setGlyphOrder(font['glyf'].glyphOrder)
font['maxp'].numGlyphs = len(font['glyf'].glyphOrder)
font['OS/2'].recalcUnicodeRanges(font)
font['OS/2'].usLastCharIndex = max(font.getBestCmap())
font['OS/2'].ulCodePageRange1 |= 1 << 18
out = Path(__file__).parent / 'MoteDisplaySC-Regular.ttf'
font.save(out)
cmap = TTFont(out).getBestCmap()
han = sum(1 for cp in cmap if 0x4E00 <= cp <= 0x9FFF)
print(f'{added} extended glyphs added; {len(cmap)} codepoints ({han} Hanzi) in {out.name}')

im = Image.new('RGB', (1100, 760), '#09090c')
d = ImageDraw.Draw(im)
specimen = [
    ('轻量桌面', 94, '#9a90ff', 12),
    ('自由组合   Mote Linux', 72, '#f6f5ef', 118),
    ('品牌、Fastfetch 与终端字符画', 47, '#fff', 235),
    ('桌面组件：启动器、设置中心、顶栏与控制中心', 42, '#fff', 307),
    ('图形安装向导与离线部署链路', 42, '#fff', 376),
    ('六边形 M 标识、品牌包、终端字符画与 Fastfetch 配置', 30, '#b8b6ce', 448),
    ('已有预览和打包脚本；离线镜像与执行器已有本地测试。', 30, '#b8b6ce', 498),
    ('一二三人大小上下口日月山水田木白云天火 你好世界 我爱中文', 36, '#b8b6ce', 570),
    ('MOTE DISPLAY SC   /   0.4   /   GB2312 + ASCII', 25, '#9a90ff', 655),
]
for text, size, color, y in specimen:
    d.text((38, y), text, font=ImageFont.truetype(str(out), size), fill=color)
im.save(out.with_name('specimen-sc.png'))

with ZipFile(out.with_name('MoteDisplaySC-0.4.zip'), 'w', ZIP_DEFLATED) as bundle:
    for source in [
        out,
        out.with_name('specimen-sc.png'),
        out.with_name('MoteDisplaySC-NOTICE.txt'),
        root / 'licenses/MoteDisplaySC-LICENSE-legacy.txt',
        root / 'licenses/MIT-legacy.txt',
        root / 'licenses/OFL-1.1.txt',
    ]:
        bundle.write(source, source.name)

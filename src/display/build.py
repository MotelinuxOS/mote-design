"""Mote Display: original polygon outlines on a 1000-unit em."""
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

# Each pair of digits is a grid point; the first digit is x, second is y.
data = {
'A':'00 06 17 57 66 60 50 53 13 10/14 54 56 16',
'B':'00 07 57 66 64 54 63 61 50/11 51 53 13/14 54 56 16',
'C':'10 01 06 17 67 66 16 11 61 60',
'D':'00 07 47 65 62 40/11 41 52 55 46 16',
'E':'00 07 67 66 16 14 54 53 13 11 61 60',
'F':'00 07 67 66 16 14 54 53 13 10',
'G':'10 01 06 17 67 66 16 11 51 53 33 34 64 60',
'H':'00 07 17 14 54 57 67 60 50 53 13 10',
'I':'00 01 11 16 06 07 37 36 26 21 31 30',
'J':'00 01 31 37 47 41 30',
'K':'00 07 17 14 47 67 33 60 40 13 10',
'L':'00 07 17 11 61 60',
'M':'00 07 17 44 77 87 80 70 75 42 15 10',
'N':'00 07 17 52 57 67 60 50 15 10',
'O':'10 01 06 17 57 66 61 50/11 51 56 16',
'P':'00 07 57 66 64 53 13 10/14 54 56 16',
'Q':'10 01 06 17 57 66 62 71 70 60 51 50/11 41 32 33 43 52 56 16',
'R':'00 07 57 66 64 53 43 60 50 33 13 10/14 54 56 16',
'S':'00 01 51 53 13 04 06 17 67 66 16 14 54 63 61 50',
'T':'36 06 07 77 76 46 40 30',
'U':'10 01 07 17 11 51 57 67 61 50',
'V':'20 02 07 17 12 21 31 42 47 57 52 30',
'W':'00 07 17 12 45 72 77 87 80 70 43 10',
'X':'00 23 24 07 17 34 57 67 44 43 60 50 33 10',
'Y':'20 23 05 07 17 15 24 34 45 47 57 55 33 30',
'Z':'00 01 46 06 07 67 66 21 61 60',
'0':'10 01 06 17 47 56 51 40/11 41 46 16',
'1':'00 01 11 16 05 06 17 27 21 31 30',
'2':'00 03 14 44 46 06 07 47 56 54 43 13 11 51 50',
'3':'00 01 41 43 13 14 44 46 06 07 47 56 54 53 51 40',
'4':'30 32 02 03 17 27 13 33 37 47 43 53 52 42 40',
'5':'00 01 41 43 03 07 57 56 16 14 44 53 51 40',
'6':'10 01 06 17 57 56 16 14 44 53 51 40/11 41 43 13',
'7':'10 36 06 07 57 56 20',
'8':'10 01 06 17 47 56 51 40/11 41 43 13/14 44 46 16',
'9':'00 01 41 43 13 04 06 17 47 56 51 40/14 44 46 16',
'o':'10 01 04 15 45 54 51 40/11 41 44 14',
't':'10 01 06 17 15 35 34 14 11 31 30',
'e':'10 01 04 15 45 54 52 12 11 51 50/13 43 44 14',
'i':'00 05 15 10/06 07 17 16',
'n':'00 05 45 54 50 40 44 14 10',
'u':'10 01 05 15 11 41 45 55 50',
'x':'00 12 13 05 15 23 35 45 33 32 40 30 22 10',
'.':'00 01 11 10','-':'03 04 44 43',':':'00 01 11 10/04 05 15 14',
'/':'00 37 47 10',' ':''
}
data.update({
'a':'10 01 02 13 43 44 04 05 45 54 50/11 41 42 12',
'b':'00 07 17 15 45 54 51 40/11 41 44 14',
'c':'10 01 04 15 55 54 14 11 51 50',
'd':'10 01 04 15 45 47 57 50/11 41 44 14',
'f':'00 06 17 37 36 16 15 35 34 14 10',
'g':'0B 0A 4A 40 10 01 04 15 55 5A 4B/11 41 44 14',
'h':'00 07 17 15 45 54 50 40 44 14 10',
'j':'0B 0A 1A 15 25 2A 1B/16 17 27 26',
'k':'00 07 17 13 35 55 23 50 30 12 10',
'l':'10 01 07 17 11 21 20',
'm':'00 05 65 74 70 60 64 44 40 30 34 14 10',
'p':'0B 05 45 54 51 40 10 1B/11 41 44 14',
'q':'10 01 04 15 55 5B 4B 40/11 41 44 14',
'r':'00 04 15 45 44 14 10',
's':'00 01 41 42 12 03 04 15 55 54 14 13 43 52 51 40',
'v':'20 02 05 15 12 21 31 42 45 55 52 30',
'w':'10 01 05 15 11 31 35 45 41 61 65 75 71 60',
'y':'0B 0A 4A 40 10 01 05 15 11 41 45 55 5A 4B',
'z':'00 01 34 04 05 55 54 21 51 50'
})
data.update({
'!':'00 01 11 10/02 07 17 12',
'"':'05 07 17 15/25 27 37 35',
'#':'10 12 02 03 13 14 04 05 15 17 27 25 45 47 57 55 65 64 54 53 63 62 52 50 40 42 22 20/23 43 44 24',
'$':'20 21 01 02 42 43 13 04 05 16 26 27 37 36 56 55 15 14 44 53 52 41 31 30',
'%':'00 57 67 10/04 07 27 24/60 40 43 63',
'&':'10 01 03 14 05 06 17 37 46 45 34 23 32 54 64 42 60 40 31 20/11 21 12/15 35 36 16',
"'":'05 07 17 15','(':'10 01 06 17 27 16 11 20',')':'00 11 16 07 17 26 21 10',
'*':'13 14 04 05 15 17 27 25 35 34 24 23',
'+':'22 23 03 04 24 26 36 34 54 53 33 32',
',':'0A 01 11 10',';':'0A 01 11 10/04 05 15 14',
'<':'02 03 35 45 13 12 40 30','=':'02 03 53 52/04 05 55 54','>':'00 32 33 05 15 43 42 10',
'?':'12 13 34 36 06 07 37 46 44 23 22/10 11 21 20',
'@':'10 01 06 17 67 76 72 22 25 55 53 63 66 16 11 61 60/33 43 44 34',
'[':'00 07 27 26 16 11 21 20',chr(92):'07 17 50 40',']':'00 01 11 16 06 07 27 20',
'^':'04 27 37 54 44 26 14','_':'0A 00 60 6A','`':'07 17 25 15',
'{':'10 13 04 15 17 37 36 26 25 14 23 21 31 30',
'|':'0A 08 18 1A','}':'00 01 11 13 24 15 16 06 07 27 25 34 23 20',
'~':'03 04 15 34 45 55 43 24 13'
})
assert set(data)==set(map(chr,range(32,127)))
glyphs,metrics,cmap={},{},{}
for ch,raw in [('.notdef',data['0']),*data.items()]:
    name='.notdef' if ch=='.notdef' else 'uni%04X'%ord(ch)
    if len(ch)==1: cmap[ord(ch)]=name
    pen=TTGlyphPen(None)
    width=0
    for contour in raw.split('/') if raw else []:
        pts=[(int(p[0])*90+40,(int(p[1]) if p[1].isdigit() else -1 if p[1]=="A" else -2)*100) for p in contour.split()]
        width=max(width,max(x for x,y in pts))
        pen.moveTo(pts[0])
        for pt in pts[1:]: pen.lineTo(pt)
        pen.closePath()
    glyphs[name]=pen.glyph()
    metrics[name]=(width+40,40) if raw else (300,0)
fb=FontBuilder(1000,isTTF=True)
fb.setupGlyphOrder(list(glyphs))
fb.setupCharacterMap(cmap)
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics(metrics)
fb.setupHorizontalHeader(ascent=820,descent=-220)
fb.setupNameTable(dict(familyName='Mote Display',styleName='Regular',uniqueFontIdentifier='Mote Display 0.200',fullName='Mote Display Regular',psName='MoteDisplay-Regular',version='Version 0.200'))
fb.setupOS2(sTypoAscender=820,sTypoDescender=-220,usWinAscent=820,usWinDescent=220,sCapHeight=700,sxHeight=500)
fb.setupPost()
fb.setupMaxp()
file='MoteDisplay-Regular.ttf'
fb.save(file)
assert set(TTFont(file).getBestCmap())==set(cmap)
im=Image.new('RGB',(1100,670),'#0a2535')
d=ImageDraw.Draw(im)
for text,size,y,color in [('Mote Linux',171,33,'#a4dfff'),('MOTE DISPLAY   /   02',46,230,'#70d6bc'),('ABCDEFGHIJKLMNOPQRSTUVWXYZ',56,315,'#eefaff'),('abcdefghijklmnopqrstuvwxyz',56,388,'#eefaff'),('0123456789   . - : /',50,480,'#eefaff'),(' '.join(c for c in sorted(data) if not c.isalnum()),30,580,'#70d6bc')]:
    font=ImageFont.truetype(file,size)
    assert font.getlength(text)<1010
    d.text((46,y),text,font=font,fill=color)
im.save('specimen.png')

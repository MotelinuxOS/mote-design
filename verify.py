import tarfile,struct,zipfile
from pathlib import Path
import sys
d=Path(sys.argv[1] if len(sys.argv)>1 else 'downloads')
for file in d.glob('*.zip'):
    with zipfile.ZipFile(file) as z:
        assert z.testzip() is None and 'LICENSE' in z.namelist()
with tarfile.open(d/'Mote-Crystal-Linux.tar.gz') as tar:
    total=0
    for m in tar:
        if '/cursors/' not in m.name: continue
        if m.issym():
            assert '/' not in m.linkname and tar.getmember('Mote-Crystal/cursors/'+m.linkname).isfile()
            continue
        b=tar.extractfile(m).read()
        magic,header,version,count=struct.unpack_from('<4sIII',b)
        assert (magic,header,version)==(b'Xcur',16,65536)
        sizes=set()
        for i in range(count):
            kind,n,pos=struct.unpack_from('<3I',b,16+12*i)
            h,k,s,v,w,height,x,y,ms=struct.unpack_from('<9I',b,pos)
            assert (h,k,s,v,w,height)==(36,0xfffd0002,n,1,n,n) and k==kind
            assert x<n and y<n and ms==(80 if count>6 else 0)
            assert pos+36+4*n*n<=len(b)
            sizes.add(n)
        assert sizes=={24,32,40,48,64,96}
        total+=count
    assert total==264
    print(total,'frames OK')
import plistlib, hashlib, io
from PIL import Image
from fontTools.ttLib import TTFont
from xml.etree import ElementTree
for row in (d/'SHA256SUMS').read_text().splitlines():
    digest,file=row.split()
    assert hashlib.sha256((d/file).read_bytes()).hexdigest()==digest
assert set(TTFont(d/'MoteDisplay-Regular.ttf').getBestCmap())==set(range(32,127))
cape=plistlib.loads((d/'Mote-Crystal.cape').read_bytes())['Cursors']
assert len(cape)==5
for cur in cape.values():
    assert len(cur['Representations'])==2
    for size,data in zip([32,64],cur['Representations']):
        with Image.open(io.BytesIO(data)) as im:
            assert im.size==(size,size*cur['FrameCount'])
            im.verify()
with zipfile.ZipFile(d/'Mote-Icons.zip') as z:
    assert len([n for n in z.namelist() if n.endswith('.svg')])==40
    for name in z.namelist():
        if name.endswith('.svg'): ElementTree.fromstring(z.read(name))
with zipfile.ZipFile(d/'Mote-Design.zip') as z:
    walls=[f for f in z.namelist() if f.endswith('.png')]
    assert len(walls)==6
    for f in walls:
        with Image.open(io.BytesIO(z.read(f))) as im:
            assert im.size==(3840,2160)
            im.verify()
    for f in d.iterdir():
        if f.suffix in ('.ttf','.cape','.gz') or f.name=='Mote-Icons.zip':
            assert z.read(f.name)==f.read_bytes()
print('Fonts, icons, wallpapers, Mousecape and checksums OK')

import tarfile,struct,zipfile
from pathlib import Path
for file in Path('downloads').glob('*.zip'):
    with zipfile.ZipFile(file) as z:
        assert z.testzip() is None and 'LICENSE' in z.namelist()
with tarfile.open('downloads/Mote-Crystal-Linux.tar.gz') as tar:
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
    assert total==192
    print(total,'frames OK')

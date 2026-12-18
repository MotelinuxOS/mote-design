"""Package local design files, without installing or publishing anything."""
from pathlib import Path
from PIL import Image
import hashlib, struct, subprocess, tarfile, zipfile
from tempfile import TemporaryDirectory

out = Path('downloads')
def words(*values):
    return struct.pack('<'+'I'*len(values),*values)

def encode(cfg):
    blocks, toc = [], []
    rows = cfg.read_text().splitlines()
    offset = 16+12*len(rows)
    kind = 0xfffd0002
    for row in rows:
        size,x,y,png,delay = row.split()
        n,x,y = map(int,(size,x,y))
        with Image.open(cfg.parent/png) as im:
            assert im.size==(n,n) and 0<=x<n and 0<=y<n
            pixels=im.convert('RGBa').tobytes('raw','BGRa')
        toc.append(words(kind,n,offset))
        blocks.append(words(36,kind,n,1,n,n,x,y,int(delay))+pixels)
        offset+=len(blocks[-1])
    return b'Xcur'+words(16,65536,len(rows))+b''.join(toc+blocks)

with TemporaryDirectory() as tmp:
    root=Path(tmp)
    subprocess.run(['node','src/cursor/build.mjs',tmp,'--frames-only'],check=True)
    theme=root/'Mote-Crystal'
    cursors=theme/'cursors'
    cursors.mkdir(parents=True)
    (theme/'index.theme').write_text('[Icon Theme]\nName=Mote Crystal\nInherits=Adwaita\n')
    (theme/'LICENSE').write_bytes(Path('LICENSE').read_bytes())
    for cfg in (root/'frames').glob('*.cfg'):
        (cursors/cfg.stem).write_bytes(encode(cfg))
    for group in ['default left_ptr arrow top_left_arrow','pointer hand2 hand1 pointing_hand','text xterm','wait watch','progress left_ptr_watch','crosshair cross tcross','ew-resize e-resize w-resize size_hor sb_h_double_arrow right_side left_side col-resize','ns-resize n-resize s-resize size_ver sb_v_double_arrow top_side bottom_side row-resize','nwse-resize nw-resize se-resize size_fdiag top_left_corner bottom_right_corner','nesw-resize ne-resize sw-resize size_bdiag top_right_corner bottom_left_corner']:
        key,*aliases=group.split()
        assert (cursors/key).exists()
        for name in aliases:
            (cursors/name).symlink_to(key)
    def public(info):
        info.uid=info.gid=info.mtime=0
        info.uname=info.gname=''
        return info
    with tarfile.open(out/'Mote-Crystal-Linux.tar.gz','w:gz') as tar:
        tar.add(theme,arcname=theme.name,filter=public)

def bundle(name,paths):
    with zipfile.ZipFile(out/name,'w',zipfile.ZIP_DEFLATED) as z:
        for path in [Path('LICENSE'),*paths]:
            z.write(path,path.name)
bundle('Mote-Icons.zip',sorted(Path('assets/icons').glob('*.svg')))
bundle('Mote-Design.zip',[Path('README.md'),*sorted(Path('assets/wallpapers').glob('*.png')),out/'Mote-Icons.zip',out/'Mote-Crystal-Linux.tar.gz',out/'Mote-Crystal.cape',out/'MoteDisplay-Regular.ttf'])
(out/'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in sorted(out.iterdir()) if p.suffix in {'.zip','.cape','.ttf','.gz'}))

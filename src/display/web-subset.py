"""Subset Mote Display SC for the website and sync the download bundle into mote-site/fonts.

Usage:
  python3 src/display/web-subset.py --site ../mote-site
"""
import argparse
import json
import shutil
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

parser = argparse.ArgumentParser()
parser.add_argument('--site', default=str(Path(__file__).resolve().parents[3] / 'mote-site'))
parser.add_argument('--font', default=str(Path(__file__).parent / 'MoteDisplaySC-Regular.ttf'))
args = parser.parse_args()
site = Path(args.site)
fonts = site / 'fonts'
fonts.mkdir(parents=True, exist_ok=True)
font_path = Path(args.font)

text = '\n'.join(
    p.read_text(encoding='utf-8', errors='ignore')
    for p in site.rglob('*')
    if p.is_file() and p.suffix in ('.html', '.json') and '.git' not in p.parts
)
covered = {ord(c) for c in text if ord(c) > 127} | set(range(32, 127))
options = subset.Options()
options.flavor = 'woff2'
options.layout_features = ['*']
options.name_IDs = ['*']
options.notdef_outline = True
font = subset.load_font(str(font_path), options)
subsetter = subset.Subsetter(options)
subsetter.populate(unicodes=covered)
subsetter.subset(font)
web = fonts / 'MoteDisplaySC-Web.woff2'
subset.save_font(font, str(web), options)

cmap = set(font.getBestCmap())
coverage = {
    'font': 'Mote Display SC 0.4',
    'source': font_path.name,
    'codepoints': sorted(cmap),
    'missing': ''.join(chr(cp) for cp in sorted(covered) if cp not in cmap and cp >= 128),
}
(fonts / 'MoteDisplaySC-Web.coverage.json').write_text(json.dumps(coverage, ensure_ascii=False) + '\n')
for source, name in [
    (font_path.parent / 'MoteDisplaySC-0.4.zip', 'MoteDisplaySC-0.4.zip'),
    (font_path.parent / 'MoteDisplaySC-NOTICE.txt', 'MoteDisplaySC-NOTICE.txt'),
    (font_path.parents[2] / 'licenses/MoteDisplaySC-LICENSE-legacy.txt', 'MoteDisplaySC-LICENSE-legacy.txt'),
    (font_path.parents[2] / 'licenses/MIT-legacy.txt', 'MIT-legacy.txt'),
    (font_path.parents[2] / 'licenses/OFL-1.1.txt', 'OFL-1.1.txt'),
]:
    shutil.copyfile(source, fonts / name)
print(f'web subset: {web.stat().st_size} bytes, {len(cmap)} codepoints, missing: {coverage["missing"] or "none"}')

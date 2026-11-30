import os, sys, random, glob
from PIL import Image, ImageDraw
out = sys.argv[1]; species = sys.argv[2].split(',')
os.makedirs(out, exist_ok=True)
rep = []
for sp in species:
    for src in ('data', 'data_gbif'):
        fs = sorted(glob.glob(f'/tmp/x/**/{src}/{sp}/*.jpg', recursive=True))
        if not fs:
            rep.append(f'{sp} {src}: 0'); continue
        sizes = []
        for f in fs[:200]:
            try: sizes.append(Image.open(f).size)
            except Exception: pass
        mx = sorted(max(s) for s in sizes)
        rep.append(f'{sp} {src}: {len(fs)} foto, uzun kenar medyan {mx[len(mx)//2] if mx else 0}')
        random.Random(1).shuffle(fs)
        th = 150; cols = 8; pick = fs[:40]
        sheet = Image.new('RGB', (cols * th, ((len(pick) + cols - 1) // cols) * th), 'white')
        for i, f in enumerate(pick):
            try:
                im = Image.open(f).convert('RGB'); im.thumbnail((th, th))
                sheet.paste(im, ((i % cols) * th, (i // cols) * th))
            except Exception: pass
        sheet.save(f'{out}/{sp}_{src}.jpg', quality=80)
open(f'{out}/rapor.txt', 'w').write('\n'.join(rep) + '\n')
print('\n'.join(rep))

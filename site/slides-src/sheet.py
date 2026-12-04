from PIL import Image
import glob, os, sys
os.makedirs('sheets', exist_ok=True)
for deck in sorted({os.path.basename(f)[:-7] for f in glob.glob('shots/*.png')}):
    fs = sorted(glob.glob(f'shots/{deck}-*.png'))
    for part in range(0, len(fs), 12):
        chunk = fs[part:part+12]; W, H = 640, 360; cols = 3
        rows = (len(chunk)+cols-1)//cols
        im = Image.new('RGB', (W*cols, H*rows), 'black')
        for k, f in enumerate(chunk):
            t = Image.open(f).resize((W, H)); im.paste(t, ((k%cols)*W, (k//cols)*H))
        im.save(f'sheets/{deck}-{part//12+1}.jpg', quality=80)
print(sorted(os.listdir('sheets')))

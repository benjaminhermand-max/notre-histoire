# Détoure les 2 séries de réactions (stickers) en petites images pour les écrans du jeu.
import sys
from PIL import Image
sys.path.insert(0, 'tools')
from detour import detour
K = ['tablette','roue','dessin','trophee','chut','boxe','casque','loupe','oups','surprise','bravo']
A = ['986623c0','2a2cbe92','50efcc05','4f231cb4','3fb872cd','61adc1be','1fdbc246','046d1f40','f2a34ba3','ae80e503','f24b1ccf']
B = ['bc349e28','122201ca','d151c763','6520acdf','f4ca160c','d6087e91','37fce0f2','3541f85e','a15fc2af','9b5e20f1','e9dc8294']
EXT = {'a': 'jpg', 'b': 'png'}
tiles = []
for who, ids in (('a', A), ('b', B)):
    for k, f in zip(K, ids):
        src = f'/mnt/user-data/uploads/{f}-image.{EXT[who]}'
        w = Image.open(src).width
        dst = f'assets/rx_{who}_{k}.webp'
        if who == 'a' and k == 'trophee' and __import__('os').path.exists(dst): continue  # nettoyé à la main (damier)
        detour(src, dst, 520, border=max(8, round(22 * w / 2048)))
        im = Image.open(dst); t = Image.new('RGBA', (230, 260), (30, 40, 80, 255)); im.thumbnail((220, 250)); t.alpha_composite(im, ((230 - im.width)//2, 5)); tiles.append(t)
detour('/mnt/user-data/uploads/1d615f39-image.png', 'assets/rx_b_salut.webp', 520, border=11)
sheet = Image.new('RGB', (230 * 11, 520))
for i, t in enumerate(tiles): sheet.paste(t.convert('RGB'), (230 * (i % 11), 260 * (i // 11)))
sheet.save('/tmp/rx_sheet.png'); print('ok')

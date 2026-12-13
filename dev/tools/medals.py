# Médaillons illustrés des grandes étapes : le lieu (ou Benita, Luna) dans un rond, fond doux à la couleur de l'étape.
import os
from PIL import Image, ImageDraw, ImageFilter
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(BASE, 'assets')
SRC = {'rencontre': 'd_lycee', 'motte': 'd_motte', 'verdun': 'd_verdun', 'mariageinde': 'd_mandap',
       'mariagefr': 'd_mairie', 'inde2020': 'd_maisoninde', 'cles': 'd_cles', 'benita': 'benita_nuage',
       'luna': 'luna_bebe', 'mottai': 'd_temple', 'fin': 'd_arche'}
COL = {'rencontre': '#ff6b8b', 'motte': '#ffb347', 'verdun': '#7fc8ff', 'mariageinde': '#ff4d5e', 'mariagefr': '#e8e3ff',
       'inde2020': '#ff9a3c', 'cles': '#ffd23f', 'benita': '#a9c8ff', 'luna': '#ff8fd8', 'mottai': '#5fdc7a', 'fin': '#ffd23f'}
FIT = {'benita': .86, 'luna': .84, 'verdun': .84, 'rencontre': .9, 'inde2020': .92, 'cles': .9, 'mariageinde': .88, 'mariagefr': .84, 'fin': .84, 'mottai': .84}
S, SS = 192, 4


def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def mix(a, b, t): return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def medal(k):
    c = rgb(COL[k])
    bg = Image.new('RGBA', (S, S))
    px = bg.load()
    inner, outer = mix((255, 255, 255), c, .14), mix((255, 255, 255), c, .5)
    for y in range(S):
        for x in range(S):
            d = min(1, ((x - S / 2 + 10) ** 2 + (y - S / 2 + 14) ** 2) ** .5 / (S * .62))
            px[x, y] = mix(inner, outer, d) + (255,)
    im = Image.open(os.path.join(A, SRC[k] + '.webp')).convert('RGBA')
    f = FIT.get(k, .8) * S
    sc = min(f / im.width, f / im.height)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    # petite ombre portée sous l'illustration
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    sh.putalpha(im.getchannel('A').point(lambda a: a * .28))
    sh = sh.filter(ImageFilter.GaussianBlur(4))
    ox, oy = (S - im.width) // 2, (S - im.height) // 2 + 4
    bg.alpha_composite(sh, (ox + 2, oy + 5))
    bg.alpha_composite(im, (ox, oy))
    m = Image.new('L', (S * SS, S * SS), 0)
    ImageDraw.Draw(m).ellipse((0, 0, S * SS - 1, S * SS - 1), fill=255)
    bg.putalpha(m.resize((S, S), Image.LANCZOS))
    bg.save(os.path.join(A, 'md_%s.webp' % k), 'WEBP', quality=86, method=6)
    return bg


if __name__ == '__main__':
    out = [medal(k) for k in SRC]
    sheet = Image.new('RGBA', (S * 6, S * 2), (20, 25, 51, 255))
    for i, m in enumerate(out):
        sheet.alpha_composite(m, ((i % 6) * S, (i // 6) * S))
    sheet.convert('RGB').save('/tmp/medals.png')
    print('ok', sum(os.path.getsize(os.path.join(A, 'md_%s.webp' % k)) for k in SRC) // 1024, 'Ko')

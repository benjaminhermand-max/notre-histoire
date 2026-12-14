# Détoure les 15 décors du plateau (images Flow sur fond blanc) -> assets/d_<nom>.webp
# Usage : python3 tools/decors.py   (sources dans src_img/decors/<nom>.png)
import os, sys, numpy as np, cv2
from PIL import Image
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, 'src_img', 'decors')
NAMES = ['lycee', 'hotel', 'motte', 'fournil', 'verdun', 'mandap', 'mairie', 'maisoninde',
         'cles', 'maternite', 'moutiers', 'temple', 'hopital', 'avion', 'arche']
# trous blancs à rendre transparents (le fond vu entre les piliers du mandap) : seuil de blanc, aire minimale
PUNCH = {'mandap': (240, 0.0002)}

def cut(name, maxside=440, border=22, dark=170):
    im = np.array(Image.open(os.path.join(SRC, name + '.png')).convert('RGB'))
    h, w, _ = im.shape
    m = (im.min(axis=2) < dark).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    inv = (1 - m).astype(np.uint8)
    n, lab = cv2.connectedComponents(inv, connectivity=4)
    outside = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    filled = ~np.isin(lab, list(outside))
    filled = (filled | (m > 0)).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(filled, connectivity=8)
    keep = np.zeros_like(filled)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] > 0.004 * h * w:
            keep[lab == i] = 1
    hole = np.zeros_like(keep)
    if name in PUNCH:
        thr, frac = PUNCH[name]
        white = ((im.min(axis=2) >= thr) & (keep > 0)).astype(np.uint8)
        white = cv2.morphologyEx(white, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
        n2, lab2, st2, _ = cv2.connectedComponentsWithStats(white, connectivity=4)
        for i in range(1, n2):
            if st2[i, cv2.CC_STAT_AREA] > frac * h * w:
                hole[lab2 == i] = 1
        hole = cv2.erode(hole, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * border + 1, 2 * border + 1))
    sticker = cv2.dilate(keep, k)
    sticker[hole > 0] = 0
    alpha = cv2.GaussianBlur(sticker.astype(np.float32) * 255, (5, 5), 0)
    rgb = im.copy()
    rgb[(sticker > 0) & (keep == 0)] = 255
    rgba = np.dstack([rgb, alpha.astype(np.uint8)])
    ys, xs = np.where(alpha > 8)
    out = Image.fromarray(rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 'RGBA')
    s = maxside / max(out.size)
    if s < 1:
        out = out.resize((round(out.width * s), round(out.height * s)), Image.LANCZOS)
    dst = os.path.join(BASE, 'assets', 'd_' + name + '.webp')
    out.save(dst, 'WEBP', quality=86, method=6)
    return out.size, os.path.getsize(dst)

if __name__ == '__main__':
    names = sys.argv[1:] or NAMES
    sheet = []
    for nm in names:
        size, b = cut(nm)
        print(nm, size, '%d Ko' % (b // 1024))
        sheet.append(Image.open(os.path.join(BASE, 'assets', 'd_' + nm + '.webp')))
    # planche de contrôle sur fond vert foncé
    cols = 5; cw, ch = 460, 460
    rows = (len(sheet) + cols - 1) // cols
    bg = Image.new('RGBA', (cols * cw, rows * ch), (40, 110, 60, 255))
    for i, im in enumerate(sheet):
        bg.alpha_composite(im, (i % cols * cw + (cw - im.width) // 2, i // cols * ch + (ch - im.height) // 2))
    bg.convert('RGB').save('/tmp/decors_sheet.png')

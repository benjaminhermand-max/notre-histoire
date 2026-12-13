# Détoure un sticker posé sur fond blanc en gardant sa bordure blanche : contour sombre + intérieur + bordure.
import sys, numpy as np, cv2
from PIL import Image
def detour(src, dst, maxh=900, border=22, dark=170):
    im = np.array(Image.open(src).convert('RGB'))
    h, w, _ = im.shape
    m = (im.min(axis=2) < dark).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    # remplit l'intérieur (tout ce qui n'est pas relié au bord de l'image)
    inv = (1 - m).astype(np.uint8)
    n, lab = cv2.connectedComponents(inv, connectivity=4)
    outside = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    filled = ~np.isin(lab, list(outside))
    filled = (filled | (m > 0)).astype(np.uint8)
    # on ne garde que les grosses pièces (pas les petites taches isolées)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(filled, connectivity=8)
    keep = np.zeros_like(filled)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] > 0.004 * h * w:
            keep[lab == i] = 1
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * border + 1, 2 * border + 1))
    sticker = cv2.dilate(keep, k)
    alpha = cv2.GaussianBlur(sticker.astype(np.float32) * 255, (5, 5), 0)
    rgb = im.copy()
    ring = (sticker > 0) & (keep == 0)
    rgb[ring] = 255  # bordure blanche nette
    rgba = np.dstack([rgb, alpha.astype(np.uint8)])
    ys, xs = np.where(alpha > 8)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    out = Image.fromarray(rgba[y0:y1, x0:x1], 'RGBA')
    if out.height > maxh:
        out = out.resize((round(out.width * maxh / out.height), maxh), Image.LANCZOS)
    out.save(dst, 'WEBP', quality=86, method=6)
    return out.size
if __name__ == '__main__':
    print(detour(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 900))

# Détoure les tenues, crée le portrait rond (tête) de chacune, et une planche de contrôle.
import sys, numpy as np
from PIL import Image
sys.path.insert(0, 'tools')
from detour import detour
SRC = {
 'a_lycee':'04080e0c','a_patiss':'be595b40','a_fournil':'cc54c97f','a_sari':'9a724ea3','a_mariee':'f9d31426',
 'a_voyage':'02b83c09','a_cles':'488009be','a_maman':'6482633d','a_puer':'ecdbaeb6','a_mottai':'830cf9d6',
 'b_base':'287e47c2','b_lycee':'2acaa30b','b_hotel':'ad9ae261','b_sherwani':'60afc105','b_costume':'2f375ae5','b_voyage':'c77f6f3c',
 'b_cles':'44070c0c','b_papa':'17aec5fa','b_prof':'ccd64abc','b_kurta':'2fc5509e','b_concours':'ce939f46',
}
tiles=[]
for k, f in SRC.items():
    src = f'/mnt/user-data/uploads/{f}-image.png'
    w = Image.open(src).width
    detour(src, f'assets/{k}_full.webp', 900, border=max(8, round(22 * w / 2048)))
    im = Image.open(f'assets/{k}_full.webp')
    a = np.array(im)[:, :, 3]
    H, W = a.shape
    S = int(0.46 * H)
    band = a[:S] > 128
    xs = np.where(band.any(axis=0))[0]
    cols = band.sum(axis=0)
    cx = int((cols * np.arange(W)).sum() / max(1, cols.sum()))
    x0 = max(0, min(W - S, cx - S // 2))
    head = im.crop((x0, 0, x0 + S, S)).resize((256, 256), Image.LANCZOS)
    head.save(f'assets/{k}_head.webp', 'WEBP', quality=88)
    t = Image.new('RGBA', (300, 560), (30, 40, 80, 255))
    f2 = im.copy(); f2.thumbnail((290, 290)); t.alpha_composite(f2, ((300 - f2.width)//2, 5))
    t.alpha_composite(head.resize((240, 240)), (30, 310))
    tiles.append(t)
sheet = Image.new('RGB', (300 * len(tiles), 560))
for i, t in enumerate(tiles): sheet.paste(t.convert('RGB'), (300 * i, 0))
sheet.save('/tmp/outfits_sheet.png')
print('ok')

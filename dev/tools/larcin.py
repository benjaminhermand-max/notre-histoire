# « Petit larcin » : le gant noir pique un macaron au lieu d'un canard.
import os, io, base64
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(BASE, 'assets')
im = Image.open(io.BytesIO(base64.b64decode(open(os.path.join(BASE, 'blobs', 'B64_13.txt')).read().strip()))).convert('RGBA')
a = np.array(im)
hsv = np.array(im.convert('RGB').convert('HSV')).astype(int)
H, S, V = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
duck = (a[:, :, 3] > 0) & (H >= 8) & (H <= 50) & (S > 70) & (V > 45)
duck = ndimage.binary_dilation(duck, iterations=2) & ~((S < 60) & (V < 90) & (a[:, :, 3] > 200) & ~ndimage.binary_erosion(duck, iterations=1))
ys, xs = np.nonzero(duck)
print('canard', xs.min(), xs.max(), ys.min(), ys.max())
g = a.copy()
g[duck, 3] = 0
lab, n = ndimage.label(g[:, :, 3] > 30)
sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
keep = 1 + int(np.argmax(sizes))
g[(lab != keep), 3] = 0
glove = Image.fromarray(g, 'RGBA')
mac = Image.open(os.path.join(A, 'macaron.webp')).convert('RGBA')
w = 150
mac = mac.resize((w, round(mac.height * w / mac.width)), Image.LANCZOS)
out = Image.new('RGBA', im.size, (0, 0, 0, 0))
sh = Image.new('RGBA', mac.size, (0, 0, 0, 0))
sh.putalpha(mac.getchannel('A').point(lambda v: v * .35))
sh = sh.filter(ImageFilter.GaussianBlur(5))
cx, cy = 92, 168
out.alpha_composite(sh, (cx - mac.width // 2 + 3, cy - mac.height // 2 + 7))
out.alpha_composite(mac.rotate(-12, resample=Image.BICUBIC, expand=False), (cx - mac.width // 2, cy - mac.height // 2))
out.alpha_composite(glove)
out.save(os.path.join(A, 'it_larcin.webp'), 'WEBP', quality=88, method=6)
big = out.resize((512, 512), Image.LANCZOS)
bg = Image.new('RGBA', big.size, (40, 160, 70, 255))
bg.alpha_composite(big)
bg.convert('RGB').save('/tmp/larcin.png')
print('ok')

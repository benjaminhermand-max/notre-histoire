# Logo de l'application : un cœur façon sticker (contour bleu nuit, bordure blanche) sur fond rose.
# Écrit dist/icones/icon{192,512,1024}.png et assets/heart_icon.webp (favicon).
import os, math, cairocffi as cairo
from PIL import Image
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 1024

def heart(ctx, cx, cy, w):
    # cœur dessiné en deux courbes de Bézier, largeur w, centré en (cx, cy)
    h = w * 0.92
    top = cy - h * 0.42
    ctx.move_to(cx, top + h * 0.20)
    ctx.curve_to(cx - w * 0.08, top - h * 0.06, cx - w * 0.52, top - h * 0.08, cx - w * 0.50, top + h * 0.30)
    ctx.curve_to(cx - w * 0.49, top + h * 0.58, cx - w * 0.18, top + h * 0.78, cx, top + h * 0.98)
    ctx.curve_to(cx + w * 0.18, top + h * 0.78, cx + w * 0.49, top + h * 0.58, cx + w * 0.50, top + h * 0.30)
    ctx.curve_to(cx + w * 0.52, top - h * 0.08, cx + w * 0.08, top - h * 0.06, cx, top + h * 0.20)
    ctx.close_path()

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
c = cairo.Context(surf)
# fond : dégradé rose -> corail, plein cadre (icône « maskable »)
g = cairo.LinearGradient(0, 0, S, S)
g.add_color_stop_rgb(0, 1.0, 0.72, 0.82)
g.add_color_stop_rgb(1, 1.0, 0.45, 0.58)
c.set_source(g); c.paint()
# petits cœurs et étincelles en fond
c.set_source_rgba(1, 1, 1, 0.28)
for (x, y, w) in [(190, 210, 120), (850, 230, 90), (170, 820, 80), (860, 840, 130)]:
    heart(c, x, y, w); c.fill()
c.set_source_rgba(1, 1, 1, 0.75)
for (x, y, r) in [(300, 140, 10), (760, 120, 8), (120, 520, 9), (920, 560, 11), (520, 930, 8)]:
    c.arc(x, y, r, 0, 2 * math.pi); c.fill()
cx, cy, w = 512, 545, 560
# ombre
c.save(); c.translate(0, 26); heart(c, cx, cy, w); c.set_source_rgba(0.35, 0.05, 0.15, 0.30)
c.set_line_width(80); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.fill(); c.restore()
# bordure blanche du sticker
heart(c, cx, cy, w); c.set_source_rgb(1, 1, 1); c.set_line_width(84); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
# cœur rouge avec dégradé
heart(c, cx, cy, w)
rg = cairo.RadialGradient(cx - 120, cy - 150, 40, cx, cy, 380)
rg.add_color_stop_rgb(0, 1.0, 0.42, 0.50)
rg.add_color_stop_rgb(1, 0.86, 0.10, 0.24)
c.set_source(rg); c.fill_preserve()
# contour bleu nuit épais
c.set_source_rgb(0.12, 0.13, 0.28); c.set_line_width(30); c.stroke()
# reflet brillant
c.save(); c.translate(cx - 150, cy - 140); c.rotate(-0.6); c.scale(1, 0.55)
c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
c.arc(cx - 215, cy - 40, 18, 0, 2 * math.pi); c.fill()
os.makedirs(os.path.join(BASE, 'dist', 'icones'), exist_ok=True)
tmp = '/tmp/heart1024.png'; surf.write_to_png(tmp)
im = Image.open(tmp).convert('RGB')
for n in (1024, 512, 192):
    im.resize((n, n), Image.LANCZOS).save(os.path.join(BASE, 'dist', 'icones', f'icon{n}.png'))
im.resize((128, 128), Image.LANCZOS).save(os.path.join(BASE, 'assets', 'heart_icon.webp'), 'WEBP', quality=90)
print('icônes ok')

# Roue de la fortune : on remplace les canards du cadre et du moyeu par des cœurs.
import os, io, math, base64
import numpy as np
import cairocffi as cairo
from PIL import Image
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(BASE, 'blobs')
A = os.path.join(BASE, 'assets')


def blob(n): return Image.open(io.BytesIO(base64.b64decode(open(os.path.join(B, 'B64_%d.txt' % n)).read().strip()))).convert('RGBA')


def to_surface(im):
    a = np.array(im, dtype=np.uint8)
    rgb = a[:, :, :3].astype(np.uint16) * a[:, :, 3:4] // 255  # prémultiplié
    bgra = np.dstack([rgb[:, :, 2], rgb[:, :, 1], rgb[:, :, 0], a[:, :, 3]]).astype(np.uint8)
    h, w = a.shape[:2]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    buf = surf.get_data()
    st = surf.get_stride()
    arr = np.ndarray((h, st // 4, 4), dtype=np.uint8, buffer=buf)
    arr[:, :w, :] = bgra
    surf.mark_dirty()
    return surf


def to_image(surf):
    w, h, st = surf.get_width(), surf.get_height(), surf.get_stride()
    surf.flush()
    arr = np.ndarray((h, st // 4, 4), dtype=np.uint8, buffer=surf.get_data())[:, :w, :].copy()
    al = arr[:, :, 3:4].astype(np.uint16)
    rgb = np.where(al > 0, arr[:, :, :3].astype(np.uint16) * 255 // np.maximum(al, 1), 0)
    out = np.dstack([rgb[:, :, 2], rgb[:, :, 1], rgb[:, :, 0], arr[:, :, 3]]).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


def heart_path(c, cx, cy, w):
    s = w / 2
    c.move_to(cx, cy + s * .92)
    c.curve_to(cx - s * .55, cy + s * .5, cx - s * 1.02, cy + s * .05, cx - s * .98, cy - s * .38)
    c.curve_to(cx - s * .94, cy - s * .82, cx - s * .38, cy - s * .98, cx, cy - s * .55)
    c.curve_to(cx + s * .38, cy - s * .98, cx + s * .94, cy - s * .82, cx + s * .98, cy - s * .38)
    c.curve_to(cx + s * 1.02, cy + s * .05, cx + s * .55, cy + s * .5, cx, cy + s * .92)
    c.close_path()


def heart(c, cx, cy, w, top=(1, .42, .55), bot=(.80, .07, .28), line=(.33, .05, .16), rot=0):
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    s = w / 2
    # ombre
    heart_path(c, w * .03, w * .06, w)
    c.set_source_rgba(0, 0, 0, .28)
    c.fill()
    heart_path(c, 0, 0, w)
    g = cairo.LinearGradient(0, -s, 0, s)
    g.add_color_stop_rgb(0, *top)
    g.add_color_stop_rgb(1, *bot)
    c.set_source(g)
    c.fill_preserve()
    c.set_line_width(max(1.5, w * .075))
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgb(*line)
    c.stroke()
    # reflets
    c.save()
    c.translate(-s * .45, -s * .42)
    c.rotate(-.6)
    c.scale(1, .55)
    c.arc(0, 0, s * .28, 0, 2 * math.pi)
    c.restore()
    c.set_source_rgba(1, 1, 1, .78)
    c.fill()
    c.arc(-s * .74, -s * .06, s * .065, 0, 2 * math.pi)
    c.set_source_rgba(1, 1, 1, .7)
    c.fill()
    c.restore()


def frame():
    im = blob(103)
    a = np.array(im)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    r = np.hypot(xx - 320, yy - 320)
    a[r > 283, 3] = 0                      # tout ce qui dépasse du cercle (les canards)
    top = (yy < 66) & (r > 262)            # les restes de canards posés sur le bord
    hsv = np.array(Image.fromarray(a[:, :, :3]).convert('HSV')).astype(int)
    duck = top & (hsv[:, :, 0] > 20) & (hsv[:, :, 0] < 45) & (hsv[:, :, 1] > 120) & (hsv[:, :, 2] > 150)
    a[duck, 3] = 0
    im = Image.fromarray(a, 'RGBA')
    surf = to_surface(im)
    c = cairo.Context(surf)
    for x, w, rot in [(228, 24, -.42), (250, 28, -.32), (274, 32, -.2), (366, 32, .2), (390, 28, .32), (412, 24, .42)]:
        y = 320 - math.sqrt(283 ** 2 - (x - 320) ** 2) - w * .02
        heart(c, x, y, w, rot=rot)
    heart(c, 320, 30, 64)
    return to_image(surf)


def hub():
    im = blob(104)
    surf = to_surface(im)
    c = cairo.Context(surf)
    cx, cy = 150, 150
    # anneau doré
    c.arc(cx, cy, 107, 0, 2 * math.pi)
    g = cairo.LinearGradient(0, cy - 107, 0, cy + 107)
    g.add_color_stop_rgb(0, 1, .9, .55)
    g.add_color_stop_rgb(.5, .93, .68, .22)
    g.add_color_stop_rgb(1, .72, .43, .1)
    c.set_source(g)
    c.fill()
    c.arc(cx, cy, 107, 0, 2 * math.pi)
    c.set_line_width(3)
    c.set_source_rgb(.36, .17, .04)
    c.stroke()
    # disque rose
    c.arc(cx, cy, 97, 0, 2 * math.pi)
    rg = cairo.RadialGradient(cx - 22, cy - 30, 8, cx, cy, 97)
    rg.add_color_stop_rgb(0, 1, .72, .82)
    rg.add_color_stop_rgb(.6, .95, .33, .52)
    rg.add_color_stop_rgb(1, .62, .08, .27)
    c.set_source(rg)
    c.fill_preserve()
    c.set_line_width(3)
    c.set_source_rgb(.36, .17, .04)
    c.stroke()
    # petits cœurs en couronne
    for i in range(10):
        t = i * 2 * math.pi / 10 - math.pi / 2
        c.save()
        c.push_group()
        heart(c, cx + 78 * math.cos(t), cy + 78 * math.sin(t), 20, top=(1, .9, .94), bot=(1, .74, .84), line=(.6, .14, .32), rot=t + math.pi / 2)
        c.pop_group_to_source()
        c.paint_with_alpha(.85)
        c.restore()
    heart(c, cx, cy + 2, 104)
    return to_image(surf)


if __name__ == '__main__':
    f, h = frame(), hub()
    f.save(os.path.join(A, 'wh_frame.webp'), 'WEBP', quality=88, method=6)
    h.save(os.path.join(A, 'wh_hub.webp'), 'WEBP', quality=90, method=6)
    sheet = Image.new('RGBA', (980, 660), (30, 36, 70, 255))
    sheet.alpha_composite(f, (10, 10))
    sheet.alpha_composite(h, (670, 10))
    # aperçu monté : moyeu au centre du cadre
    sheet.convert('RGB').save('/tmp/wheel_new.png')
    print('ok', os.path.getsize(os.path.join(A, 'wh_frame.webp')) // 1024, os.path.getsize(os.path.join(A, 'wh_hub.webp')) // 1024, 'Ko')

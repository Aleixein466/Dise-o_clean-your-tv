"""Five original cherry-blossom night scenes drawn from code (fixed seeds), 1280x720 JPEG. CC0.

Run from the repo root: tools/venv/Scripts/python diseno/fondos/make_wallpapers.py  (Windows; en Mac/Linux tools/venv/bin/python)
"""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1280, 720
OUT = Path(__file__).resolve().parent / 'wallpapers'
PINKS = [(255, 183, 197), (250, 160, 185), (255, 210, 220), (235, 130, 165), (255, 225, 235)]


def gradient(stops):
    ys = np.linspace(0, 1, H)
    chans = [np.interp(ys, [p for p, _ in stops], [c[i] for _, c in stops]) for i in range(3)]
    return np.repeat(np.stack(chans, -1)[:, None, :], W, 1).astype(np.float32)


def new(mode='RGB'):
    img = Image.new(mode, (W, H))
    return img, ImageDraw.Draw(img)


def paint(base, mask, color, alpha=1.0, blur=0):
    if blur:
        mask = mask.filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(mask, np.float32)[..., None] / 255 * alpha
    base *= 1 - a
    base += a * np.array(color, np.float32)


def add(base, img, strength=1.0, blur=0):
    if blur:
        img = img.filter(ImageFilter.GaussianBlur(blur))
    base += np.asarray(img, np.float32) * strength


def mix(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def tree(r, x, y, length, angle, width, depth, trunk_mask, tips):
    """Recursive branches drawn into an L mask; blossom spots collected at the ends."""
    d = ImageDraw.Draw(trunk_mask)
    x2 = x + length * math.cos(angle)
    y2 = y - length * math.sin(angle)
    d.line((x, y, x2, y2), fill=255, width=max(1, round(width)))
    if depth == 0 or length < 6:
        tips.append((x2, y2))
        return
    if depth <= 3:
        tips.append((x2, y2))
    for _ in range(2 if r.random() < .7 else 3):
        tree(r, x2, y2, length * r.uniform(.62, .8), angle + r.uniform(-.65, .65), width * .68, depth - 1, trunk_mask, tips)


def blossoms(r, tips, spread, count, scale=1.0, tint=0.0, dark=(0, 0, 0)):
    """Clusters of small petals around branch tips; returns an RGB layer and its L coverage."""
    img, d = new()
    mask, m = new('L')
    for tx, ty in tips:
        for _ in range(count):
            px, py = tx + r.gauss(0, spread), ty + r.gauss(0, spread * .8)
            rad = r.uniform(1.5, 4.2) * scale
            c = mix(r.choice(PINKS), dark, tint * r.uniform(.6, 1))
            d.ellipse((px - rad, py - rad, px + rad, py + rad), fill=c)
            m.ellipse((px - rad, py - rad, px + rad, py + rad), fill=255)
    return img, mask


def petals(base, r, n, color, alpha, area=(0, 0, W, H)):
    """Loose petals in the air: small tilted ellipses."""
    mask, m = new('L')
    for _ in range(n):
        x, y = r.uniform(area[0], area[2]), r.uniform(area[1], area[3])
        a, b = r.uniform(2, 5), r.uniform(1, 2.5)
        m.ellipse((x - a, y - b, x + a, y + b), fill=r.randint(120, 255))
    paint(base, mask, color, alpha)


def moon(base, x, y, rad, color, glow):
    img, d = new()
    d.ellipse((x - rad, y - rad, x + rad, y + rad), fill=color)
    add(base, img, 1)
    add(base, img, glow, rad * .8)
    add(base, img, glow * .5, rad * 2.5)


def place_tree(base, r, x, y, length, angle, width, depth, bark, spread=16, count=26, scale=1.0, tint=0.0, glow=.35):
    trunk, _ = new('L')
    tips = []
    tree(r, x, y, length, angle, width, depth, trunk, tips)
    paint(base, trunk, bark)
    img, mask = blossoms(r, tips, spread, count, scale, tint)
    add(base, img, glow, 10)
    paint(base, mask, (0, 0, 0), 1)
    add(base, img, 1)


def vignette(base, s=.5):
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    rr = ((xs - W / 2) / (W / 2)) ** 2 + ((ys - H / 2) / (H / 2)) ** 2
    base *= (1 - s * np.clip(rr / 2, 0, 1))[..., None]


def save(base, name, seed):
    vignette(base)
    base += np.random.default_rng(seed).random((H, W, 1)).astype(np.float32) * 3 - 1.5
    Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).save(OUT / name, quality=86, optimize=True, progressive=True)
    print(name, (OUT / name).stat().st_size // 1024, 'KB')


def moonlit_tree(r):
    b = gradient([(0, (8, 10, 28)), (.6, (22, 20, 48)), (1, (10, 8, 18))])
    moon(b, 980, 170, 58, (235, 232, 220), .45)
    hill, h = new('L')
    h.ellipse((-300, 600, 1700, 1300), fill=255)
    paint(b, hill, (10, 8, 16))
    place_tree(b, r, 330, 640, 150, math.pi / 2 + .12, 26, 8, (16, 10, 16), spread=18, count=30, tint=.35)
    petals(b, r, 160, (240, 170, 195), .55)
    return b


def dusk_mountain(r):
    b = gradient([(0, (24, 16, 42)), (.45, (90, 46, 78)), (.62, (170, 96, 96)), (.7, (60, 32, 52)), (1, (10, 7, 12))])
    far, f = new('L')
    f.polygon([(0, 470), (260, 400), (520, 250), (640, 230), (780, 300), (1000, 410), (1280, 450), (1280, H), (0, H)], fill=255)
    paint(b, far, (46, 30, 54))
    near, n = new('L')
    n.polygon([(0, 560), (300, 520), (700, 560), (1000, 520), (1280, 545), (1280, H), (0, H)], fill=255)
    paint(b, near, (14, 9, 16))
    # branches reaching in from the top corners
    place_tree(b, r, -40, 30, 170, -.15, 16, 6, (14, 9, 14), spread=16, count=24, tint=.2)
    place_tree(b, r, W + 40, 20, 160, math.pi + .12, 14, 6, (14, 9, 14), spread=16, count=24, tint=.2)
    petals(b, r, 120, (250, 190, 205), .5)
    return b


def pagoda_night(r):
    b = gradient([(0, (6, 8, 22)), (.55, (30, 18, 46)), (1, (8, 6, 12))])
    moon(b, 300, 150, 36, (240, 225, 210), .35)
    p, d = new('L')
    cx, base_y = 860, 600
    for k in range(5):  # stacked roofs of a generic five-storey pagoda
        w, y = 210 - k * 32, base_y - k * 70
        d.rectangle((cx - w * .32, y - 52, cx + w * .32, y), fill=255)
        d.polygon([(cx - w * .62, y - 44), (cx + w * .62, y - 44), (cx + w * .38, y - 70), (cx - w * .38, y - 70)], fill=255)
    d.line((cx, base_y - 350, cx, base_y - 430), fill=255, width=4)
    d.rectangle((0, base_y, W, H), fill=255)
    paint(b, p, (8, 6, 12))
    lights, l = new()
    for k in range(5):
        y = base_y - k * 70 - 26
        l.rectangle((cx - 10, y - 8, cx + 10, y + 8), fill=(255, 170, 90))
    for x in (640, 1080):  # stone lanterns
        l.ellipse((x - 7, 560 - 7, x + 7, 560 + 7), fill=(255, 160, 80))
    add(b, lights, .9)
    add(b, lights, .8, 12)
    place_tree(b, r, 180, 650, 140, math.pi / 2 - .1, 22, 8, (14, 9, 14), spread=17, count=26, tint=.3)
    petals(b, r, 140, (240, 170, 195), .5)
    return b


def lake_reflection(r):
    b = gradient([(0, (10, 12, 30)), (.5, (40, 30, 70)), (.56, (60, 40, 80)), (1, (6, 6, 14))])
    shore = 420
    for x in (120, 420, 760, 1100):
        place_tree(b, r, x + r.randint(-30, 30), shore, r.randint(70, 95), math.pi / 2 + r.uniform(-.15, .15), 12, 7,
                   (14, 10, 18), spread=12, count=18, scale=.85, tint=.35, glow=.3)
    land, l = new('L')
    l.rectangle((0, shore - 4, W, shore + 6), fill=255)
    paint(b, land, (10, 8, 14))
    top = np.clip(b[2 * shore - H:shore][::-1], 0, 255).astype(np.uint8)
    refl = Image.fromarray(top).filter(ImageFilter.GaussianBlur((6, 2))).resize((W, H - shore))
    fade = np.linspace(.6, .15, H - shore, dtype=np.float32)[:, None, None]
    b[shore:] = b[shore:] * .5 + np.asarray(refl, np.float32) * fade
    ripples, rd = new('L')
    for _ in range(90):
        y = r.uniform(shore + 10, H)
        x = r.uniform(0, W)
        rd.line((x, y, x + r.uniform(20, 90), y), fill=r.randint(30, 90))
    paint(b, ripples, (200, 170, 210), .25)
    petals(b, r, 90, (240, 170, 195), .45, (0, 0, W, shore))
    return b


def blossom_avenue(r):
    b = gradient([(0, (8, 10, 26)), (.5, (26, 24, 54)), (1, (8, 7, 14))])
    vx, vy = 640, 380
    road, d = new('L')
    d.polygon([(vx - 8, vy), (vx + 8, vy), (W * .78, H), (W * .22, H)], fill=255)
    paint(b, road, (22, 18, 30))
    lamps, l = new()
    for k in range(7, -1, -1):  # trees and lamps on both sides, far to near
        t = (k + 1) / 8
        s = 1 - t * .85
        for side in (-1, 1):
            x = vx + side * (60 + 520 * s)
            y = vy + 330 * s
            place_tree(b, r, x, y, 120 * s + 14, math.pi / 2 - side * .18, 10 * s + 2, 6, (14, 10, 18),
                       spread=22 * s + 4, count=int(24 * s + 8), scale=s + .3, tint=.3, glow=.25)
            lx = vx + side * (20 + 420 * s)
            ly = vy + 300 * s - 70 * s
            rad = 4 * s + 1.5
            l.ellipse((lx - rad, ly - rad, lx + rad, ly + rad), fill=(255, 205, 140))
    add(b, lamps, 1)
    add(b, lamps, .9, 10)
    petals(b, r, 150, (240, 175, 200), .5)
    return b


SCENES = [
    ('01-luna.jpg', moonlit_tree),
    ('02-atardecer.jpg', dusk_mountain),
    ('03-pagoda.jpg', pagoda_night),
    ('04-lago.jpg', lake_reflection),
    ('05-paseo.jpg', blossom_avenue),
]

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for seed, (name, scene) in enumerate(SCENES, 11):
        save(scene(random.Random(seed)), name, seed)

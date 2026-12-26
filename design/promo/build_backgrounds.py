"""Pixel-art backgrounds for the promo graphics (needs Pillow and the sibling ../pantrylist and ../spheres-native repos)."""
import os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
PROJECTS = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(PROJECTS, 'pantrylist', 'design'))
from build_icons import INK, R, Layer, compose, jar, rgb, wall_and_shelf

W, H, SHELF = 200, 130, 116  # 10px art pixels on 2000x1300
layers = []
for x, w, h, lid, ct in [(4, 14, 20, 'coral', 'honey'), (21, 17, 34, 'purple', 'pickle'), (41, 14, 24, 'amber', 'purple'),
                         (58, 16, 20, 'pickle', 'jam'), (126, 16, 22, 'purple', 'honey'), (145, 14, 27, 'coral', 'amber'),
                         (162, 17, 36, 'pickle', 'coral'), (182, 14, 22, 'purple', 'honey')]:
    l = Layer(W)
    jar(l, x, SHELF - h, w, h, lid=R[lid], content=R[ct], fill=.78, label='lines', labelH=6, bits=True)
    layers.append(l.outline(INK))
grid = compose(W, 0, wall_and_shelf(SHELF), layers)[:H]
im = Image.new('RGB', (W, H)); im.putdata([rgb(c) for row in grid for c in row])
im.save(HERE + '/raw/pantry-bg.png')

# Spheres: the app's radar rings, one per rhythm
ring = [('#eb78b0', 34), ('#ec7b4a', 50), ('#9d7ce7', 66), ('#5b9cf0', 82), ('#3fbf9f', 98), ('#f0a83c', 114)]
def tint(c, t): return tuple(round(255 - (255 - v) * t) for v in rgb(c))
im = Image.new('RGB', (W, H), tint('#9d7ce7', .10))
cx, cy = 100, 66
def level(x, y):
    d = ((x + .5 - cx) ** 2 + (y + .5 - cy) ** 2) ** .5
    return next((i for i, (_, r) in enumerate(ring) if d < r), len(ring))
for y in range(H):
    for x in range(W):
        i = level(x, y)
        if i < len(ring):
            edge = any(level(x + a, y + b) > i for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            im.putpixel((x, y), tint(ring[i][0], .75 if edge else .24))
im.save(HERE + '/raw/spheres-bg.png')

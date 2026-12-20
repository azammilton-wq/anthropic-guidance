"""MixCraft AI mascot: an original pixel cat. Builds the sprite from shapes, outlines it, paints the face,
then renders the profile picture and the wordmark versions. Run: python make_logo.py"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
G = 26                                    # sprite grid
ORANGE, INK, FUR, SHADE, PAPER = (255, 90, 0), (20, 20, 20), (250, 247, 240), (222, 214, 199), (242, 240, 234)
BLUSH = (255, 170, 130)

def sprite(closed=False):
    m = np.zeros((G, G), bool)
    yy, xx = np.mgrid[0:G, 0:G]
    # head: a wide rounded shape
    m |= ((xx - 12.5) / 9.3) ** 2 + ((yy - 13.4) / 7.4) ** 2 <= 1
    # no one-row nubs: a row is never wider than both its neighbours
    wid = m.sum(1).astype(int)
    for y in range(1, G - 1):
        cap = max(wid[y - 1], wid[y + 1])
        while m[y].sum() > cap:
            xs = np.where(m[y])[0]; m[y, xs[0]] = False
            if m[y].sum() > cap: m[y, xs[-1]] = False
    # ears: clean stair-step triangles (one pixel wider on each side every two rows)
    EARS = (6, 19)
    for ax_ in EARS:
        for y in range(3, 9):
            half = (y - 3) // 2 + (1 if y >= 4 else 0)
            m[y, ax_ - half: ax_ + half + 1] = True
    # shoulders / body peeking at the bottom
    if not closed: m |= (((xx - 12.5) / 7.6) ** 2 + ((yy - 25.0) / 4.6) ** 2 <= 1) & (yy >= 21)   # body only in the profile picture
    g = np.full((G, G), '.', object)
    g[m] = 'F'
    pad = np.pad(m, 1)
    nb = pad[:-2, 1:-1] | pad[2:, 1:-1] | pad[1:-1, :-2] | pad[1:-1, 2:]
    g[nb & ~m] = 'K'
    if not closed: g[G - 1][m[G - 1]] = 'F'       # body runs off the bottom edge in the profile picture
    # inner ears (orange), a smaller stair triangle
    for ax_ in EARS:
        for y, half in ((6, 0), (7, 1), (8, 2)):
            for x in range(ax_ - half, ax_ + half + 1):
                if g[y, x] == 'F': g[y, x] = 'O'
    # shade where the chin meets the body, and the body's sides
    for y in range(18, G):
        for x in range(G):
            if g[y, x] != 'F': continue
            head_edge = ((x - 12.5) / 9.6) ** 2 + ((y - 13.4) / 7.4) ** 2
            if 19 <= y <= 21 and head_edge > .72: g[y, x] = 'S'
            if y >= 22 and abs(x - 12.5) > 5.5: g[y, x] = 'S'
    # eyes: 2 wide x 3 tall, highlight top-left (open, confident)
    for ex in (8, 16):
        for dy in range(3):
            for dx in range(2): g[11 + dy, ex + dx] = 'K'
        g[11, ex] = 'W'
    # blush
    for bx in (6, 7, 18, 19): g[15, bx] = 'B'
    # nose (orange) and a happy "w" smile
    g[14, 12] = g[14, 13] = 'O'
    for x, y in ((10, 15), (12, 15), (13, 15), (15, 15), (11, 16), (14, 16)):
        g[y, x] = 'K'
    return g

PAL = {'K': INK, 'F': FUR, 'S': SHADE, 'O': ORANGE, 'W': (255, 255, 255), 'B': BLUSH}

def draw_sprite(img, g, x0, y0, p):
    d = ImageDraw.Draw(img)
    for r in range(G):
        for c in range(G):
            ch = g[r, c]
            if ch == '.': continue
            d.rectangle([x0 + c * p, y0 + r * p, x0 + (c + 1) * p - 1, y0 + (r + 1) * p - 1], fill=PAL[ch])

def bbox(g):
    ys, xs = np.where(g != '.'); return xs.min(), ys.min(), xs.max(), ys.max()

g = sprite()
x0b, y0b, x1b, y1b = bbox(g)
w, h = x1b - x0b + 1, y1b - y0b + 1

# 1) profile picture: 1080x1080 orange, cat centred inside the circle crop; body bleeds off the bottom
S = 1080; p = 36
img = Image.new('RGB', (S, S), ORANGE)
cx = (S - w * p) // 2 - x0b * p
cy = S - (y1b + 1) * p + p * 1             # body runs off the bottom edge
draw_sprite(img, g, cx, cy, p)
img.save(os.path.join(HERE, 'mixcraft-pfp-1080.png'))
img.resize((320, 320), Image.NEAREST).save(os.path.join(HERE, 'mixcraft-pfp-320.png'))
# circle preview (how Instagram shows it), at phone size
prev = img.resize((330, 330), Image.LANCZOS)
mask = Image.new('L', (330, 330), 0); ImageDraw.Draw(mask).ellipse([0, 0, 329, 329], fill=255)
circ = Image.new('RGB', (330, 330), (255, 255, 255)); circ.paste(prev, (0, 0), mask)
small = img.resize((110, 110), Image.LANCZOS); m2 = Image.new('L', (110, 110), 0); ImageDraw.Draw(m2).ellipse([0, 0, 109, 109], fill=255)
sheet = Image.new('RGB', (560, 360), (255, 255, 255)); sheet.paste(circ, (15, 15)); c2 = Image.new('RGB', (110, 110), (255, 255, 255)); c2.paste(small, (0, 0), m2); sheet.paste(c2, (400, 125))
sheet.save(os.path.join(HERE, 'preview-circle.png'))

# 2) wordmark: cat + "MixCraft AI", on paper and on orange
font_path = os.path.join(HERE, '..', 'reel-a1-backpack', 'fonts', 'Inter.ttf')
def wordmark(bg, fg, name):
    W_, H_ = 2000, 720; im = Image.new('RGB', (W_, H_), bg)
    pp = 22
    draw_sprite(im, g, 120 - x0b * pp, (H_ - h * pp) // 2 - y0b * pp, pp)
    f = ImageFont.truetype(font_path, 190); f.set_variation_by_axes([32, 800])
    f2 = ImageFont.truetype(font_path, 190); f2.set_variation_by_axes([32, 400])
    d = ImageDraw.Draw(im)
    tx = 120 + w * pp + 90
    d.text((tx, H_ // 2 - 20), 'MixCraft', font=f, fill=fg, anchor='ls')
    mw = d.textlength('MixCraft', font=f)
    d.text((tx + mw + 40, H_ // 2 - 20), 'AI', font=f2, fill=fg, anchor='ls')
    fs = ImageFont.truetype(font_path, 52); fs.set_variation_by_axes([32, 500])
    d.text((tx + 6, H_ // 2 + 80), 'Claude Code tips in 15 seconds', font=fs, fill=fg if bg != PAPER else (122, 119, 111), anchor='ls')
    im.save(os.path.join(HERE, name))
g = sprite(closed=True); x0b, y0b, x1b, y1b = bbox(g); w, h = x1b - x0b + 1, y1b - y0b + 1
wordmark(PAPER, INK, 'mixcraft-wordmark-paper.png')
wordmark(ORANGE, INK, 'mixcraft-wordmark-orange.png')

# 3) SVG of the sprite (crisp at any size)
rects = ''.join(f'<rect x="{c}" y="{r}" width="1.02" height="1.02" fill="#%02x%02x%02x"/>' % PAL[g[r, c]]
                for r in range(G) for c in range(G) if g[r, c] != '.')
open(os.path.join(HERE, 'mixcraft-cat-head.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0b - 1} {y0b - 1} {w + 2} {h + 2}" shape-rendering="crispEdges">{rects}</svg>')
print('sprite', w, 'x', h)

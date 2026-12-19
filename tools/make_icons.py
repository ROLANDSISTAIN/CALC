"""Génère les icônes Android (cible lime et corail sur indigo). Lancer : python3 tools/make_icons.py"""
import colorsys, os
from PIL import Image, ImageDraw

def hsl(h, s, l):
    r, g, b = colorsys.hls_to_rgb(h / 360, l / 100, s / 100)
    return (round(r * 255), round(g * 255), round(b * 255), 255)

BG = hsl(232, 62, 11)
LIME = hsl(74, 92, 58)
CORAL = hsl(9, 94, 70)
SS = 4  # suréchantillonnage

def motif(d, c, scale):
    """Cible : anneau, quatre repères, point central. c = centre, scale = taille (1 = rayon 130 sur 216)."""
    u = scale
    ring_r, ring_w = 96 * u, 22 * u
    o = ring_r + ring_w / 2
    d.ellipse([c - o, c - o, c + o, c + o], outline=LIME, width=max(1, round(ring_w)))
    t_in, t_out, t_w = 64 * u, 134 * u, 20 * u
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        x0, x1 = c + dx * t_in, c + dx * t_out
        y0, y1 = c + dy * t_in, c + dy * t_out
        d.rounded_rectangle([min(x0, x1) - t_w / 2 * (1 if dx == 0 else 0), min(y0, y1) - t_w / 2 * (1 if dy == 0 else 0),
                             max(x0, x1) + t_w / 2 * (1 if dx == 0 else 0), max(y0, y1) + t_w / 2 * (1 if dy == 0 else 0)],
                            radius=t_w / 2, fill=LIME)
    p = 30 * u
    d.ellipse([c - p, c - p, c + p, c + p], fill=CORAL)

def render(size, kind):
    big = size * SS
    img = Image.new('RGBA', (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = big / 2
    if kind == 'foreground':
        motif(d, c, big / 432)          # zone sûre : cercle central de 2/3
    else:
        if kind == 'round':
            d.ellipse([0, 0, big - 1, big - 1], fill=BG)
        else:
            d.rounded_rectangle([0, 0, big - 1, big - 1], radius=big * 0.22, fill=BG)
        motif(d, c, big / 432 * 1.18)
    return img.resize((size, size), Image.LANCZOS)

DENS = {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}
here = os.path.dirname(os.path.abspath(__file__))
for name, k in DENS.items():
    out = os.path.join(here, 'icons', name)
    os.makedirs(out, exist_ok=True)
    render(round(48 * k), 'legacy').save(os.path.join(out, 'ic_launcher.png'))
    render(round(48 * k), 'round').save(os.path.join(out, 'ic_launcher_round.png'))
    render(round(108 * k), 'foreground').save(os.path.join(out, 'ic_launcher_foreground.png'))
render(512, 'legacy').save(os.path.join(here, 'icons', 'preview.png'))

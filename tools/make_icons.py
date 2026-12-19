"""Génère les icônes Android (lettre C lime et point corail sur indigo). Lancer : python3 tools/make_icons.py"""
import colorsys, math, os
from PIL import Image, ImageDraw

def hsl(h, s, l):
    r, g, b = colorsys.hls_to_rgb(h / 360, l / 100, s / 100)
    return (round(r * 255), round(g * 255), round(b * 255), 255)

BG = hsl(232, 62, 11)
LIME = hsl(74, 92, 58)
CORAL = hsl(9, 94, 70)
SS = 4  # suréchantillonnage

def motif(d, c, u):
    """Lettre C épaisse (lime) avec un point corail dans l'ouverture. u = échelle (1 = rayon 117 sur 216)."""
    rc, w = 92 * u, 50 * u                  # rayon de la ligne médiane, épaisseur
    R = rc + w / 2
    d.arc([c - R, c - R, c + R, c + R], start=40, end=320, fill=LIME, width=max(1, round(w)))
    for ang in (40, 320):                   # bouts arrondis
        x = c + rc * math.cos(math.radians(ang))
        y = c + rc * math.sin(math.radians(ang))
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=LIME)
    pr, px = 24 * u, c + rc * 0.98          # point décimal
    d.ellipse([px - pr, c - pr, px + pr, c + pr], fill=CORAL)

def render(size, kind):
    big = size * SS
    img = Image.new('RGBA', (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = big / 2
    if kind == 'foreground':
        motif(d, c, big / 432 * 1.15)   # zone sûre : cercle central de 2/3
    else:
        if kind == 'round':
            d.ellipse([0, 0, big - 1, big - 1], fill=BG)
        else:
            d.rounded_rectangle([0, 0, big - 1, big - 1], radius=big * 0.22, fill=BG)
        motif(d, c, big / 432 * 1.3)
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

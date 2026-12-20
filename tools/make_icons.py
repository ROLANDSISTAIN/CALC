"""Génère les icônes Android : trois chandeliers avec une étincelle dans chaque corps.
Lancer : python3 tools/make_icons.py"""
import math, os
from PIL import Image, ImageDraw

BG = (15, 16, 48, 255)                 # #0F1030, comme le fond de l'application
LIME_TOP, LIME_BOT = (226, 255, 120), (190, 240, 40)
CORAL_TOP, CORAL_BOT = (255, 160, 140), (248, 110, 88)
SS = 3  # suréchantillonnage

def star(d, cx, cy, R, u, fill):
    """Étincelle à quatre branches, côtés creusés."""
    pts = []
    for i in range(0, 360, 3):
        t = math.radians(i)
        c, s = math.cos(t), math.sin(t)
        pts.append(((cx + R * math.copysign(abs(c) ** 2.8, c)) * u, (cy + R * math.copysign(abs(s) ** 2.8, s)) * u))
    d.polygon(pts, fill=fill)

def candle(d, x, wick, body, w, u, fill=255):
    d.rounded_rectangle([(x - 5.5) * u, wick[0] * u, (x + 5.5) * u, wick[1] * u], radius=5.5 * u, fill=fill)
    d.rounded_rectangle([(x - w) * u, body[0] * u, (x + w) * u, body[1] * u], radius=15 * u, fill=fill)

def gradient(size, top, bot, y0, y1):
    g = Image.new('RGBA', (size, size))
    gd = ImageDraw.Draw(g)
    for y in range(size):
        k = min(1, max(0, (y - y0) / max(1, (y1 - y0))))
        gd.line([(0, y), (size, y)], fill=tuple(round(top[i] + (bot[i] - top[i]) * k) for i in range(3)) + (255,))
    return g

def art(size, scale):
    """Dessin sur fond transparent. Unités : 144 = bord de la zone sûre d'une icône adaptative (108 dp)."""
    big = size * SS
    u = big / 288 * scale / 1.0 * 0.5 * 1.0       # 1 unité = u pixels
    u = big / 432 * scale
    c = big / 2
    def T(v): return c / u + v                    # décalage au centre, en unités
    lime = Image.new('L', (big, big), 0); coral = Image.new('L', (big, big), 0)
    dl, dc = ImageDraw.Draw(lime), ImageDraw.Draw(coral)
    # chandelier gauche (baisse), central (grande hausse), droit (hausse)
    candle(dc, T(-74), (T(-62), T(92)), (T(-22), T(58)), 27, u)
    candle(dl, T(0), (T(-128), T(128)), (T(-84), T(80)), 32, u)
    candle(dl, T(74), (T(-96), T(50)), (T(-58), T(26)), 27, u)
    # étincelles découpées dans les corps
    star(dc, T(-74), T(18), 17, u, 0)
    star(dl, T(0), T(-2), 27, u, 0)
    star(dl, T(74), T(-16), 17, u, 0)
    # petites étincelles décoratives
    star(dl, T(-100), T(-96), 13, u, 255)
    star(dl, T(104), T(88), 10, u, 255)
    out = Image.new('RGBA', (big, big), (0, 0, 0, 0))
    y0, y1 = c - 130 * u, c + 130 * u
    out.paste(gradient(big, LIME_TOP, LIME_BOT, y0, y1), (0, 0), lime)
    out.paste(gradient(big, CORAL_TOP, CORAL_BOT, y0, y1), (0, 0), coral)
    return out.resize((size, size), Image.LANCZOS)

def icon(size, kind):
    if kind == 'foreground':
        return art(size, 1.0)
    big = size * SS
    img = Image.new('RGBA', (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if kind == 'round':
        d.ellipse([0, 0, big - 1, big - 1], fill=BG)
    else:
        d.rounded_rectangle([0, 0, big - 1, big - 1], radius=big * 0.22, fill=BG)
    img = img.resize((size, size), Image.LANCZOS)
    a = art(size, 1.28 if kind == 'legacy' else 1.22)
    img.alpha_composite(a)
    return img

DENS = {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}
here = os.path.dirname(os.path.abspath(__file__))
for name, k in DENS.items():
    out = os.path.join(here, 'icons', name)
    os.makedirs(out, exist_ok=True)
    icon(round(48 * k), 'legacy').save(os.path.join(out, 'ic_launcher.png'))
    icon(round(48 * k), 'round').save(os.path.join(out, 'ic_launcher_round.png'))
    icon(round(108 * k), 'foreground').save(os.path.join(out, 'ic_launcher_foreground.png'))
icon(512, 'legacy').save(os.path.join(here, 'icons', 'preview.png'))
# contrôle : calque adaptatif posé sur le fond, avec un masque rond
chk = Image.new('RGBA', (432, 432), BG); chk.alpha_composite(icon(432, 'foreground'))
m = Image.new('L', (432, 432), 0); ImageDraw.Draw(m).ellipse([0, 0, 431, 431], fill=255)
chk.putalpha(m); chk.save(os.path.join(here, 'icons', 'preview_adaptive.png'))

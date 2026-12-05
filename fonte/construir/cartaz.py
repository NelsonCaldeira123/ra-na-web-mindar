#!/usr/bin/env python3
"""Cria o cartaz-alvo do REA: muitos pormenores de alto contraste e nada repetido (bom para o rastreio do MindAR).
Licença: CC BY-SA 4.0. Uso: python3 cartaz.py saida.png"""
import random, sys, math
from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 1400
rnd = random.Random(20261130)
im = Image.new("RGB", (W, H), (246, 242, 232))
d = ImageDraw.Draw(im)
PALETA = [(27, 38, 79), (199, 81, 52), (230, 178, 60), (38, 120, 110), (122, 60, 140), (20, 20, 24), (236, 106, 120)]
def fonte(t):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        try: return ImageFont.truetype(f, t)
        except OSError: pass
    return ImageFont.load_default()
# fundo: faixas irregulares, como uma trama
y = 0
while y < H:
    h = rnd.randint(14, 60)
    c = rnd.choice(PALETA)
    a = rnd.uniform(0.08, 0.22)
    cor = tuple(int(246 * (1 - a) + k * a) for k in c)
    d.rectangle([0, y, W, y + h], fill=cor)
    y += h
# formas soltas, de tamanhos e orientações diferentes
for _ in range(170):
    c = rnd.choice(PALETA)
    x, yy = rnd.randint(-40, W), rnd.randint(-40, H)
    s = rnd.randint(12, 120)
    t = rnd.random()
    if t < 0.3:
        d.ellipse([x, yy, x + s, yy + s * rnd.uniform(0.5, 1.5)], fill=c)
    elif t < 0.6:
        ang = rnd.uniform(0, math.pi)
        pts = [(x + s * math.cos(ang + k * 2.1), yy + s * math.sin(ang + k * 2.1)) for k in range(3)]
        d.polygon(pts, fill=c)
    elif t < 0.85:
        d.rectangle([x, yy, x + s, yy + rnd.randint(8, s)], fill=c, outline=(20, 20, 24), width=rnd.choice([0, 3, 5]))
    else:
        d.line([(x, yy), (x + rnd.randint(-200, 200), yy + rnd.randint(-200, 200))], fill=c, width=rnd.randint(3, 12))
# quadrado de texto, para dar contraste e identificar o cartaz
d.rectangle([70, 960, 930, 1330], fill=(20, 20, 24))
d.text((110, 1000), "REALIDADE", font=fonte(92), fill=(246, 242, 232))
d.text((110, 1100), "AUMENTADA", font=fonte(92), fill=(230, 178, 60))
d.text((110, 1205), "NA WEB  ·  MindAR", font=fonte(52), fill=(236, 106, 120))
d.rectangle([0, 0, W - 1, H - 1], outline=(20, 20, 24), width=12)
im.save(sys.argv[1])
print("cartaz", im.size)

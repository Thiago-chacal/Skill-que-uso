#!/usr/bin/env python3
"""Carrossel + capa em código (Pillow + colorthief BSD + segno BSD), sem IA paga.
Uso:
  venv/bin/python carrossel_capa.py carrossel saida/ "Título" "slide 2" "slide 3" [--base capa.jpg]
  venv/bin/python carrossel_capa.py paleta imagem.jpg
  venv/bin/python carrossel_capa.py qr "https://..." saida.png
Slides 1080x1350 (4:5 Instagram); paleta extraída da imagem-base quando houver."""
import argparse, os, textwrap
from PIL import Image, ImageDraw, ImageFont
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def paleta(img):
    from colorthief import ColorThief
    ct = ColorThief(img); return ct.get_color(quality=5), ct.get_palette(color_count=5, quality=5)

def slide(texto, n, total, fundo, destaque, caminho):
    im = Image.new("RGB", (1080, 1350), fundo); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1080, 26], fill=destaque); d.rectangle([0, 1324, 1080, 1350], fill=destaque)
    f = ImageFont.truetype(FONTE, 76 if n == 1 else 62)
    linhas = []
    for par in texto.split("\n"): linhas += textwrap.wrap(par, 16 if n == 1 else 22) or [""]
    alt = len(linhas) * (f.size + 18); y = (1350 - alt) // 2
    for ln in linhas:
        w = d.textlength(ln, font=f); d.text(((1080-w)/2, y), ln, font=f, fill=(255,255,255)); y += f.size + 18
    fp = ImageFont.truetype(FONTE, 40); d.text((880, 1240), f"{n}/{total}", font=fp, fill=destaque)
    if n < total: d.text((980, 1160), "›", font=ImageFont.truetype(FONTE, 90), fill=destaque)
    im.save(caminho, quality=92)

p = argparse.ArgumentParser(); p.add_argument("acao", choices=["carrossel","paleta","qr"])
p.add_argument("args", nargs="+"); p.add_argument("--base")
a = p.parse_args()
if a.acao == "paleta":
    dom, pal = paleta(a.args[0]); print("dominante:", dom); print("paleta:", pal)
elif a.acao == "qr":
    import segno; segno.make(a.args[0], error="m").save(a.args[1], scale=12, border=2)
    print("QR ->", a.args[1])
else:
    saida, textos = a.args[0], a.args[1:]; os.makedirs(saida, exist_ok=True)
    fundo, destaque = (18, 16, 38), (255, 190, 60)
    if a.base:
        dom, pal = paleta(a.base); fundo = tuple(max(0, int(c*0.45)) for c in dom); destaque = pal[1]
    for i, t in enumerate(textos, 1):
        slide(t, i, len(textos), fundo, destaque, os.path.join(saida, f"slide-{i:02d}.jpg"))
    print(f"{len(textos)} slides 1080x1350 -> {saida} (fundo {fundo}, destaque {destaque})")

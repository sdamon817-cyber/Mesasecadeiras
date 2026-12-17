#!/usr/bin/env python3
"""Gera slides 1080x1350 de carrossel. Uso: python3 ferramentas/montar_carrossel.py roteiro.json pasta_saida"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FR = "/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf"
if not os.path.exists(FR): FR = FB
W, H = 1080, 1350
AMARELO, VERDE, BRANCO = (255, 204, 41), (56, 224, 90), (255, 255, 255)

def fundo(foto):
    im = Image.open(foto).convert("RGB")
    r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1))
    x, y = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H))
    return ImageEnhance.Brightness(im).enhance(0.55)

def quebra(d, txt, font, maxw):
    linhas, atual = [], ""
    for p in txt.split():
        t = (atual + " " + p).strip()
        if atual and d.textlength(t, font=font) > maxw:
            linhas.append(atual); atual = p
        else:
            atual = t
    if atual: linhas.append(atual)
    return linhas

def caixa(im, blocos, y0=None):
    """blocos: lista de (texto, fonte, cor, espaço depois)"""
    d = ImageDraw.Draw(im)
    maxw = W - 200
    rend = []
    for txt, font, cor, gap in blocos:
        ls = quebra(d, txt, font, maxw)
        lh = font.size * 1.22
        rend.append((ls, font, cor, lh, gap))
    alt = sum(len(ls) * lh + gap for ls, f, c, lh, gap in rend)
    y = y0 if y0 is not None else (H - alt) / 2
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle((60, y - 50, W - 60, y + alt + 30), 36, fill=(20, 20, 20, 200))
    im.paste(ov, (0, 0), ov)
    d = ImageDraw.Draw(im)
    for ls, font, cor, lh, gap in rend:
        for l in ls:
            d.text((W / 2, y), l, font=font, fill=cor, anchor="ma"); y += lh
        y += gap

def rodape(im, n, total):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FB, 30)
    d.text((W - 70, H - 70), f"{n}/{total}", font=f, fill=BRANCO, anchor="rs")
    d.text((70, H - 70), "@lucrocommesas", font=f, fill=BRANCO, anchor="ls")
    if n < total:
        d.text((W / 2, H - 70), "arrasta pro lado >>", font=ImageFont.truetype(FB, 30), fill=AMARELO, anchor="ms")

def main():
    r = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    s = r["slides"]; total = len(s); arquivos = []
    for i, sl in enumerate(s, 1):
        im = fundo(sl["foto"])
        if sl["tipo"] == "capa":
            caixa(im, [(sl["selo"], ImageFont.truetype(FB, 40), AMARELO, 20),
                       (sl["titulo"], ImageFont.truetype(FB, 84), BRANCO, 24),
                       (sl["sub"], ImageFont.truetype(FB, 40), AMARELO, 0)])
        elif sl["tipo"] == "item":
            caixa(im, [(sl["num"], ImageFont.truetype(FB, 120), AMARELO, 10),
                       (sl["titulo"], ImageFont.truetype(FB, 70), BRANCO, 26),
                       (sl["texto"], ImageFont.truetype(FR, 44), BRANCO, 0)])
        else:
            caixa(im, [(sl["titulo"], ImageFont.truetype(FB, 72), VERDE, 28),
                       (sl["texto"], ImageFont.truetype(FB, 44), BRANCO, 20),
                       (sl.get("extra", ""), ImageFont.truetype(FR, 38), AMARELO, 0)])
        rodape(im, i, total)
        p = f"{out}/{i:02d}.jpg"; im.save(p, quality=92); arquivos.append(p)
    print("\n".join(arquivos))

if __name__ == "__main__":
    main()

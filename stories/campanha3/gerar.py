#!/usr/bin/env python3
"""Campanha 3 de Stories (3): o que vai junto com a mesa (tema campeão 'itens junto', 2.083 views)."""
import os, sys
H0 = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H0, "..", "campanha1"))
import gerar as g
from gerar_v2_lib import moldura
from PIL import Image, ImageDraw, ImageFilter
W, H, NEON, ESC, BR = g.W, g.H, g.NEON, g.ESC, g.BR
SUB = (215, 235, 220)
g.CAPA = os.path.join(H0, "..", "campanha1", "capa-pdf.png")

def s1():
    im = g.fundo("salao-festa-mesa-comprida-toalha-pink", 0.70); d = moldura(im, 1, 3)
    y = g.escreve(d, "DUAS PESSOAS ALUGAM OS MESMOS 10 JOGOS.", g.font(84), 480)
    y = g.escreve(d, "UMA FECHA UMA FESTA *MAIOR.*", g.font(92), y + 50)
    g.escreve(d, "A diferença não é o preço.", g.font(54, "Bold"), y + 70, SUB)
    g.rodape(d, "TOQUE PRA VER O QUE É  »"); return im

def s2():
    im = g.fundo("salao-decorado-azul-mesas-capas", 0.74); d = moldura(im, 2, 3)
    y = g.escreve(d, "É O QUE VAI *JUNTO* COM A MESA:", g.font(84), 380) + 60
    for t in ["Toalha", "Capa de cadeira", "Laço de cadeira", "Caminho de mesa", "Centro de mesa"]:
        g.pilula(d, t.upper(), W / 2, y + 40, g.font(48)); y += 125
    g.escreve(d, "O cliente já ia gastar com isso. Só não sabia que você tinha.", g.font(46, "Medium"), y + 40, SUB)
    g.rodape(d, "QUER COMEÇAR CERTO?  »"); return im

def s3():
    im = g.fundo("cadeiras-brancas-empilhadas-parede-branca", 0.78); d = moldura(im, 3, 3)
    g.escreve(d, "COMECE DO JEITO *CERTO*", g.font(80), 270)
    capa = Image.open(g.CAPA).convert("RGB"); cw = 300
    capa = capa.resize((cw, round(capa.height * cw / capa.width)), Image.LANCZOS)
    cx, cy = (W - cw) // 2, 470
    glow = Image.new("RGB", (cw + 80, capa.height + 80), NEON)
    m = Image.new("L", glow.size, 0); ImageDraw.Draw(m).rounded_rectangle((20, 20, glow.width - 20, glow.height - 20), 30, fill=110)
    im.paste(glow, (cx - 40, cy - 40), m.filter(ImageFilter.GaussianBlur(25))); im.paste(capa, (cx, cy)); d = ImageDraw.Draw(im)
    y = cy + capa.height + 60
    d.text((W / 2, y), "Método Mesa Alugada 2.0", font=g.font(50), fill=BR, anchor="mm"); y += 110
    d.text((W / 2, y), "R$ 9,90", font=g.font(150), fill=NEON, anchor="mm"); y += 120
    for t in ["O que comprar e quanto cobrar", "Onde achar os primeiros clientes", "Contrato e planilhas prontos", "Garantia de 7 dias"]:
        g.item(d, t, y, g.font(42, "Medium")); y += 68
    g.pilula(d, "TOQUE NO LINK", W / 2, y + 55, g.font(56), pad=(50, 28))
    return im

for i, fn in enumerate([s1, s2, s3], 1):
    fn().save(f"c3-story-{i}.jpg", quality=92)

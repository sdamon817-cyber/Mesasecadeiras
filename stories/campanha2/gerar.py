#!/usr/bin/env python3
"""Campanha 2 de Stories (3): o erro mais caro de quem começa."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "campanha1"))
import gerar as g
from gerar_v2_lib import moldura
from PIL import Image, ImageDraw, ImageFilter
W, H, NEON, ESC, BR = g.W, g.H, g.NEON, g.ESC, g.BR
SUB = (215, 235, 220)
g.CAPA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "campanha1", "capa-pdf.png")

def s1():
    im = g.fundo("estoque-cadeiras-empilhadas-deposito", 0.70); d = moldura(im, 1, 3)
    y = g.escreve(d, "O ERRO MAIS *CARO* DE QUEM COMEÇA A ALUGAR MESAS", g.font(96), 520)
    g.escreve(d, "Não é o preço da cadeira.", g.font(56, "Bold"), y + 70, SUB)
    g.rodape(d, "TOQUE PRA VER QUAL É  »"); return im

def s2():
    im = g.fundo("estoque-mesas-cadeiras-garagem", 0.76); d = moldura(im, 2, 3)
    y = g.escreve(d, "É COMPRAR ANTES DE *SABER:*", g.font(88), 400) + 70
    for t in ["Que festa mais tem no seu bairro", "Quanto cobram na sua região", "Onde você vai guardar", "Onde achar o primeiro cliente"]:
        d.rounded_rectangle((90, y, W - 90, y + 120), 30, fill=ESC, outline=NEON, width=4)
        d.text((W / 2, y + 60), t, font=g.font(46, "Bold"), fill=BR, anchor="mm"); y += 150
    g.escreve(d, "Quem descobre isso antes compra certo e não fica com cadeira parada.", g.font(44, "Medium"), y + 40, SUB)
    g.rodape(d, "TEM UM JEITO SIMPLES  »"); return im

def s3():
    im = g.fundo("cadeiras-brancas-empilhadas-parede-branca", 0.78); d = moldura(im, 3, 3)
    g.escreve(d, "DESCUBRA TUDO ISSO *ANTES* DE GASTAR", g.font(74), 280)
    capa = Image.open(g.CAPA).convert("RGB"); cw = 300
    capa = capa.resize((cw, round(capa.height * cw / capa.width)), Image.LANCZOS)
    cx, cy = (W - cw) // 2, 520
    glow = Image.new("RGB", (cw + 80, capa.height + 80), NEON)
    m = Image.new("L", glow.size, 0); ImageDraw.Draw(m).rounded_rectangle((20, 20, glow.width - 20, glow.height - 20), 30, fill=110)
    im.paste(glow, (cx - 40, cy - 40), m.filter(ImageFilter.GaussianBlur(25))); im.paste(capa, (cx, cy)); d = ImageDraw.Draw(im)
    y = cy + capa.height + 60
    d.text((W / 2, y), "Método Mesa Alugada 2.0", font=g.font(50), fill=BR, anchor="mm"); y += 110
    d.text((W / 2, y), "R$ 9,90", font=g.font(150), fill=NEON, anchor="mm"); y += 120
    for t in ["Plano de 7 dias", "Contrato e planilhas prontos", "Garantia de 7 dias"]:
        g.item(d, t, y, g.font(44, "Medium")); y += 72
    g.pilula(d, "TOQUE NO LINK", W / 2, y + 60, g.font(56), pad=(50, 28))
    return im

for i, fn in enumerate([s1, s2, s3], 1):
    fn().save(f"c2-story-{i}.jpg", quality=92)

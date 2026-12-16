#!/usr/bin/env python3
"""Campanha 1 enxuta: 4 Stories."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerar as g
from PIL import Image, ImageDraw, ImageFilter
W, H, NEON, ESC, BR = g.W, g.H, g.NEON, g.ESC, g.BR
SUB = (215, 235, 220)

def moldura(im, n, tot=4):
    d = ImageDraw.Draw(im)
    d.text((W/2, 150), "@lucrocommesas", font=g.font(34, "Medium"), fill=(200, 230, 205), anchor="mm")
    seg = (W - 160 - (tot-1)*12) / tot
    for i in range(tot):
        x0 = 80 + i*(seg+12)
        d.rounded_rectangle((x0, 200, x0+seg, 208), 4, fill=NEON if i < n else (60, 90, 66))
    return d

def s1():
    im = g.fundo("cadeiras-numeradas-salao-evento", 0.68); d = moldura(im, 1)
    y = g.escreve(d, "TODA FESTA TEM MESA E CADEIRA.", g.font(92), 560)
    y = g.escreve(d, "*ALGUÉM* ALUGOU. *ALGUÉM* COBROU POR ISSO.", g.font(80), y + 40)
    g.escreve(d, "Por que não você?", g.font(58, "Bold"), y + 70, NEON)
    g.rodape(d, "TOQUE PRA VER COMO  »"); return im

def s2():
    im = g.fundo("salao-festa-mesa-comprida-toalha-pink", 0.72, 6); d = moldura(im, 2)
    y = g.escreve(d, "O ANO INTEIRO TEM *FESTA.*", g.font(104), 470) + 90
    for i, t in enumerate(["ANIVERSÁRIO", "EVENTO DE IGREJA", "FORMATURA", "CONFRATERNIZAÇÃO", "FÉRIAS DE JANEIRO"]):
        g.pilula(d, t, W/2, y + i*112, g.font(46))
    g.escreve(d, "Todo sábado tem festa no seu bairro precisando de mesa.", g.font(44, "Medium"), y + 5*112, SUB)
    g.rodape(d, "MAS AÍ VEM A DÚVIDA…  »"); return im

def bloco(d, y, duvida, resp):
    yy = g.escreve(d, duvida, g.font(60), y, (230, 230, 230))
    d.rounded_rectangle((90, yy + 10, W - 90, yy + 230), 34, fill=NEON)
    g.escreve(d, resp, g.font(44, "Bold"), yy + 50, ESC, maxw=800)
    return yy + 290

def s3():
    im = g.fundo("estoque-mesas-cadeiras-garagem", 0.74); d = moldura(im, 3)
    y = bloco(d, 420, "“NÃO TENHO DINHEIRO PRA ESTOQUE.”", "Começa com poucos jogos na garagem e cresce com os próprios aluguéis.")
    y = bloco(d, y + 30, "“NÃO SEI QUANTO COBRAR.”", "Tem a conta pronta pra definir seu preço.")
    y = bloco(d, y + 30, "“E SE O CLIENTE SUMIR?”", "Sinal na reserva e contrato antes da festa.")
    g.rodape(d, "TÁ TUDO NUM LUGAR SÓ  »"); return im

def s4():
    im = g.fundo("estoque-cadeiras-empilhadas-deposito", 0.76); d = moldura(im, 4)
    g.escreve(d, "MÉTODO MESA ALUGADA *2.0*", g.font(70), 280)
    capa = Image.open(g.CAPA).convert("RGB"); cw = 330
    capa = capa.resize((cw, round(capa.height*cw/capa.width)), Image.LANCZOS)
    cx, cy = (W-cw)//2, 470
    glow = Image.new("RGB", (cw+80, capa.height+80), NEON)
    m = Image.new("L", glow.size, 0); ImageDraw.Draw(m).rounded_rectangle((20, 20, glow.width-20, glow.height-20), 30, fill=110)
    im.paste(glow, (cx-40, cy-40), m.filter(ImageFilter.GaussianBlur(25))); im.paste(capa, (cx, cy)); d = ImageDraw.Draw(im)
    y = cy + capa.height + 110
    d.text((W/2, y), "R$ 9,90", font=g.font(170), fill=NEON, anchor="mm")
    y += 130
    for t in ["12 módulos + contrato + planilhas", "Pagamento único", "Garantia de 7 dias"]:
        g.item(d, t, y, g.font(44, "Medium")); y += 74
    g.pilula(d, "TOQUE NO LINK", W/2, y + 60, g.font(56), pad=(50, 28))
    d.text((W/2, y + 160), "ou acesse o link da bio", font=g.font(40, "Medium"), fill=SUB, anchor="mm")
    return im

for i, fn in enumerate([s1, s2, s3, s4], 1):
    fn().save(f"c1b-story-{i}.jpg", quality=92)

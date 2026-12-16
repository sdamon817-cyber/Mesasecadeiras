#!/usr/bin/env python3
"""Campanha de Stories 1 ("A cadeira que ninguém repara") — 8 imagens 1080x1920."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

R = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(R, "..", "..", "banco-de-imagens")
F = "/usr/share/fonts/truetype/google-fonts/"
W, H = 1080, 1920
ESC, NEON, BR = (3, 24, 10), (60, 255, 107), (255, 255, 255)
CAPA = os.path.join(R, "capa-pdf.png")


def font(sz, w="Bold"):
    return ImageFont.truetype(F + f"Poppins-{w}.ttf", sz)


def fundo(nome, escuro=0.62, blur=0):
    im = Image.open(os.path.join(B, nome + ".jpg")).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H))
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    im = ImageEnhance.Color(im).enhance(0.85)
    return Image.blend(im, Image.new("RGB", (W, H), ESC), escuro)


def linhas(d, txt, f, maxw):
    """Quebra texto; palavras entre *asteriscos* ficam neon."""
    out, cur = [], []
    for w in txt.split():
        prova = " ".join(p.strip("*") for p in cur + [w])
        if cur and d.textlength(prova, font=f) > maxw:
            out.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur:
        out.append(cur)
    return out


def escreve(d, txt, f, y, cor=BR, maxw=920, gap=1.18, centro=True):
    for ln in linhas(d, txt, f, maxw):
        larg = d.textlength(" ".join(p.strip("*") for p in ln), font=f)
        x = (W - larg) / 2 if centro else 80
        for i, p in enumerate(ln):
            neon = p.startswith("*") or p.endswith("*")
            p = p.strip("*")
            t = p + (" " if i < len(ln) - 1 else "")
            d.text((x, y), t, font=f, fill=NEON if neon else cor)
            x += d.textlength(t, font=f)
        y += f.size * gap
    return y


def moldura(im, n):
    d = ImageDraw.Draw(im)
    d.text((W / 2, 150), "@lucrocommesas", font=font(34, "Medium"), fill=(200, 230, 205), anchor="mm")
    # barra de progresso
    seg = (W - 160 - 7 * 12) / 8
    for i in range(8):
        x0 = 80 + i * (seg + 12)
        d.rounded_rectangle((x0, 200, x0 + seg, 208), 4, fill=NEON if i < n else (60, 90, 66))
    return d


def pilula(d, txt, cx, cy, f, fill=NEON, cor=ESC, pad=(34, 18)):
    w = d.textlength(txt, font=f)
    d.rounded_rectangle((cx - w / 2 - pad[0], cy - f.size / 2 - pad[1], cx + w / 2 + pad[0], cy + f.size / 2 + pad[1] + 6), 40, fill=fill)
    d.text((cx, cy + 3), txt, font=f, fill=cor, anchor="mm")


def item(d, t, y, f, cor=BR):
    w = d.textlength(t, font=f); x0 = (W - w - 70) / 2
    r = f.size * 0.42; cy = y
    d.ellipse((x0, cy - r, x0 + 2 * r, cy + r), fill=NEON)
    d.line([(x0 + r * 0.5, cy), (x0 + r * 0.85, cy + r * 0.38), (x0 + r * 1.5, cy - r * 0.4)], fill=ESC, width=max(4, int(r / 4)), joint="curve")
    d.text((x0 + 70, cy), t, font=f, fill=cor, anchor="lm")


def rodape(d, txt="TOQUE PRA CONTINUAR  »"):
    d.text((W / 2, H - 260), txt, font=font(36, "Medium"), fill=(210, 235, 215), anchor="mm")


def s1():
    im = fundo("salao-festa-mesa-comprida-toalha-pink", 0.70, 14); d = moldura(im, 1)
    y = escreve(d, "TODA FESTA QUE VOCÊ JÁ FOI TINHA *UMA* *COISA* EM COMUM.", font(96), 640)
    escreve(d, "E quase ninguém repara nela.", font(48, "Medium"), y + 60, (215, 235, 220))
    rodape(d, "QUER SABER O QUE É?  »"); return im


def s2():
    im = fundo("cadeiras-brancas-empilhadas-parede-branca", 0.55); d = moldura(im, 2)
    d.rectangle((0, 560, W, 1230), fill=(3, 24, 10))
    y = escreve(d, "MESA E CADEIRA.", font(100), 620, NEON)
    y = escreve(d, "ALGUÉM ALUGOU. E ALGUÉM *COBROU* POR ISSO.", font(84), y + 20)
    escreve(d, "Você foi o convidado. Outra pessoa foi paga.", font(44, "Medium"), y + 40, (215, 235, 220))
    rodape(d); return im


def s3():
    im = fundo("entrega-cadeiras-picape-carretinha", 0.66); d = moldura(im, 3)
    y = escreve(d, "O SALÁRIO CAI. AS CONTAS CAEM JUNTO.", font(98), 560)
    y = escreve(d, "Enquanto isso, *todo* *sábado* tem festa no seu bairro.", font(60, "Bold"), y + 70)
    escreve(d, "Festa que precisa de mesa, cadeira e alguém pra entregar.", font(44, "Medium"), y + 40, (215, 235, 220))
    rodape(d, "E SE ESSE ALGUÉM FOSSE VOCÊ?  »"); return im


def s4():
    im = fundo("cadeiras-numeradas-salao-evento", 0.68); d = moldura(im, 4)
    y = escreve(d, "O ANO INTEIRO TEM *FESTA.*", font(104), 470)
    f = font(46)
    itens = ["ANIVERSÁRIO", "EVENTO DE IGREJA", "FORMATURA", "CONFRATERNIZAÇÃO", "RÉVEILLON", "FÉRIAS DE JANEIRO"]
    y += 90
    for i, t in enumerate(itens):
        pilula(d, t, W / 2, y + i * 108, f)
    escreve(d, "Quem aluga mesa tem cliente o ano todo.", font(44, "Medium"), y + 6 * 108 - 10, (215, 235, 220))
    rodape(d, "MAS AÍ VEM A DÚVIDA…  »"); return im


def s5():
    im = fundo("estoque-mesas-cadeiras-garagem", 0.66); d = moldura(im, 5)
    y = escreve(d, "“MAS EU NÃO TENHO DINHEIRO PRA COMPRAR UM MONTE DE MESA.”", font(72), 470, (225, 225, 225))
    y += 70
    box = (90, y, W - 90, y + 430)
    d.rounded_rectangle(box, 40, fill=NEON)
    yy = escreve(d, "NINGUÉM COMEÇA COM UM MONTE.", font(70), y + 60, ESC, maxw=820)
    escreve(d, "Começa com poucos jogos, guarda na garagem e cresce com o dinheiro dos próprios aluguéis.", font(46, "Medium"), yy + 30, ESC, maxw=800)
    rodape(d, "E A SEGUNDA DÚVIDA…  »"); return im


def s6():
    im = fundo("estoque-cadeiras-empilhadas-sala", 0.80); d = moldura(im, 6)
    y = escreve(d, "NÃO SABE QUANTO COBRAR?", font(84), 470)
    y = escreve(d, "MEDO DE O CLIENTE *SUMIR?*", font(84), y + 10)
    y += 90
    for t in ["Conta pronta pra definir seu preço", "Sinal cobrado na reserva", "Contrato enviado antes da festa"]:
        d.ellipse((110, y, 190, y + 80), fill=NEON)
        d.line([(130, y + 42), (147, y + 58), (172, y + 26)], fill=ESC, width=10, joint="curve")
        escreve(d, t, font(50, "Bold"), y + 6, maxw=760, centro=False) if False else d.text((230, y + 40), t, font=font(44, "Bold"), fill=BR, anchor="lm")
        y += 140
    escreve(d, "Quem segue um passo a passo não começa no escuro.", font(44, "Medium"), y + 40, (215, 235, 220))
    rodape(d, "FOI PRA ISSO QUE EU ORGANIZEI TUDO  »"); return im


def s7():
    im = fundo("cadeiras-empilhadas-varanda", 0.74); d = moldura(im, 7)
    escreve(d, "MÉTODO MESA ALUGADA *2.0*", font(80), 300)
    capa = Image.open(CAPA).convert("RGB")
    cw = 480; capa = capa.resize((cw, round(capa.height * cw / capa.width)), Image.LANCZOS)
    glow = Image.new("RGB", (cw + 80, capa.height + 80), NEON).filter(ImageFilter.GaussianBlur(30))
    cx = (W - cw) // 2; cy = 520
    msk = Image.new("L", glow.size, 0); ImageDraw.Draw(msk).rounded_rectangle((20, 20, glow.width - 20, glow.height - 20), 30, fill=110)
    im.paste(glow, (cx - 40, cy - 40), msk.filter(ImageFilter.GaussianBlur(25)))
    im.paste(capa, (cx, cy)); d = ImageDraw.Draw(im)
    y = cy + capa.height + 60
    for t in ["12 módulos do zero", "Modelo de contrato + planilhas", "Plano de 7 e de 30 dias", "Guia do MEI 2026"]:
        item(d, t, y, font(46, "Bold")); y += 76
    rodape(d, "E QUANTO CUSTA?  »"); return im


def s8():
    im = fundo("estoque-cadeiras-empilhadas-deposito", 0.72); d = moldura(im, 8)
    d.text((W / 2, 520), "R$ 9,90", font=font(230), fill=NEON, anchor="mm")
    escreve(d, "MENOS QUE UM LANCHE.", font(64), 680)
    y = 860
    for t in ["Pagamento único", "Garantia de 7 dias", "Acesso na hora, no seu e-mail"]:
        item(d, t, y, font(48, "Medium")); y += 84
    pilula(d, "QUERO O MÉTODO", W / 2, 1260, font(58), pad=(50, 30))
    d.text((W / 2, 1370), "Toque no link abaixo", font=font(40, "Medium"), fill=(215, 235, 220), anchor="mm")
    d.text((W / 2, 1430), "ou no link da bio", font=font(40, "Medium"), fill=(215, 235, 220), anchor="mm")
    return im


if __name__ == "__main__":
    for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7, s8], 1):
        fn().save(os.path.join(R, f"c1-story-{i}.jpg"), quality=92)
    print("ok")

#!/usr/bin/env python3
"""Carrosséis de engajamento 4:5 (1080x1350): C1 'Isso ou aquilo', C2 'Verdade ou mito'."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

R = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(R, "..", "..", "banco-de-imagens")
F = "/usr/share/fonts/truetype/google-fonts/"
W, H = 1080, 1350
ESC, NEON, BR, SUB, AMA, VERM = (3, 24, 10), (60, 255, 107), (255, 255, 255), (210, 232, 215), (255, 204, 41), (255, 92, 92)


def font(sz, w="Bold"):
    return ImageFont.truetype(F + f"Poppins-{w}.ttf", sz)


def fundo(nome, escuro=0.72, blur=0):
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
    out, cur = [], []
    for w in txt.split():
        if cur and d.textlength(" ".join(p.strip("*") for p in cur + [w]), font=f) > maxw:
            out.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur:
        out.append(cur)
    return out


def escreve(d, txt, f, y, cor=BR, maxw=900, gap=1.18):
    for ln in linhas(d, txt, f, maxw):
        larg = d.textlength(" ".join(p.strip("*") for p in ln), font=f)
        x = (W - larg) / 2
        for i, p in enumerate(ln):
            neon = p.startswith("*") or p.endswith("*")
            t = p.strip("*") + (" " if i < len(ln) - 1 else "")
            d.text((x, y), t, font=f, fill=NEON if neon else cor)
            x += d.textlength(t, font=f)
        y += f.size * gap
    return y


def altura(d, txt, f, maxw=900, gap=1.18):
    return len(linhas(d, txt, f, maxw)) * f.size * gap


def moldura(im, n, tot, swipe=True):
    d = ImageDraw.Draw(im)
    d.text((70, 70), "@lucrocommesas", font=font(32, "Medium"), fill=SUB)
    d.text((W - 70, 70), f"{n}/{tot}", font=font(32, "Medium"), fill=SUB, anchor="ra")
    if swipe:
        d.text((W - 70, H - 80), "arrasta  »", font=font(34, "Medium"), fill=SUB, anchor="ra")
    return d


def pilula(d, txt, cx, cy, f, fill=NEON, cor=ESC, pad=(36, 18)):
    w = d.textlength(txt, font=f)
    d.rounded_rectangle((cx - w / 2 - pad[0], cy - f.size / 2 - pad[1], cx + w / 2 + pad[0], cy + f.size / 2 + pad[1] + 6), 40, fill=fill)
    d.text((cx, cy + 3), txt, font=f, fill=cor, anchor="mm")


def centro(d, blocos, top=150, bot=H - 130):
    """blocos: lista de (texto, fonte, cor, espaco_depois). Centraliza verticalmente."""
    tot = sum(altura(d, t, f) + e for t, f, c, e in blocos)
    y = top + (bot - top - tot) / 2
    for t, f, c, e in blocos:
        y = escreve(d, t, f, y, c) + e
    return y


# ---------------- C1: ISSO OU AQUILO ----------------
C1 = [
    ("Cadeira branca", "Cadeira colorida", "estoque-cadeiras-coloridas-sala"),
    ("Frete à parte", "Frete incluso no preço", "entrega-cadeiras-picape-carretinha"),
    ("Mesa quadrada", "Mesa redonda", "jogo-mesa-cinza-4-cadeiras"),
    ("Só fecha com sinal", "Aceita sem sinal pra não perder o cliente", "cadeiras-numeradas-salao-evento"),
    ("Atender só o bairro", "Atender a cidade toda", "estoque-mesas-cadeiras-garagem"),
]


def c1():
    tot = len(C1) + 3
    out = []
    im = fundo("estoque-cadeiras-empilhadas-sala", 0.70); d = moldura(im, 1, tot)
    y = centro(d, [("VOCÊ VAI ALUGAR MESAS.", font(60, "Medium"), SUB, 30),
                   ("5 DECISÕES. QUAL SERIA A *SUA?*", font(104), BR, 50),
                   ("Responde A ou B em cada uma e comenta no final.", font(42, "Medium"), SUB, 0)])
    out.append(im)
    for i, (a, b, foto) in enumerate(C1, 2):
        im = fundo(foto, 0.74); d = moldura(im, i, tot)
        d.text((W / 2, 230), f"DECISÃO {i - 1}", font=font(44), fill=NEON, anchor="mm")
        for k, (letra, txt, cor) in enumerate([("A", a, NEON), ("B", b, AMA)]):
            y0 = 330 + k * 430
            d.rounded_rectangle((90, y0, W - 90, y0 + 360), 40, fill=(3, 24, 10), outline=cor, width=6)
            d.ellipse((W / 2 - 55, y0 + 40, W / 2 + 55, y0 + 150), fill=cor)
            d.text((W / 2, y0 + 97), letra, font=font(70), fill=ESC, anchor="mm")
            hh = altura(d, txt, font(58), 780)
            escreve(d, txt, font(58), y0 + 175 + (160 - hh) / 2, BR, 780)
        d.text((W / 2, 1220), "ou", font=font(1), fill=ESC)
        out.append(im)
    im = fundo("cadeiras-brancas-empilhadas-parede-branca", 0.76); d = moldura(im, tot - 1, tot)
    centro(d, [("AGORA COMENTA", font(64, "Medium"), SUB, 20),
               ("SUAS 5 *RESPOSTAS*", font(100), BR, 60),
               ("Exemplo:", font(42, "Medium"), SUB, 10),
               ("A  B  A  A  B", font(120), NEON, 50),
               ("Eu respondo todo mundo com o que eu faria.", font(44, "Medium"), BR, 0)])
    out.append(im)
    im = fundo("estoque-mesas-cadeiras-empilhadas-quintal", 0.78); d = moldura(im, tot, tot, False)
    y = centro(d, [("NÃO TEM RESPOSTA *CERTA* PRA TODO MUNDO.", font(78), BR, 30),
                   ("Depende do seu bairro, do seu espaço e do seu dinheiro. Por isso vale fazer a conta antes de comprar.", font(42, "Medium"), SUB, 60)], bot=H - 330)
    pilula(d, "SALVA  •  SEGUE @LUCROCOMMESAS", W / 2, y + 30, font(40))
    d.text((W / 2, y + 140), "O passo a passo completo tá no link da bio", font=font(38, "Medium"), fill=SUB, anchor="mm")
    out.append(im)
    return out


# ---------------- C2: VERDADE OU MITO ----------------
C2 = [
    ("Precisa ter uma loja pra começar a alugar mesas.", "MITO", "Uma garagem ou um quintal coberto resolve. Muita gente começa guardando o estoque em casa.", "estoque-mesas-cadeiras-garagem-2"),
    ("Precisa de muito dinheiro pra começar.", "MITO", "Dá pra começar com poucos jogos e comprar mais com o dinheiro dos próprios aluguéis.", "estoque-cadeiras-empilhadas-varanda-telhado"),
    ("Sem sinal pago, a data não está garantida.", "VERDADE", "O sinal na reserva protege você de cancelamento de última hora e de cliente que some.", "cadeiras-numeradas-salao-evento"),
    ("Contrato de aluguel é coisa de empresa grande.", "MITO", "Um contrato simples, mandado pelo WhatsApp antes da festa, já evita muita dor de cabeça.", "cadeiras-empilhadas-varanda"),
    ("Dezembro e janeiro são meses fortes pra quem aluga mesas.", "VERDADE", "Confraternização, Natal, Réveillon e festa de criança nas férias. Quem divulga agora aparece na hora certa.", "estoque-cadeiras-empilhadas-deposito"),
]


def c2():
    tot = 1 + len(C2) * 2 + 1
    out = []
    im = fundo("cadeiras-brancas-empilhadas-parede-branca", 0.70); d = moldura(im, 1, tot)
    y = centro(d, [("VERDADE", font(130), NEON, 0), ("OU", font(70, "Medium"), BR, 0), ("MITO?", font(130), AMA, 50),
                   ("5 coisas que falam sobre alugar mesas e cadeiras.", font(46, "Medium"), BR, 30),
                   ("Conta quantas você acerta.", font(46), NEON, 0)])
    out.append(im)
    n = 2
    for i, (frase, resp, expl, foto) in enumerate(C2, 1):
        im = fundo(foto, 0.74); d = moldura(im, n, tot)
        centro(d, [(f"AFIRMAÇÃO {i}", font(44), NEON, 40), (f"“{frase}”", font(74), BR, 70),
                   ("Verdade ou mito? Responde de cabeça e arrasta.", font(40, "Medium"), SUB, 0)])
        out.append(im); n += 1
        im = fundo(foto, 0.80, 8); d = moldura(im, n, tot)
        cor = NEON if resp == "VERDADE" else AMA
        y = 300
        pilula(d, resp, W / 2, y, font(110), fill=cor, pad=(60, 30))
        centro(d, [(expl, font(56), BR, 0)], top=430)
        out.append(im); n += 1
    im = fundo("estoque-mesas-cadeiras-empilhadas-quintal", 0.78); d = moldura(im, tot, tot, False)
    y = centro(d, [("QUANTAS VOCÊ *ACERTOU?*", font(96), BR, 40),
                   ("Comenta de 0 a 5 👇".replace(" 👇", ""), font(64), NEON, 40),
                   ("E manda pra aquele amigo que acha que precisa de loja pra começar.", font(42, "Medium"), SUB, 60)], bot=H - 300)
    pilula(d, "SALVA  •  SEGUE @LUCROCOMMESAS", W / 2, y + 20, font(40))
    d.text((W / 2, y + 130), "O passo a passo completo tá no link da bio", font=font(38, "Medium"), fill=SUB, anchor="mm")
    out.append(im)
    return out


if __name__ == "__main__":
    for nome, fn in (("c1", c1), ("c2", c2)):
        for i, im in enumerate(fn(), 1):
            im.save(os.path.join(R, f"{nome}-{i:02d}.jpg"), quality=92)
    print("ok")

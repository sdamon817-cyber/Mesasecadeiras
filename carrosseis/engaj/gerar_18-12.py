#!/usr/bin/env python3
"""Carrossel 18/12 — formato 'Quanto você cobraria na sua cidade?' (1080x1350, 10 slides).
Sem preços inventados: o público responde nos comentários."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar import fundo, moldura, centro, pilula, font, escreve, altura, W, H, ESC, NEON, BR, SUB, AMA, R
from PIL import ImageDraw

ITENS = [
    ("1 jogo: mesa + 4 cadeiras", "a diária, só o jogo", "jogo-mesa-cinza-4-cadeiras"),
    ("Cadeira avulsa", "a unidade, pra completar a festa", "cadeiras-brancas-empilhadas-parede-branca"),
    ("Toalha de mesa", "por mesa, já lavada e passada", "festa-jardim-gramado-mesas-toalha-branca"),
    ("Capa de cadeira com laço", "a unidade", "festa-jardim-capas-cadeira-laco-vermelho"),
    ("Frete no bairro", "entrega + retirada", "entrega-cadeiras-picape-carretinha"),
    ("Pacote com 10 jogos", "pra um aniversário em casa", "festa-quintal-mesas-brancas-baloes-coracao"),
    ("Montagem no local", "você monta tudo pro cliente", "salao-tijolo-mesas-toalha-branca-girassol"),
    ("Cadeira quebrada", "quanto o cliente paga de reposição?", "estoque-cadeiras-empilhadas-deposito"),
]


def gerar():
    tot = len(ITENS) + 2
    out = []
    im = fundo("estoque-mesas-cadeiras-garagem", 0.70); d = moldura(im, 1, tot)
    centro(d, [("QUANTO VOCÊ", font(96), BR, 0), ("*COBRARIA?*", font(130), BR, 40),
               ("8 itens de quem aluga mesas e cadeiras.", font(46, "Medium"), SUB, 20),
               ("Anota o seu preço e comenta com a sua cidade no final.", font(46), AMA, 0)])
    out.append(im)
    for i, (item, det, foto) in enumerate(ITENS, 1):
        im = fundo(foto, 0.70); d = moldura(im, i + 1, tot)
        d.ellipse((W / 2 - 85, 210, W / 2 + 85, 380), fill=NEON)
        d.text((W / 2, 297), str(i), font=font(110), fill=ESC, anchor="mm")
        y = centro(d, [(item.upper(), font(84), BR, 24), (det, font(46, "Medium"), SUB, 0)], top=420, bot=900)
        d.rounded_rectangle((140, 960, W - 140, 1130), 36, fill=ESC, outline=AMA, width=6)
        d.text((W / 2, 1045), f"{i} = R$ ____", font=font(84), fill=AMA, anchor="mm")
        out.append(im)
    im = fundo("estoque-mesas-cadeiras-empilhadas-quintal", 0.80); d = moldura(im, tot, tot, False)
    y = centro(d, [("COMENTA A SUA *CIDADE*", font(80), BR, 10), ("E OS SEUS PREÇOS", font(80), BR, 40),
                   ("Exemplo:  Cidade  •  1 = R$ __  •  5 = R$ __", font(40, "Medium"), AMA, 30),
                   ("Preço muda muito de cidade pra cidade. Nos comentários dá pra ver quem está cobrando barato demais.", font(40, "Medium"), SUB, 50)], bot=H - 320)
    pilula(d, "SALVA  •  SEGUE @LUCROCOMMESAS", W / 2, y + 20, font(40))
    d.text((W / 2, y + 130), "Como calcular o seu preço: passo a passo no link da bio", font=font(34, "Medium"), fill=SUB, anchor="mm")
    out.append(im)
    return out


if __name__ == "__main__":
    for i, im in enumerate(gerar(), 1):
        im.save(os.path.join(R, f"c3-{i:02d}.jpg"), quality=92)
    print("ok")

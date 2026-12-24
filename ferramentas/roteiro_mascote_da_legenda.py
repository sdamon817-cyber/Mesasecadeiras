#!/usr/bin/env python3
"""Gera o roteiro do formato MASCOTE a partir da legenda de um post (gancho na 1ª linha + itens '1.'..'5.').
Uso: python3 roteiro_mascote_da_legenda.py legenda.txt saida.json [foto-capa-sem-ext] [semente]
Depois: python3 montar_reel_mascote.py saida.json video.mp4"""
import json, re, sys
B = "banco-de-imagens/"; V = "banco-de-videos/pixabay-"
FOTOS = ["festa-jardim-gramado-mesas-toalha-branca","estoque-mesas-cadeiras-garagem","festa-infantil-rosa-mesas-montadas","entrega-cadeiras-picape-carretinha",
"salao-tijolo-mesas-toalha-branca-girassol","festa-quintal-grande-mesas-toalha-pink","estoque-cadeiras-empilhadas-deposito","festa-jardim-capas-cadeira-laco-vermelho",
"salao-decorado-azul-mesas-capas","festa-quintal-mesas-brancas-baloes-coracao","cadeiras-numeradas-salao-evento","festa-jardim-mesas-amarelo","mesa-toalha-lilas-montada",
"festa-infantil-salao-painel-baloes-rosa","estoque-mesas-cadeiras-empilhadas-quintal","salao-aniversario-mesas-toalha-rosa"]
CLIPS = [("128905",1),("200140",0.5),("246411",1),("200145",0.5),("372567",1),("246412",1),("360167",0.5)]
t = open(sys.argv[1]).read(); lines = t.split("\n"); k = int(sys.argv[4]) if len(sys.argv) > 4 else 0
hook = re.sub(r"\s*👀.*", "", lines[0]).strip()
items = [re.sub(r"^\d\.\s*", "", l).strip() for l in lines if re.match(r"^\d\.", l)][:5]
capa = sys.argv[3] if len(sys.argv) > 3 else FOTOS[k % len(FOTOS)]
import os
CURTO = os.environ.get("CURTO") == "1"
DH, DI, DC = (2.2, 1.8, 1.8) if CURTO else (3.0, 2.3, 2.5)
cen = [{"foto": B + capa + ".jpg", "texto": hook, "destaque": 2, "dur": DH}]
for i, it in enumerate(items):
    if i % 2 == 0:
        c, ini = CLIPS[(k * 3 + i // 2) % len(CLIPS)]; cen.append({"video": V + c + ".mp4", "ini": ini, "texto": f"{i+1}. {it}", "destaque": 2, "dur": DI})
    else:
        cen.append({"foto": B + FOTOS[(k * 2 + i) % len(FOTOS)] + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": DI})
cen.append({"foto": B + FOTOS[(k * 2 + 7) % len(FOTOS)] + ".jpg", "texto": "Salva e manda pra quem aluga mesa", "destaque": 3, "dur": DC})
mus = ["prettyjohn1-motivational-526517.mp3", "blesksound-rap-beat-638268.mp3"][k % 2]
json.dump({"musica": mus, "cenas": cen}, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)

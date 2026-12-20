#!/usr/bin/env python3
"""Lote 20-12 — Parte 11 da série (uma por dia, 20h30, só depois da Parte 10 publicada).
Capa variada (caixa embaixo, destaque rosa, foto de quintal com toalha pink), gancho "… que ninguém te conta".
Itens novos (não repetem Partes 4–10). Gera roteiros/lote_20-12/<id>.json e legendas.json.
"""
import json, os

B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
CAPA = {"pos": 0.70, "cor": "rosa"}

V = [
 ("P11", "Parte 11: cinco coisas que ninguém te conta sobre alugar mesas.", "festa-quintal-grande-mesas-toalha-pink", "(a 4ª protege seu nome)",
  [("Defina um valor mínimo por festa.", "jogo-mesa-preta-4-cadeiras"),
   ("Guarde a nota de tudo que comprar.", "estoque-mesas-cadeiras-garagem"),
   ("Monte uma mesa de mostruário pra foto.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Recuse a festa que você não consegue atender.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Separe um dia da semana pra manutenção.", "cadeiras-brancas-empilhadas-parede-branca")],
  "Segue pra não perder a Parte 12.", "Qual dessas você ainda não faz? Comenta o número 👇"),
]
MUSICA = "the_mountain-jazz-lounge-645579.mp3"


def main():
    out = "roteiros/lote_20-12"
    os.makedirs(out, exist_ok=True)
    legendas = {}
    for n, (vid, capa, foto, gancho, itens, cta, pergunta) in enumerate(V):
        c0 = {"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}
        c0.update(CAPA)
        cenas = [c0] + [{"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3}
                        for i, (it, f) in enumerate(itens)]
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 711 + n, "musica": MUSICA, "cenas": cenas},
                  open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("cinco ", "5 ").rstrip(".")
        linhas = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, (it, _) in enumerate(itens)]
        linhas += ["", pergunta, "💾 Salva pra não esquecer", "📲 Manda pra quem quer renda extra",
                   "👉 Siga @lucrocommesas pra não perder a Parte 12", "", HASH]
        legendas[vid] = "\n".join(linhas)
    json.dump(legendas, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1)
    print(len(V), "roteiros")


if __name__ == "__main__":
    main()

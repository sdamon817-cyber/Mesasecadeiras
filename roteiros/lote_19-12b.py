#!/usr/bin/env python3
"""Lote 19-12b — Parte 10 da série (uma por dia, 20h30, só depois da Parte 9 publicada).
Capa variada (caixa laranja no topo, foto de salão decorado), gancho "… que ninguém te conta".
Itens novos (não repetem Partes 4–9). Gera roteiros/lote_19-12b/<id>.json e legendas.json.
"""
import json, os

B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
CAPA = {"pos": 0.28, "cor": "laranja"}

V = [
 ("P10", "Parte 10: cinco coisas que ninguém te conta sobre alugar mesas.", "salao-decorado-azul-mesas-capas", "(a 4ª salva seu dinheiro)",
  [("Lave a toalha no mesmo dia da retirada.", "mesa-toalha-lilas-montada"),
   ("Guarde as cadeiras cobertas e longe do sol.", "estoque-cadeiras-empilhadas-deposito"),
   ("Leve um kit com pano e parafusos.", "entrega-cadeiras-picape-carretinha"),
   ("Fotografe as peças antes de cada entrega.", "cadeiras-numeradas-salao-evento"),
   ("Peça avaliação no Google depois da festa.", "festa-jardim-mesas-capas-azul-marinho")],
  "Segue pra não perder a Parte 11.", "Qual desses você já faz? Comenta o número 👇"),
]
MUSICA = "sub_clair-luxury-571903.mp3"


def main():
    out = "roteiros/lote_19-12b"
    os.makedirs(out, exist_ok=True)
    legendas = {}
    for n, (vid, capa, foto, gancho, itens, cta, pergunta) in enumerate(V):
        c0 = {"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}
        c0.update(CAPA)
        cenas = [c0] + [{"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3}
                        for i, (it, f) in enumerate(itens)]
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 700 + n, "musica": MUSICA, "cenas": cenas},
                  open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("cinco ", "5 ").rstrip(".")
        linhas = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, (it, _) in enumerate(itens)]
        linhas += ["", pergunta, "💾 Salva pra não esquecer", "📲 Manda pra quem quer renda extra",
                   "👉 Siga @lucrocommesas pra não perder a Parte 11", "", HASH]
        legendas[vid] = "\n".join(linhas)
    json.dump(legendas, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1)
    print(len(V), "roteiros")


if __name__ == "__main__":
    main()

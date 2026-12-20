#!/usr/bin/env python3
"""Lote 20-12c — domingo até 18h (pedido do Sr. Santos: temas que geram interesse no negócio).
Baseado na análise 15–19/12: manhã e meio-dia entregam mais; temas campeões = clientes, contrato,
primeiro estoque, orçamento. Capa clássica (caixa central, destaque amarelo), que é a das campeãs."""
import json, os
B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
V = [
 ("D1", "Cinco contas que ninguém te conta antes de comprar o primeiro jogo.", "jogo-mesa-preta-4-cadeiras", "(a 3ª muda tudo)",
  [("Quanto custa um jogo: mesa e quatro cadeiras.", "jogo-mesa-cinza-4-cadeiras"),
   ("Quanto cobram por jogo na sua região.", "cadeiras-numeradas-salao-evento"),
   ("Quantos aluguéis pagam o jogo de volta.", "estoque-mesas-cadeiras-garagem"),
   ("Quanto vai de frete em cada entrega.", "entrega-cadeiras-picape-carretinha"),
   ("Quanto guardar pra repor peça quebrada.", "cadeiras-brancas-empilhadas-parede-branca")],
  "Faz essas contas antes de gastar.", "Qual dessas contas você nunca fez? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3", True),
 ("D2", "Cinco sinais que ninguém te conta de que dá pra você alugar mesas.", "estoque-mesas-cadeiras-garagem-2", "(o 1º quase todo mundo tem)",
  [("Você tem um canto coberto na garagem.", "estoque-mesas-cadeiras-garagem"),
   ("Tem festa todo fim de semana perto de você.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Tem carro ou alguém pra fazer a entrega.", "entrega-cadeiras-picape-carretinha"),
   ("Você responde rápido no WhatsApp.", "salao-aniversario-mesas-toalha-rosa"),
   ("Quer uma renda que roda no fim de semana.", "festa-jardim-gramado-mesas-toalha-branca")],
  "Quantos desses você tem?", "Quantos desses você tem? Comenta de 0 a 5 👇", "blesksound-rap-beat-638268.mp3", False),
 ("D3", "Cinco lugares que ninguém te conta onde estão os clientes de janeiro.", "festa-infantil-mesas-toalha-rosa-azul", "(o 2º quase ninguém lembra)",
  [("Mãe planejando festa de criança nas férias.", "festa-infantil-rosa-mesas-montadas"),
   ("Igreja com evento de começo de ano.", "cadeiras-numeradas-salao-evento"),
   ("Família marcando churrasco de fim de semana.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Grupo do condomínio e do bairro.", "festa-jardim-mesas-amarelo"),
   ("Quem já alugou com você em dezembro.", "salao-festa-mesa-comprida-toalha-pink")],
  "Começa a divulgar agora.", "Qual desses tem perto de você? Comenta o número 👇", "blesksound-american-football-633348.mp3", False),
 ("D4", "Cinco erros que ninguém te conta de quem desiste antes do primeiro cliente.", "estoque-cadeiras-empilhadas-deposito", "(o 3º é o mais comum)",
  [("Esperar ter o estoque perfeito.", "estoque-cadeiras-empilhadas-sala"),
   ("Não contar pra ninguém que aluga.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Achar que precisa de loja.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("Não postar foto real do estoque.", "cadeiras-empilhadas-varanda"),
   ("Desistir na primeira semana parada.", "estoque-cadeiras-empilhadas-varanda-telhado")],
  "Não desiste antes da hora.", "Qual desses você já cometeu? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3", True),
]
def main():
    out = "roteiros/lote_20-12c"; os.makedirs(out, exist_ok=True); leg = {}
    for n, (vid, capa, foto, gancho, itens, cta, perg, mus, venda) in enumerate(V):
        cenas = [{"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}]
        cenas += [{"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3} for i, (it, f) in enumerate(itens)]
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 820 + n, "musica": mus, "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("Cinco ", "5 ").rstrip(".")
        L = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, (it, _) in enumerate(itens)]
        L += ["", perg, "💾 Salva pra não esquecer", "📲 Manda pra quem quer renda extra", "👉 Siga @lucrocommesas pra mais"]
        if venda:
            L += ["📘 Contas, contrato e plano de 7 dias prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."]
        L += ["", HASH]; leg[vid] = "\n".join(L)
    json.dump(leg, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1); print(len(V))
if __name__ == "__main__": main()

#!/usr/bin/env python3
"""Lote 30-12 (rodada 29/12 00h30; métricas 28/12 21h58 UTC: fotos pra postar 3.782, anotar reserva 2.170, peças com pouco dinheiro 1.869, sinais pra começar 1.564). Famílias: divulgação própria, organização de reservas/retirada, estoque com pouco dinheiro, perfil de cliente, preço, metas 2027.
 — temas minuciosos que geram interesse no negócio (pedido do Sr. Santos 20/12: "vamos vender").
Base: rodada 28/12 00h30 (métricas 27/12 22h58 UTC). Top: pessoas pra avisar que começou 3.809 (10,9 s), datas 2027 3.681,
cliente que vai dar trabalho 1.911, pronto antes do 1º cliente 1.871, anotar em cada reserva 1.569 (18 saves).
Famílias replicadas: captação por indicação/parceiros, perfil de cliente, preparação, datas/festas que se repetem, anotar/organizar, começar.
Parado: mensagens prontas/ferramentas (frases 228, WhatsApp Business 242, modelos salvos 243).
Capa clássica (caixa central, destaque amarelo), a das campeãs."""
import json, os
B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
CTA1 = "📘 Contrato, orçamento e plano de 7 dias prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
CTA2 = "📘 Contrato, planilha de reservas e recibo prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
V = [
 ("O1", "Cinco vídeos que ninguém te conta pra gravar com suas mesas.", "festa-jardim-capas-cadeira-laco-vermelho", "(o 2º prende mais)",
  [("A mesa sendo montada rapidinho.", "jogo-mesa-preta-4-cadeiras"),
   ("O antes e depois do salão.", "salao-decorado-azul-mesas-capas"),
   ("A entrega chegando no endereço.", "entrega-cadeiras-picape-carretinha"),
   ("O estoque limpo e organizado.", "estoque-cadeiras-empilhadas-deposito"),
   ("A festa pronta antes dos convidados.", "festa-quintal-grande-mesas-toalha-pink")],
  "Quem vê a mesa montada pede orçamento.", "Qual desses você ainda não gravou? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3", None),
 ("O2", "Cinco coisas que ninguém te conta pra conferir na volta de cada festa.", "estoque-mesas-cadeiras-garagem", "(a 2ª evita prejuízo)",
  [("Contar todas as peças.", "estoque-cadeiras-empilhadas-sala"),
   ("Ver se alguma peça quebrou.", "cadeiras-empilhadas-varanda"),
   ("Separar as toalhas pra lavar.", "mesa-toalha-lilas-montada"),
   ("Anotar o que faltou levar.", "jogo-mesa-cinza-4-cadeiras"),
   ("Conferir se o restante foi pago.", "estoque-mesas-cadeiras-garagem-2")],
  "Conferir na volta é dinheiro no bolso.", "Qual dessas você esquece? Comenta o número 👇", "blesksound-lo-fi-background-648361.mp3", None),
 ("O3", "Cinco jeitos que ninguém te conta de começar a alugar mesas com pouco dinheiro.", "jogo-mesa-cinza-4-cadeiras", "(o 1º é o mais seguro)",
  [("Começar com um jogo só.", "jogo-mesa-preta-4-cadeiras"),
   ("Comprar peça usada em bom estado.", "estoque-cadeiras-empilhadas-varanda-telhado"),
   ("Pedir o sinal antes de comprar mais.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Reinvestir o que as primeiras festas renderem.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("Alugar só no fim de semana.", "festa-quintal-mesas-brancas-baloes-coracao")],
  "Comece pequeno e cresça com o pedido.", "Qual desses você faria primeiro? Comenta o número 👇", "the_mountain-jazz-lounge-645579.mp3", "CTA1"),
 ("O4", "Cinco coisas que ninguém te conta que o cliente de primeira viagem não sabe.", "festa-infantil-salao-painel-baloes-rosa", "(a 1ª é a que mais confunde)",
  [("Quantas mesas precisa pros convidados.", "salao-aniversario-mesas-toalha-rosa"),
   ("Que precisa reservar com antecedência.", "festa-jardim-mesas-amarelo"),
   ("Que a entrega tem taxa.", "entrega-cadeiras-picape-carretinha"),
   ("Que o sinal garante a data.", "jogo-mesa-preta-4-cadeiras"),
   ("Que a retirada tem horário.", "estoque-cadeiras-empilhadas-sala")],
  "Explique antes e feche mais rápido.", "Qual dessas seu cliente mais pergunta? Comenta o número 👇", "sub_clair-luxury-571903.mp3", None),
 ("O5", "Cinco erros que ninguém te conta na hora de passar o preço.", "salao-festa-mesa-comprida-toalha-pink", "(o 1º espanta o cliente)",
  [("Mandar só o valor sem explicar.", "jogo-mesa-cinza-4-cadeiras"),
   ("Dar desconto antes de pedirem.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Esquecer a taxa de entrega.", "entrega-cadeiras-picape-carretinha"),
   ("Demorar pra responder.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Não dizer o que está incluso.", "mesa-toalha-lilas-montada")],
  "Preço bem explicado fecha mais.", "Qual desses você já cometeu? Comenta o número 👇", "blesksound-rap-beat-638268.mp3", "CTA1"),
 ("O6", "Cinco coisas que ninguém te conta pra combinar antes da retirada.", "estoque-mesas-cadeiras-empilhadas-quintal", "(a 3ª economiza uma hora)",
  [("O horário certo de buscar.", "entrega-cadeiras-picape-carretinha"),
   ("Quem vai estar em casa.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Peças empilhadas num canto só.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Toalhas separadas num saco.", "mesa-toalha-lilas-montada"),
   ("O pagamento do restante.", "jogo-mesa-preta-4-cadeiras")],
  "Retirada combinada, zero dor de cabeça.", "Qual dessas você não combina? Comenta o número 👇", "blesksound-gospel-649933.mp3", None),
 ("O7", "Cinco metas que ninguém te conta pra quem aluga mesas em 2027.", "festa-jardim-gramado-mesas-toalha-branca", "(a 1ª protege seu dinheiro)",
  [("Ter contrato em toda festa.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Postar fotos toda semana.", "festa-jardim-capas-cadeira-laco-vermelho"),
   ("Ter a lista de preços pronta.", "jogo-mesa-cinza-4-cadeiras"),
   ("Guardar o contato de cada cliente.", "festa-infantil-rosa-mesas-montadas"),
   ("Separar dinheiro pra repor peça.", "estoque-cadeiras-empilhadas-deposito")],
  "Ano novo, negócio organizado.", "Qual dessas é a sua pra 2027? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3", "CTA2"),
 ("O8", "Cinco lugares que ninguém te conta pra guardar mesas e cadeiras em casa.", "estoque-cadeiras-empilhadas-varanda-telhado", "(o 2º quase ninguém usa)",
  [("A garagem coberta.", "estoque-mesas-cadeiras-garagem-2"),
   ("O quarto dos fundos.", "estoque-cadeiras-empilhadas-sala"),
   ("A varanda com lona por cima.", "cadeiras-empilhadas-varanda"),
   ("O quintal com cobertura.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("O depósito de um parente.", "estoque-cadeiras-empilhadas-deposito")],
  "Estoque guardado bem dura mais.", "Onde você guarda o seu? Comenta o número 👇", "blesksound-american-football-633348.mp3", None),
]
V = [tuple(CTA1 if x == "CTA1" else CTA2 if x == "CTA2" else x for x in v) for v in V]
def main():
    out = "roteiros/lote_30-12"; os.makedirs(out, exist_ok=True); leg = {}
    for n, (vid, capa, foto, gancho, itens, cta, perg, mus, venda) in enumerate(V):
        cenas = [{"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}]
        cenas += [{"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3} for i, (it, f) in enumerate(itens)]
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 1100 + n, "musica": mus, "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("Cinco ", "5 ").replace("cinco ", "5 ").rstrip(".")
        L = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, (it, _) in enumerate(itens)]
        L += ["", perg, "💾 Salva pra não esquecer", "📲 Manda pra quem quer renda extra"]
        if venda == "PARTE":
            L += ["👉 Siga @lucrocommesas pra não perder a Parte 15"]
        else:
            L += ["👉 Siga @lucrocommesas pra mais"]
            if venda:
                L += [venda]
        L += ["", HASH]; leg[vid] = "\n".join(L)
    json.dump(leg, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1); print(len(V))
if __name__ == "__main__": main()

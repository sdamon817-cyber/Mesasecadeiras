#!/usr/bin/env python3
"""Lote 29-12 — temas minuciosos que geram interesse no negócio (pedido do Sr. Santos 20/12: "vamos vender").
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
 ("N1", "Cinco parceiros que ninguém te conta que mandam cliente pra quem aluga mesas.", "festa-jardim-capas-cadeira-laco-vermelho", "(o 1º manda mais)",
  [("A decoradora de festas.", "salao-decorado-azul-mesas-capas"),
   ("A confeiteira de bolo.", "salao-festa-mesa-comprida-toalha-pink"),
   ("O dono do salão de festas.", "salao-aniversario-mesas-toalha-rosa"),
   ("O fotógrafo de festa.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Quem faz salgados pra festa.", "festa-infantil-mesas-toalha-rosa-azul")],
  "Um parceiro vale mais que um anúncio.", "Qual desses você já conhece? Comenta o número 👇", "the_mountain-jazz-lounge-645579.mp3", None),
 ("N2", "Cinco grupos que ninguém te conta onde quem faz festa pede indicação.", "festa-quintal-grande-mesas-toalha-pink", "(o 2º tem pedido toda semana)",
  [("Grupo das mães da escola.", "festa-infantil-rosa-mesas-montadas"),
   ("Grupo de vendas do bairro.", "festa-jardim-mesas-amarelo"),
   ("Grupo da igreja.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Grupo de decoradoras da cidade.", "salao-decorado-azul-mesas-capas"),
   ("Comunidade do bairro no Facebook.", "festa-quintal-mesas-brancas-baloes-coracao")],
  "Esteja onde o cliente pergunta.", "Em qual desses você já está? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3", None),
 ("N3", "Cinco tipos de cliente que ninguém te conta que fecham mais rápido.", "festa-infantil-salao-painel-baloes-rosa", "(o 5º quase nunca pede desconto)",
  [("Quem já chega com a data marcada.", "jogo-mesa-cinza-4-cadeiras"),
   ("Quem manda o endereço logo.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Quem pede foto das peças.", "mesa-toalha-lilas-montada"),
   ("Quem pergunta sobre o contrato.", "jogo-mesa-preta-4-cadeiras"),
   ("Quem veio por indicação.", "festa-quintal-grande-mesas-toalha-pink")],
  "Responda esses primeiro.", "Qual desses mais te chama? Comenta o número 👇", "blesksound-lo-fi-background-648361.mp3", None),
 ("N4", "Cinco coisas que ninguém te conta pra fazer quando a agenda tá vazia.", "estoque-mesas-cadeiras-garagem", "(a 2ª traz cliente de volta)",
  [("Postar fotos das festas antigas.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Chamar quem já alugou com você.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Revisar e limpar o estoque.", "estoque-cadeiras-empilhadas-deposito"),
   ("Visitar salões e decoradoras.", "salao-aniversario-mesas-toalha-rosa"),
   ("Atualizar a lista de preços.", "jogo-mesa-preta-4-cadeiras")],
  "Agenda vazia é hora de plantar.", "Qual dessas você faz primeiro? Comenta o número 👇", "sub_clair-luxury-571903.mp3", "CTA1"),
 ("N5", "Cinco coisas que ninguém te conta pra levar no carro em toda entrega.", "entrega-cadeiras-picape-carretinha", "(a 1ª salva a festa)",
  [("Uma cadeira a mais de reserva.", "cadeiras-empilhadas-varanda"),
   ("Pano pra limpar na hora.", "estoque-cadeiras-empilhadas-sala"),
   ("Fita e tesoura pras toalhas.", "mesa-toalha-lilas-montada"),
   ("Contrato e recibo impressos.", "jogo-mesa-cinza-4-cadeiras"),
   ("Lista das peças pra conferir.", "estoque-mesas-cadeiras-empilhadas-quintal")],
  "Entrega preparada, cliente tranquilo.", "Qual dessas você esquece? Comenta o número 👇", "blesksound-rap-beat-638268.mp3", None),
 ("N6", "Cinco aniversários que ninguém te conta que alugam mesa todo ano.", "salao-festa-mesa-comprida-toalha-pink", "(o 1º nunca falta)",
  [("Primeiro aninho do bebê.", "festa-infantil-rosa-mesas-montadas"),
   ("Festa de 15 anos.", "salao-decorado-azul-mesas-capas"),
   ("Aniversário de 18 anos.", "festa-jardim-mesas-amarelo"),
   ("Os 50 anos dos pais.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Os 80 anos dos avós.", "festa-jardim-gramado-mesas-toalha-branca")],
  "Todo mês alguém faz aniversário.", "Qual desses mais aparece pra você? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3", None),
 ("N7", "Cinco coisas que ninguém te conta pra guardar de cada festa que você atende.", "festa-quintal-mesas-brancas-baloes-coracao", "(a 3ª vira cliente de novo)",
  [("Foto da mesa montada.", "festa-jardim-capas-cadeira-laco-vermelho"),
   ("O contato do cliente.", "jogo-mesa-preta-4-cadeiras"),
   ("A data pra lembrar no ano que vem.", "festa-infantil-salao-painel-baloes-rosa"),
   ("Quanto a festa rendeu.", "estoque-mesas-cadeiras-garagem-2"),
   ("Quem pediu seu contato lá.", "festa-quintal-grande-mesas-toalha-pink")],
  "Cada festa traz a próxima.", "Qual dessas você não guarda? Comenta o número 👇", "blesksound-gospel-649933.mp3", "CTA2"),
 ("N8", "Cinco coisas que ninguém te conta pra fazer na primeira semana alugando mesas.", "jogo-mesa-preta-4-cadeiras", "(a 1ª traz o primeiro pedido)",
  [("Montar um jogo e tirar fotos.", "mesa-toalha-lilas-montada"),
   ("Avisar vizinhos e família.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Definir a lista de preços.", "jogo-mesa-cinza-4-cadeiras"),
   ("Deixar o contrato pronto.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Separar onde guardar as peças.", "estoque-cadeiras-empilhadas-varanda-telhado")],
  "Uma semana bem feita destrava o resto.", "Qual dessas você já fez? Comenta o número 👇", "blesksound-american-football-633348.mp3", "CTA1"),
]
V = [tuple(CTA1 if x == "CTA1" else CTA2 if x == "CTA2" else x for x in v) for v in V]
def main():
    out = "roteiros/lote_29-12"; os.makedirs(out, exist_ok=True); leg = {}
    for n, (vid, capa, foto, gancho, itens, cta, perg, mus, venda) in enumerate(V):
        cenas = [{"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}]
        cenas += [{"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3} for i, (it, f) in enumerate(itens)]
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 1000 + n, "musica": mus, "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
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

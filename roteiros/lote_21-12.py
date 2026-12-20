#!/usr/bin/env python3
"""Lote 21-12 — temas minuciosos que geram interesse no negócio (pedido do Sr. Santos 20/12: "vamos vender").
Famílias fortes (análise 15–19/12): contas/dinheiro, clientes/fechar orçamento, primeiro estoque, datas, erros.
Capa clássica (caixa central, destaque amarelo), a das campeãs. 3 de 8 com CTA de venda."""
import json, os
B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
V = [
 ("E1", "Cinco contas que ninguém te conta pra saber se a festa deu lucro.", "jogo-mesa-cinza-4-cadeiras", "(a 4ª quase ninguém separa)",
  [("Anota quanto o cliente pagou.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Tira o frete de ida e volta.", "entrega-cadeiras-picape-carretinha"),
   ("Tira a lavagem da toalha.", "mesa-toalha-lilas-montada"),
   ("Separa um valor pro desgaste das peças.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("O que sobra é o seu lucro de verdade.", "estoque-mesas-cadeiras-garagem")],
  "Faz essa conta em toda festa.", "Qual dessas contas você não faz? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3",
  "📘 Planilha de preços, contrato e mensagens prontas no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
 ("E2", "Cinco sinais que ninguém te conta de que o orçamento vai fechar.", "salao-aniversario-mesas-toalha-rosa", "(o 4º é o mais forte)",
  [("Pergunta se a data ainda está livre.", "festa-jardim-mesas-amarelo"),
   ("Pede foto da mesa montada.", "mesa-toalha-lilas-montada"),
   ("Quer saber o horário da entrega.", "entrega-cadeiras-picape-carretinha"),
   ("Pergunta como faz o pagamento.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Pede pra separar as peças.", "estoque-cadeiras-coloridas-sala")],
  "Viu o sinal? Responde rápido.", "Qual desses aparece mais pra você? Comenta o número 👇", "blesksound-american-football-633348.mp3", None),
 ("E3", "Cinco erros que ninguém te conta de quem compra estoque demais.", "estoque-cadeiras-empilhadas-sala", "(o 1º é o mais caro)",
  [("Comprar dez jogos antes do primeiro cliente.", "estoque-mesas-cadeiras-garagem-2"),
   ("Escolher a cor da moda em vez da neutra.", "estoque-cadeiras-coloridas-sala"),
   ("Comprar sem ter onde guardar.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("Parcelar tudo no cartão de uma vez.", "jogo-mesa-preta-4-cadeiras"),
   ("Não testar a procura no bairro antes.", "festa-quintal-mesas-brancas-baloes-coracao")],
  "Começa pequeno e cresce com a procura.", "Qual desses você quase cometeu? Comenta o número 👇", "the_mountain-jazz-lounge-645579.mp3", None),
 ("E4", "Cinco erros que ninguém te conta que fazem o cliente fechar com outro.", "festa-jardim-gramado-mesas-toalha-branca", "(o 2º é o mais comum)",
  [("Não ter foto real do seu estoque.", "cadeiras-empilhadas-varanda"),
   ("Mandar o preço sem dizer o que inclui.", "salao-decorado-azul-mesas-capas"),
   ("Não ter contrato pra passar segurança.", "cadeiras-numeradas-salao-evento"),
   ("Só aceitar dinheiro vivo.", "festa-infantil-salao-painel-baloes-rosa"),
   ("Não confirmar a reserva por escrito.", "festa-jardim-capas-cadeira-laco-vermelho")],
  "Corrige isso antes da próxima festa.", "Qual desses já te fez perder cliente? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3",
  "📘 Contrato, mensagens pro cliente e planilha de preços prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
 ("E5", "Cinco erros que ninguém te conta com o dinheiro do aluguel.", "estoque-mesas-cadeiras-garagem", "(o 1º é o mais comum)",
  [("Misturar com o dinheiro de casa.", "salao-aniversario-mesas-toalha-rosa"),
   ("Gastar tudo que entrou em dezembro.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Não anotar cada festa que fez.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Não separar pra repor peça quebrada.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Não guardar uma parte pra comprar mais.", "estoque-mesas-cadeiras-empilhadas-quintal")],
  "Separa o dinheiro do negócio.", "Qual desses você já cometeu? Comenta o número 👇", "blesksound-lo-fi-background-648361.mp3", None),
 ("E6", "Cinco datas que ninguém te conta que enchem a agenda no começo do ano.", "festa-infantil-salao-painel-baloes-rosa", "(a 3ª pouca gente lembra)",
  [("Aniversário nas férias escolares.", "festa-infantil-rosa-mesas-montadas"),
   ("Carnaval em casa e no condomínio.", "festa-jardim-mesas-amarelo"),
   ("Festa de colação de grau.", "cadeiras-numeradas-salao-evento"),
   ("Encontro do Dia da Mulher.", "mesa-toalha-lilas-montada"),
   ("Almoço de Páscoa em família.", "festa-jardim-gramado-mesas-toalha-branca")],
  "Começa a divulgar antes da data.", "Qual dessas mais tem na sua cidade? Comenta o número 👇", "blesksound-rap-beat-638268.mp3", None),
 ("E7", "Cinco erros que ninguém te conta na hora de montar um pacote fechado.", "festa-jardim-mesas-capas-azul-marinho", "(o 3º tira seu lucro)",
  [("Montar o pacote sem toalha.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Não dar um nome pro pacote.", "salao-decorado-azul-mesas-capas"),
   ("Cobrar igual pra um ou dez jogos.", "jogo-mesa-preta-4-cadeiras"),
   ("Não mostrar o pacote montado na foto.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Não oferecer um pacote maior.", "festa-jardim-capas-cadeira-laco-vermelho")],
  "Pacote bem feito vende sozinho.", "Qual desses você já fez? Comenta o número 👇", "sub_clair-luxury-571903.mp3", None),
 ("E8", "Cinco mensagens que ninguém te conta pra mandar depois do orçamento.", "salao-festa-mesa-comprida-toalha-pink", "(a 2ª fecha mais)",
  [("Confirma se ela recebeu o orçamento.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Manda foto da mesa montada.", "mesa-toalha-lilas-montada"),
   ("Pergunta se ficou alguma dúvida.", "salao-aniversario-mesas-toalha-rosa"),
   ("Lembra tudo que está incluso.", "festa-jardim-capas-cadeira-laco-vermelho"),
   ("Explica como reservar a data.", "festa-jardim-gramado-mesas-toalha-branca")],
  "Orçamento sem resposta é cliente perdido.", "Qual dessas você nunca mandou? Comenta o número 👇", "blesksound-gospel-649933.mp3",
  "📘 Mensagens prontas pra cada etapa, contrato e planilha no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
]
def main():
    out = "roteiros/lote_21-12"; os.makedirs(out, exist_ok=True); leg = {}
    for n, (vid, capa, foto, gancho, itens, cta, perg, mus, venda) in enumerate(V):
        cenas = [{"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}]
        cenas += [{"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3} for i, (it, f) in enumerate(itens)]
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 840 + n, "musica": mus, "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("Cinco ", "5 ").rstrip(".")
        L = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, (it, _) in enumerate(itens)]
        L += ["", perg, "💾 Salva pra não esquecer", "📲 Manda pra quem quer renda extra", "👉 Siga @lucrocommesas pra mais"]
        if venda:
            L += [venda]
        L += ["", HASH]; leg[vid] = "\n".join(L)
    json.dump(leg, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1); print(len(V))
if __name__ == "__main__": main()

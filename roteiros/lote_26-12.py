#!/usr/bin/env python3
"""Lote 26-12 — temas minuciosos que geram interesse no negócio (pedido do Sr. Santos 20/12: "vamos vender").
Base: rodada 25/12 00h30 (métricas 25/12 01h57). Média/post 21/12 987 (9) · 22/12 1.202 (8) · 23/12 715 (10) · 24/12 191 (7, mascote, véspera).
Campeões: clientes que alugam o ano todo 3.165, estoque demais 2.702, cláusulas 1.768, WhatsApp 1.692, peças que se pagam 1.676,
erros no Instagram 1.665, datas do começo do ano 1.477. Parados: ticket/objeção de preço, contas, pacote, clientes de [mês], mascote.
Capa clássica (caixa central, destaque amarelo), a das campeãs.
Temas novos: erros de quem quer começar em 2027 (CTA), o que o WhatsApp Business faz de graça, erros com o dinheiro de dezembro,
o que anotar em cada reserva (CTA), o que quem faz festa infantil sempre pede, fotos pra postar toda semana,
pessoas pra avisar que você começou, respostas pra quando o cliente some depois do orçamento (CTA)."""
import json, os
B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
CTA1 = "📘 Contrato, orçamento e plano de 7 dias prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
CTA2 = "📘 Contrato, planilha de reservas e recibo prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
CTA3 = "📘 Mensagens prontas pra cada etapa do orçamento no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
V = [
 ("K1", "Cinco erros que ninguém te conta de quem quer começar a alugar mesas em 2027.", "jogo-mesa-preta-4-cadeiras", "(o 1º trava muita gente)",
  [("Esperar ter muito dinheiro pra começar.", "cadeiras-empilhadas-varanda"),
   ("Comprar estoque antes de ter cliente.", "estoque-cadeiras-empilhadas-deposito"),
   ("Divulgar sem ter o preço definido.", "jogo-mesa-cinza-4-cadeiras"),
   ("Fechar a primeira festa sem contrato.", "salao-aniversario-mesas-toalha-rosa"),
   ("Não mostrar fotos das peças montadas.", "festa-jardim-gramado-mesas-toalha-branca")],
  "Começa pequeno, mas começa certo.", "Qual desses você quase cometeu? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3", CTA1),
 ("K2", "Cinco coisas que ninguém te conta que o WhatsApp Business faz de graça.", "festa-jardim-mesas-capas-azul-marinho", "(a 2ª economiza horas)",
  [("Catálogo com fotos das suas peças.", "festa-infantil-rosa-mesas-montadas"),
   ("Respostas rápidas pro orçamento.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Mensagem automática quando você não pode responder.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Etiquetas pra separar cliente novo e fechado.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Saudação pra quem chama pela primeira vez.", "festa-jardim-mesas-amarelo")],
  "Configura uma vez, usa o ano todo.", "Qual dessas você ainda não usa? Comenta o número 👇", "the_mountain-jazz-lounge-645579.mp3", None),
 ("K3", "Cinco erros que ninguém te conta com o dinheiro que entrou em dezembro.", "estoque-mesas-cadeiras-garagem", "(o 1º é o mais comum)",
  [("Gastar tudo antes de janeiro começar.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Não separar o dinheiro pra repor peça.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Comprar estoque no impulso.", "estoque-cadeiras-coloridas-sala"),
   ("Misturar com as contas de casa.", "estoque-cadeiras-empilhadas-sala"),
   ("Não anotar quanto cada festa rendeu.", "salao-aniversario-mesas-toalha-rosa")],
  "Dezembro bom paga o começo do ano.", "Qual desses você já cometeu? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3", None),
 ("K4", "Cinco coisas que ninguém te conta pra anotar em cada reserva.", "salao-aniversario-mesas-toalha-rosa", "(a 4ª evita briga)",
  [("Data e horário da festa.", "festa-infantil-salao-painel-baloes-rosa"),
   ("Endereço completo com ponto de referência.", "entrega-cadeiras-picape-carretinha"),
   ("Lista de peças com a quantidade.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("Horário de entrega e de retirada.", "estoque-mesas-cadeiras-garagem-2"),
   ("Quanto já foi pago de sinal.", "jogo-mesa-cinza-4-cadeiras")],
  "Anotou, não esquece e não briga.", "Qual dessas você esquece de anotar? Comenta o número 👇", "blesksound-lo-fi-background-648361.mp3", CTA2),
 ("K5", "Cinco coisas que ninguém te conta que quem faz festa infantil sempre pede.", "festa-infantil-mesas-toalha-rosa-azul", "(a 3ª aumenta o aluguel)",
  [("Mesa e cadeira do tamanho das crianças.", "festa-infantil-rosa-mesas-montadas"),
   ("Toalha colorida pra combinar com o tema.", "festa-infantil-salao-painel-baloes-rosa"),
   ("Mesa a mais pro bolo e os doces.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Entrega cedo pra dar tempo de decorar.", "entrega-cadeiras-picape-carretinha"),
   ("Cadeiras a mais pros pais e avós.", "cadeiras-numeradas-salao-evento")],
  "Oferece antes do cliente pedir.", "Qual dessas mais te pedem? Comenta o número 👇", "blesksound-gospel-649933.mp3", None),
 ("K6", "Cinco fotos que ninguém te conta pra postar toda semana.", "festa-jardim-capas-cadeira-laco-vermelho", "(a 1ª traz mais pedido)",
  [("Mesa montada pronta pra festa.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Estoque limpo e organizado.", "estoque-cadeiras-empilhadas-varanda-telhado"),
   ("Salão inteiro montado por você.", "salao-decorado-azul-mesas-capas"),
   ("Cadeira com capa e laço.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Entrega chegando no endereço.", "entrega-cadeiras-picape-carretinha")],
  "Foto boa vende antes do orçamento.", "Qual dessas você nunca postou? Comenta o número 👇", "sub_clair-luxury-571903.mp3", None),
 ("K7", "Cinco pessoas que ninguém te conta pra avisar que você começou a alugar mesas.", "festa-quintal-mesas-brancas-baloes-coracao", "(a 3ª indica muito)",
  [("Os vizinhos da sua rua.", "festa-quintal-grande-mesas-toalha-pink"),
   ("O pessoal da igreja.", "cadeiras-numeradas-salao-evento"),
   ("As decoradoras do bairro.", "salao-decorado-azul-mesas-capas"),
   ("O dono do salão de festas.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Os colegas do trabalho.", "mesa-toalha-lilas-montada")],
  "Quem sabe que você aluga, indica.", "Qual dessas você ainda não avisou? Comenta o número 👇", "blesksound-rap-beat-638268.mp3", None),
 ("K8", "Cinco respostas que ninguém te conta pra quando o cliente some depois do orçamento.", "salao-festa-mesa-comprida-toalha-pink", "(a 2ª traz o cliente de volta)",
  [("Ficou alguma dúvida no orçamento?", "jogo-mesa-preta-4-cadeiras"),
   ("Quer que eu mande fotos das peças?", "festa-jardim-capas-cadeira-laco-vermelho"),
   ("Posso montar um orçamento menor.", "jogo-mesa-cinza-4-cadeiras"),
   ("Sua data ainda está livre na agenda.", "festa-jardim-mesas-amarelo"),
   ("Te mando o contrato pra você ver.", "salao-tijolo-mesas-toalha-branca-girassol")],
  "Uma mensagem educada salva a venda.", "Qual dessas você já mandou? Comenta o número 👇", "blesksound-american-football-633348.mp3", CTA3),
]
def main():
    out = "roteiros/lote_26-12"; os.makedirs(out, exist_ok=True); leg = {}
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

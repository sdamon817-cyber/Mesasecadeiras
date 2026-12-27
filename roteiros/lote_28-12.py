#!/usr/bin/env python3
"""Lote 28-12 — temas minuciosos que geram interesse no negócio (pedido do Sr. Santos 20/12: "vamos vender").
Base: rodada 27/12 00h30 (métricas 27/12 02h26 UTC). 25/12 maduro 1.687/post (datas 2027 3.561, pronto antes do 1º cliente 1.844);
26/12: pessoas pra avisar que começou 2.339 (10,2 s, melhor retenção), cliente que vai dar trabalho 1.520 (8,4 s).
Famílias replicadas: avisar que começou, datas/agenda, contrato, estoque, perfil de cliente, preparação, preço.
Capa clássica (caixa central, destaque amarelo), a das campeãs."""
import json, os
B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
CTA1 = "📘 Contrato, orçamento e plano de 7 dias prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
CTA2 = "📘 Contrato, planilha de reservas e recibo prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
V = [
 ("M1", "Cinco jeitos que ninguém te conta de avisar que você começou a alugar mesas.", "jogo-mesa-preta-4-cadeiras", "(o 3º quase ninguém faz)",
  [("Status do WhatsApp com foto das peças.", "mesa-toalha-lilas-montada"),
   ("Mensagem no grupo da família.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Cartaz no mercadinho do bairro.", "festa-jardim-mesas-amarelo"),
   ("Recado no grupo do condomínio.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Post com a primeira mesa montada.", "festa-jardim-gramado-mesas-toalha-branca")],
  "Quem não sabe, não aluga de você.", "Qual desses você ainda não fez? Comenta o número 👇", "the_mountain-jazz-lounge-645579.mp3", None),
 ("M2", "Cinco feriados de 2027 que ninguém te conta que viram fim de semana de festa.", "festa-quintal-mesas-brancas-baloes-coracao", "(o 4º pouca gente lembra)",
  [("Carnaval em fevereiro.", "festa-jardim-mesas-amarelo"),
   ("Semana Santa e Páscoa.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Corpus Christi em maio.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Feriado de 15 de novembro.", "salao-aniversario-mesas-toalha-rosa"),
   ("Natal e Réveillon.", "salao-festa-mesa-comprida-toalha-pink")],
  "Anota antes que a agenda encha.", "Qual desses mais enche sua agenda? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3", None),
 ("M3", "Cinco perguntas que ninguém te conta que o cliente faz sobre o contrato.", "salao-tijolo-mesas-toalha-branca-girassol", "(a 3ª é a mais comum)",
  [("Preciso assinar mesmo?", "jogo-mesa-cinza-4-cadeiras"),
   ("Dá pra assinar pelo celular?", "festa-infantil-rosa-mesas-montadas"),
   ("Se chover, eu perco o sinal?", "festa-jardim-gramado-mesas-toalha-branca"),
   ("E se uma cadeira quebrar?", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Posso mudar a data depois?", "salao-aniversario-mesas-toalha-rosa")],
  "Tenha a resposta escrita no contrato.", "Qual dessas seu cliente já fez? Comenta o número 👇", "blesksound-lo-fi-background-648361.mp3", CTA2),
 ("M4", "Cinco hábitos que ninguém te conta que fazem as cadeiras durarem mais.", "estoque-cadeiras-empilhadas-deposito", "(o 2º quase ninguém faz)",
  [("Limpar logo depois da festa.", "estoque-cadeiras-empilhadas-varanda-telhado"),
   ("Secar bem antes de empilhar.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Guardar longe do sol e da chuva.", "estoque-mesas-cadeiras-garagem-2"),
   ("Não empilhar alto demais.", "estoque-cadeiras-empilhadas-sala"),
   ("Separar a peça trincada na hora.", "estoque-cadeiras-coloridas-sala")],
  "Cadeira bem cuidada aluga por anos.", "Qual desses você já faz? Comenta o número 👇", "sub_clair-luxury-571903.mp3", None),
 ("M5", "Cinco sinais que ninguém te conta de que o cliente vai pedir desconto.", "festa-infantil-salao-painel-baloes-rosa", "(o 2º é o mais claro)",
  [("Pergunta o preço antes de dizer a data.", "jogo-mesa-preta-4-cadeiras"),
   ("Fala que achou mais barato.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Pede pra tirar o frete.", "entrega-cadeiras-picape-carretinha"),
   ("Quer pagar tudo só no dia.", "salao-decorado-azul-mesas-capas"),
   ("Pede mais peças pelo mesmo valor.", "estoque-mesas-cadeiras-empilhadas-quintal")],
  "Preço justo se explica, não se abaixa.", "Qual desses você já viu? Comenta o número 👇", "blesksound-rap-beat-638268.mp3", None),
 ("M6", "Cinco coisas que ninguém te conta pra testar antes da primeira entrega.", "entrega-cadeiras-picape-carretinha", "(a 2ª evita sufoco)",
  [("Montar uma mesa completa em casa.", "jogo-mesa-cinza-4-cadeiras"),
   ("Ver quantas cadeiras cabem no carro.", "entrega-cadeiras-picape-carretinha"),
   ("Marcar quanto tempo leva pra montar.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Tirar fotos do jogo montado.", "mesa-toalha-lilas-montada"),
   ("Conferir se nada balança.", "cadeiras-empilhadas-varanda")],
  "Primeira entrega testada, cliente tranquilo.", "Qual dessas você ainda não testou? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3", CTA1),
 ("M7", "Cinco festas que ninguém te conta que o cliente reserva com meses de antecedência.", "festa-jardim-capas-cadeira-laco-vermelho", "(a 1ª fecha mais cedo)",
  [("Casamento.", "festa-jardim-capas-cadeira-laco-vermelho"),
   ("Formatura.", "cadeiras-numeradas-salao-evento"),
   ("Festa de 15 anos.", "salao-decorado-azul-mesas-capas"),
   ("Almoço de Dia das Mães.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Confraternização de fim de ano.", "salao-tijolo-mesas-toalha-branca-girassol")],
  "Quem aparece cedo, fecha primeiro.", "Qual dessas mais tem perto de você? Comenta o número 👇", "blesksound-gospel-649933.mp3", None),
 ("M8", "Cinco coisas que ninguém te conta que a sua lista de preços precisa ter.", "mesa-toalha-lilas-montada", "(a 4ª quase todo mundo esquece)",
  [("Preço do jogo de mesa com cadeiras.", "jogo-mesa-preta-4-cadeiras"),
   ("Preço da cadeira avulsa.", "estoque-cadeiras-empilhadas-sala"),
   ("Valor da toalha e da capa.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Taxa de entrega por bairro.", "entrega-cadeiras-picape-carretinha"),
   ("Valor do sinal pra reservar.", "salao-festa-mesa-comprida-toalha-pink")],
  "Preço claro fecha mais rápido.", "Qual dessas falta na sua lista? Comenta o número 👇", "blesksound-american-football-633348.mp3", CTA1),
]
def main():
    out = "roteiros/lote_28-12"; os.makedirs(out, exist_ok=True); leg = {}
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

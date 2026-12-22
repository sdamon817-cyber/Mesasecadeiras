#!/usr/bin/env python3
"""Lote 24-12 — temas minuciosos que geram interesse no negócio (pedido do Sr. Santos 20/12: "vamos vender").
Base: análise 22/12 20h30 (métricas 22/12 18h22). Média/post 21/12 subiu para 937 (sem 2ª queda).
Campeões 19–22/12: contrato 3.003, estoque demais 2.643, itens junto 2.174, clientes de janeiro 1.981,
não precisa criar do zero 1.856, clientes que alugam o ano todo 1.640, divulgar 1.547, datas do começo do ano 1.401,
Parte 11 991 (série volta: Parte 12). Capa clássica (caixa central, destaque amarelo), a das campeãs.
Temas novos: Parte 12, festas que alugam mais cadeiras, combinar por escrito (CTA), o que mandar junto com o
orçamento, repor o estoque, extras que o cliente aceita pagar, datas de 2027 (CTA), cliente sem pagar anúncio (CTA)."""
import json, os
B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
CTA = "📘 Contrato, orçamento, recibo e mensagens prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
V = [
 ("I1", "Parte 12: cinco coisas que ninguém te conta sobre alugar mesas.", "festa-quintal-mesas-brancas-baloes-coracao", "(a 2ª aumenta o lucro)",
  [("Peça o endereço com ponto de referência.", "entrega-cadeiras-picape-carretinha"),
   ("Tenha um preço pra semana e outro pro sábado.", "jogo-mesa-cinza-4-cadeiras"),
   ("Poste a festa montada no Status.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Anote quantas vezes cada peça já saiu.", "estoque-mesas-cadeiras-garagem"),
   ("Responda até quem só pergunta o preço.", "salao-aniversario-mesas-toalha-rosa")],
  "Segue pra não perder a Parte 13.", "Qual dessas você ainda não faz? Comenta o número 👇", "the_mountain-jazz-lounge-645579.mp3", "PARTE"),
 ("I2", "Cinco festas que ninguém te conta que alugam mais cadeiras.", "festa-quintal-grande-mesas-toalha-pink", "(a 3ª pouca gente lembra)",
  [("Aniversário de família grande no quintal.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Batizado com almoço depois.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Encontro e retiro de igreja.", "cadeiras-numeradas-salao-evento"),
   ("Festa de criança no salão.", "festa-infantil-salao-painel-baloes-rosa"),
   ("Churrasco de firma no fim de semana.", "festa-jardim-mesas-amarelo")],
  "Foca onde sai mais peça.", "Qual dessas tem mais perto de você? Comenta o número 👇", "blesksound-american-football-633348.mp3", None),
 ("I3", "Cinco coisas que ninguém te conta que você deve combinar por escrito.", "jogo-mesa-preta-4-cadeiras", "(a 4ª evita prejuízo)",
  [("Horário da entrega e da retirada.", "entrega-cadeiras-picape-carretinha"),
   ("Quem monta e quem desmonta as mesas.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("O que acontece se chover.", "salao-decorado-azul-mesas-capas"),
   ("Valor da peça quebrada ou sumida.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Prazo pra cancelar sem perder o sinal.", "salao-aniversario-mesas-toalha-rosa")],
  "Combinado escrito não vira briga.", "Qual dessas você ainda combina só de boca? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3", CTA),
 ("I4", "Cinco coisas que ninguém te conta pra mandar junto com o orçamento.", "festa-jardim-mesas-capas-azul-marinho", "(a 1ª fecha mais)",
  [("Foto da mesa montada em outra festa.", "festa-jardim-capas-cadeira-laco-vermelho"),
   ("Lista do que está incluso no valor.", "mesa-toalha-lilas-montada"),
   ("Prazo pra confirmar a reserva.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Print de avaliação de um cliente real.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Valor do sinal e forma de pagamento.", "jogo-mesa-cinza-4-cadeiras")],
  "Orçamento completo fecha mais.", "Qual dessas você ainda não manda? Comenta o número 👇", "blesksound-lo-fi-background-648361.mp3", None),
 ("I5", "Cinco erros que ninguém te conta na hora de repor o estoque.", "estoque-mesas-cadeiras-garagem-2", "(o 2º é o mais caro)",
  [("Comprar modelo diferente do que já tem.", "estoque-cadeiras-coloridas-sala"),
   ("Repor sem saber o que mais sai.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("Comprar no impulso por promoção.", "estoque-cadeiras-empilhadas-deposito"),
   ("Não separar o dinheiro da reposição.", "jogo-mesa-preta-4-cadeiras"),
   ("Comprar cadeira sem testar.", "cadeiras-empilhadas-varanda")],
  "Repõe o que gira, não o que sobra.", "Qual desses você já cometeu? Comenta o número 👇", "sub_clair-luxury-571903.mp3", None),
 ("I6", "Cinco extras que ninguém te conta que o cliente aceita pagar.", "festa-jardim-capas-cadeira-laco-vermelho", "(o 2º sobe o valor)",
  [("Toalha lavada e passada.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Capa com laço na cor da festa.", "salao-decorado-azul-mesas-capas"),
   ("Mesa comprida pro bolo.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Montagem das mesas no local.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Retirada no horário que o cliente quer.", "entrega-cadeiras-picape-carretinha")],
  "Oferece antes de fechar.", "Qual desses você já oferece? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3", None),
 ("I7", "Cinco datas que ninguém te conta pra já anotar na agenda de 2027.", "festa-infantil-rosa-mesas-montadas", "(a 4ª lota cedo)",
  [("Aniversários da volta às aulas.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Carnaval com festa de bairro.", "festa-jardim-mesas-amarelo"),
   ("Almoço de família na Páscoa.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Dia das Mães em maio.", "mesa-toalha-lilas-montada"),
   ("Festa junina da escola e da rua.", "festa-quintal-mesas-brancas-baloes-coracao")],
  "Divulga um mês antes de cada data.", "Qual dessas mais enche sua agenda? Comenta o número 👇", "blesksound-gospel-649933.mp3",
  "📘 O passo a passo pra começar a alugar está no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
 ("I8", "Cinco jeitos que ninguém te conta de conseguir cliente sem pagar anúncio.", "salao-tijolo-mesas-toalha-branca-girassol", "(o 1º quase ninguém pede)",
  [("Peça pro cliente te marcar na foto.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Deixe cartão no salão de festas do bairro.", "cadeiras-numeradas-salao-evento"),
   ("Poste cada festa montada no Status.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Entre no grupo de moradores da região.", "salao-aniversario-mesas-toalha-rosa"),
   ("Faça parceria com a decoradora.", "festa-infantil-salao-painel-baloes-rosa")],
  "Cliente bom vem de indicação.", "Qual desses você ainda não faz? Comenta o número 👇", "blesksound-rap-beat-638268.mp3",
  "📘 Mensagens prontas pra divulgar e fechar estão no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
]
def main():
    out = "roteiros/lote_24-12"; os.makedirs(out, exist_ok=True); leg = {}
    for n, (vid, capa, foto, gancho, itens, cta, perg, mus, venda) in enumerate(V):
        cenas = [{"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}]
        cenas += [{"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3} for i, (it, f) in enumerate(itens)]
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 940 + n, "musica": mus, "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("Cinco ", "5 ").replace("cinco ", "5 ").rstrip(".")
        L = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, (it, _) in enumerate(itens)]
        L += ["", perg, "💾 Salva pra não esquecer", "📲 Manda pra quem quer renda extra"]
        if venda == "PARTE":
            L += ["👉 Siga @lucrocommesas pra não perder a Parte 13"]
        else:
            L += ["👉 Siga @lucrocommesas pra mais"]
            if venda:
                L += [venda]
        L += ["", HASH]; leg[vid] = "\n".join(L)
    json.dump(leg, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1); print(len(V))
if __name__ == "__main__": main()

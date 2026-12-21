#!/usr/bin/env python3
"""Lote 22-12 — temas minuciosos que geram interesse no negócio (pedido do Sr. Santos 20/12: "vamos vender").
Famílias fortes (análise 15–19/12): contas/dinheiro, clientes/fechar orçamento, primeiro estoque, datas, erros.
Capa clássica (caixa central, destaque amarelo), a das campeãs. 3 de 8 com CTA de venda. Temas novos (madrugada 21/12): contrato, cancelamento, ticket, "tá caro", clientes do ano todo, festa grande, conhecido, confiança."""
import json, os
B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
V = [
 ("G1", "Cinco cláusulas que ninguém te conta que o contrato precisa ter.", "cadeiras-numeradas-salao-evento", "(a 3ª evita mais briga)",
  [("Quantas peças vão e em que estado.", "estoque-cadeiras-empilhadas-deposito"),
   ("Dia e hora da entrega e da retirada.", "entrega-cadeiras-picape-carretinha"),
   ("Quanto custa cada peça quebrada.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("O que acontece se a festa for cancelada.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Assinatura antes de a mesa sair.", "jogo-mesa-preta-4-cadeiras")],
  "Contrato claro evita briga.", "Qual dessas falta no seu contrato? Comenta o número 👇", "the_mountain-jazz-lounge-645579.mp3",
  "📘 Modelo de contrato, mensagens e planilha de preços prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
 ("G2", "Cinco erros que ninguém te conta quando o cliente cancela a festa.", "festa-quintal-mesas-brancas-baloes-coracao", "(o 1º é o mais comum)",
  [("Não ter a regra de cancelamento escrita.", "cadeiras-numeradas-salao-evento"),
   ("Devolver o sinal sem combinar nada.", "salao-aniversario-mesas-toalha-rosa"),
   ("Não oferecer outra data pra festa.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Deixar a data parada sem divulgar.", "estoque-mesas-cadeiras-garagem"),
   ("Brigar em vez de negociar.", "festa-jardim-mesas-amarelo")],
  "Combina tudo antes da reserva.", "Qual desses já aconteceu com você? Comenta o número 👇", "blesksound-lo-fi-background-648361.mp3", None),
 ("G3", "Cinco jeitos que ninguém te conta de aumentar o valor de cada festa.", "festa-jardim-capas-cadeira-laco-vermelho", "(o 2º quase ninguém oferece)",
  [("Oferecer a toalha junto com a mesa.", "mesa-toalha-lilas-montada"),
   ("Montar um pacote com capa e laço.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Cobrar a montagem à parte.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Oferecer a mesa comprida do bolo.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Sugerir cadeiras a mais pra sobrar.", "salao-decorado-azul-mesas-capas")],
  "Oferece antes do cliente pedir.", "Qual desses você já oferece? Comenta o número 👇", "sub_clair-luxury-571903.mp3", None),
 ("G4", "Cinco erros que ninguém te conta quando o cliente diz que tá caro.", "festa-quintal-grande-mesas-toalha-pink", "(o 1º tira seu lucro)",
  [("Baixar o preço na mesma hora.", "jogo-mesa-cinza-4-cadeiras"),
   ("Ficar sem responder nada.", "estoque-cadeiras-coloridas-sala"),
   ("Não explicar o que está incluso.", "festa-jardim-capas-cadeira-laco-vermelho"),
   ("Falar mal do concorrente.", "salao-aniversario-mesas-toalha-rosa"),
   ("Não oferecer um pacote menor.", "jogo-mesa-preta-4-cadeiras")],
  "Explica o valor antes de baixar.", "Qual desses você já fez? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3",
  "📘 Mensagens prontas pra responder o cliente e planilha de preços no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
 ("G5", "Cinco clientes que ninguém te conta que alugam mesa o ano todo.", "festa-infantil-salao-painel-baloes-rosa", "(o 2º quase ninguém procura)",
  [("Igreja com evento todo mês.", "cadeiras-numeradas-salao-evento"),
   ("Decoradora de festa infantil.", "festa-infantil-rosa-mesas-montadas"),
   ("Escola e creche do bairro.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Salão pequeno sem estoque próprio.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Família que faz churrasco todo mês.", "festa-quintal-mesas-brancas-baloes-coracao")],
  "Fala com eles antes do concorrente.", "Qual desses tem perto de você? Comenta o número 👇", "blesksound-american-football-633348.mp3", None),
 ("G6", "Cinco erros que ninguém te conta na primeira festa grande.", "festa-jardim-gramado-mesas-toalha-branca", "(o 4º custa caro)",
  [("Aceitar sem ter peça sobrando.", "estoque-mesas-cadeiras-garagem-2"),
   ("Não chamar ajuda pra montar.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Pedir o mesmo sinal de uma festa pequena.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Querer levar tudo numa viagem só.", "entrega-cadeiras-picape-carretinha"),
   ("Não conferir peça por peça na volta.", "estoque-cadeiras-empilhadas-varanda-telhado")],
  "Festa grande pede mais cuidado.", "Qual desses você quase cometeu? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3", None),
 ("G7", "Cinco erros que ninguém te conta de quem só aluga pra conhecido.", "festa-jardim-mesas-amarelo", "(o 1º é o mais comum)",
  [("Não cobrar o preço cheio.", "jogo-mesa-cinza-4-cadeiras"),
   ("Não fazer contrato porque é amigo.", "cadeiras-numeradas-salao-evento"),
   ("Não pedir pra indicar pra outros.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Não postar foto da festa.", "mesa-toalha-lilas-montada"),
   ("Achar que conhecido não precisa de recibo.", "salao-aniversario-mesas-toalha-rosa")],
  "Conhecido também é cliente.", "Qual desses você já cometeu? Comenta o número 👇", "blesksound-rap-beat-638268.mp3", None),
 ("G8", "Cinco frases que ninguém te conta que fazem o cliente confiar em você.", "salao-decorado-azul-mesas-capas", "(a 2ª fecha mais)",
  [("Te mando foto das peças agora.", "estoque-cadeiras-empilhadas-sala"),
   ("Fica tudo por escrito no contrato.", "cadeiras-numeradas-salao-evento"),
   ("Chego antes do horário da festa.", "entrega-cadeiras-picape-carretinha"),
   ("Se faltar peça, eu levo na hora.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("Te mando o recibo do pagamento.", "festa-infantil-salao-painel-baloes-rosa")],
  "Confiança fecha mais que preço.", "Qual dessas você já usa? Comenta o número 👇", "blesksound-gospel-649933.mp3",
  "📘 Mensagens prontas pra cada etapa, contrato e planilha no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
]
def main():
    out = "roteiros/lote_22-12"; os.makedirs(out, exist_ok=True); leg = {}
    for n, (vid, capa, foto, gancho, itens, cta, perg, mus, venda) in enumerate(V):
        cenas = [{"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}]
        cenas += [{"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3} for i, (it, f) in enumerate(itens)]
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 860 + n, "musica": mus, "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("Cinco ", "5 ").rstrip(".")
        L = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, (it, _) in enumerate(itens)]
        L += ["", perg, "💾 Salva pra não esquecer", "📲 Manda pra quem quer renda extra", "👉 Siga @lucrocommesas pra mais"]
        if venda:
            L += [venda]
        L += ["", HASH]; leg[vid] = "\n".join(L)
    json.dump(leg, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1); print(len(V))
if __name__ == "__main__": main()

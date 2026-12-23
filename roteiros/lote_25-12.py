#!/usr/bin/env python3
"""Lote 25-12 — temas minuciosos que geram interesse no negócio (pedido do Sr. Santos 20/12: "vamos vender").
Base: análise 23/12 05h30 (métricas 23/12 00h57). Média/post 22/12 896 (subiu de 432 imaturo).
Campeões 19–22/12: contrato 3.031, estoque demais 2.675, clientes que alugam o ano todo 2.599, itens junto 2.198,
clientes de janeiro 1.984, não precisa criar do zero 1.863, divulgar 1.549, WhatsApp 1.453, datas 1.442, cláusulas 1.214,
Parte 11 1.156 (série segue: Parte 13). Parados (<40% da média): aumentar o valor 257, tá caro 356, só pra conhecido 316.
Capa clássica (caixa central, destaque amarelo), a das campeãs.
Temas novos: Parte 13, clientes de março, quem aluga sem contrato (CTA), peças que ficam paradas no estoque,
o que fazer em janeiro antes da agenda encher, o que a bio do Instagram precisa ter, o que deixar pronto antes do
primeiro cliente (CTA), clientes que mais indicam."""
import json, os
B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
CTA = "📘 Contrato, orçamento, recibo e mensagens prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
V = [
 ("J1", "Parte 13: cinco coisas que ninguém te conta sobre alugar mesas.", "festa-jardim-gramado-mesas-toalha-branca", "(a 3ª evita prejuízo)",
  [("Leve sempre uma cadeira a mais na entrega.", "entrega-cadeiras-picape-carretinha"),
   ("Salve o contato do cliente com o nome da festa.", "salao-aniversario-mesas-toalha-rosa"),
   ("Conte as peças junto com o cliente na retirada.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("Comece atendendo festas perto de casa.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Revise as mesas toda segunda-feira.", "estoque-mesas-cadeiras-garagem")],
  "Segue pra não perder a Parte 14.", "Qual dessas você ainda não faz? Comenta o número 👇", "sub_clair-luxury-571903.mp3", "PARTE"),
 ("J2", "Cinco lugares que ninguém te conta onde estão os clientes de março.", "festa-infantil-mesas-toalha-rosa-azul", "(o 3º quase ninguém lembra)",
  [("Aniversário de criança na volta às aulas.", "festa-infantil-salao-painel-baloes-rosa"),
   ("Almoço do Dia da Mulher com as amigas.", "mesa-toalha-lilas-montada"),
   ("Almoço de família antes da Páscoa.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Encontro de igreja no começo do ano.", "cadeiras-numeradas-salao-evento"),
   ("Churrasco de aniversário no quintal.", "festa-quintal-grande-mesas-toalha-pink")],
  "Divulga antes da data chegar.", "Qual desses tem mais perto de você? Comenta o número 👇", "blesksound-lo-fi-background-648361.mp3", None),
 ("J3", "Cinco erros que ninguém te conta de quem aluga sem contrato.", "jogo-mesa-preta-4-cadeiras", "(o 2º é o mais caro)",
  [("Cadeira quebrada e ninguém paga.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Cliente cancela e quer o sinal de volta.", "salao-aniversario-mesas-toalha-rosa"),
   ("Retirada atrasa e você perde outra festa.", "entrega-cadeiras-picape-carretinha"),
   ("Cliente diz que pediu mais peças.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Toalha volta manchada sem combinado.", "festa-quintal-grande-mesas-toalha-pink")],
  "Contrato simples evita prejuízo.", "Qual desses já aconteceu com você? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3", CTA),
 ("J4", "Cinco peças que ninguém te conta que ficam paradas no estoque.", "estoque-cadeiras-empilhadas-deposito", "(a 1ª quase todo mundo compra)",
  [("Cadeira de cor diferente das outras.", "estoque-cadeiras-coloridas-sala"),
   ("Mesa grande demais pra quintal pequeno.", "estoque-mesas-cadeiras-garagem-2"),
   ("Toalha de cor da moda que passou.", "mesa-toalha-lilas-montada"),
   ("Capa de cadeira de um modelo só.", "salao-decorado-azul-mesas-capas"),
   ("Cadeira mais cara que ninguém pede.", "cadeiras-empilhadas-varanda")],
  "Compra o que o cliente pede.", "Qual dessas tá parada aí? Comenta o número 👇", "blesksound-american-football-633348.mp3", None),
 ("J5", "Cinco coisas que ninguém te conta pra fazer em janeiro antes da agenda encher.", "festa-jardim-mesas-amarelo", "(a 4ª pouca gente faz)",
  [("Limpar e revisar todas as cadeiras.", "estoque-cadeiras-empilhadas-sala"),
   ("Postar fotos das festas de dezembro.", "festa-jardim-capas-cadeira-laco-vermelho"),
   ("Avisar clientes antigos que tem data livre.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Repor a peça que mais faltou em dezembro.", "estoque-mesas-cadeiras-garagem"),
   ("Deixar o preço de 2027 definido.", "jogo-mesa-cinza-4-cadeiras")],
  "Janeiro organizado, ano cheio.", "Qual dessas você já começou? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3", None),
 ("J6", "Cinco coisas que ninguém te conta que a bio do Instagram precisa ter.", "festa-jardim-mesas-capas-azul-marinho", "(a 2ª traz mais pedido)",
  [("A cidade e os bairros que você atende.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("O link direto pro seu WhatsApp.", "salao-aniversario-mesas-toalha-rosa"),
   ("O que você aluga em poucas palavras.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Destaque com fotos de festas montadas.", "festa-infantil-rosa-mesas-montadas"),
   ("Como reservar e pagar o sinal.", "jogo-mesa-preta-4-cadeiras")],
  "Bio clara vira pedido de orçamento.", "Qual dessas falta na sua bio? Comenta o número 👇", "the_mountain-jazz-lounge-645579.mp3", None),
 ("J7", "Cinco coisas que ninguém te conta que dá pra deixar pronto antes do primeiro cliente.", "salao-festa-mesa-comprida-toalha-pink", "(a 1ª economiza horas)",
  [("Modelo de contrato pra só preencher.", "jogo-mesa-preta-4-cadeiras"),
   ("Mensagem de orçamento pronta.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Lista de preços por peça.", "jogo-mesa-cinza-4-cadeiras"),
   ("Recibo pra imprimir.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Fotos do estoque montado.", "festa-jardim-capas-cadeira-laco-vermelho")],
  "Pronto antes, fecha mais rápido.", "Qual dessas você ainda não tem? Comenta o número 👇", "blesksound-gospel-649933.mp3",
  "📘 Contrato, orçamento, recibo e mensagens já vêm prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
 ("J8", "Cinco clientes que ninguém te conta que mais te indicam.", "festa-quintal-grande-mesas-toalha-pink", "(o 4º quase ninguém valoriza)",
  [("A mãe que faz festa de criança todo ano.", "festa-infantil-salao-painel-baloes-rosa"),
   ("A decoradora que monta festas no bairro.", "salao-decorado-azul-mesas-capas"),
   ("O pessoal da igreja.", "cadeiras-numeradas-salao-evento"),
   ("A dona do salão de festas.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("A família que faz churrasco todo mês.", "festa-jardim-mesas-amarelo")],
  "Trata bem quem indica.", "Qual desses você já tem? Comenta o número 👇", "blesksound-rap-beat-638268.mp3", None),
]
def main():
    out = "roteiros/lote_25-12"; os.makedirs(out, exist_ok=True); leg = {}
    for n, (vid, capa, foto, gancho, itens, cta, perg, mus, venda) in enumerate(V):
        cenas = [{"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}]
        cenas += [{"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3} for i, (it, f) in enumerate(itens)]
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 960 + n, "musica": mus, "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("Cinco ", "5 ").replace("cinco ", "5 ").rstrip(".")
        L = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, (it, _) in enumerate(itens)]
        L += ["", perg, "💾 Salva pra não esquecer", "📲 Manda pra quem quer renda extra"]
        if venda == "PARTE":
            L += ["👉 Siga @lucrocommesas pra não perder a Parte 14"]
        else:
            L += ["👉 Siga @lucrocommesas pra mais"]
            if venda:
                L += [venda]
        L += ["", HASH]; leg[vid] = "\n".join(L)
    json.dump(leg, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1); print(len(V))
if __name__ == "__main__": main()

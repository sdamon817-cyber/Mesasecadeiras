#!/usr/bin/env python3
"""Lote de 12 Reels de 17/12 (estratégia: lado de quem aluga, erros/perguntas/sinais) — modelo vencedor "5 coisas que ninguém te conta".
Gera roteiros/lote_17-12/<id>.json (cenas) e roteiros/lote_17-12/legendas.json.
"""
import json, os

B = "banco-de-imagens/"
POOL = [
    "cadeiras-brancas-empilhadas-parede-branca", "cadeiras-empilhadas-varanda",
    "cadeiras-numeradas-salao-evento", "entrega-cadeiras-picape-carretinha",
    "estoque-cadeiras-coloridas-sala", "estoque-cadeiras-empilhadas-deposito",
    "estoque-cadeiras-empilhadas-sala", "estoque-cadeiras-empilhadas-varanda-telhado",
    "estoque-mesas-cadeiras-empilhadas-quintal", "estoque-mesas-cadeiras-garagem",
    "estoque-mesas-cadeiras-garagem-2",
]
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"

# (id, capa, foto da capa, destaque da capa, gancho extra da legenda, 5 itens, CTA do vídeo, série)
V = [
 ("P9", "Parte 9: cinco coisas que ninguém te conta sobre alugar mesas.", "estoque-mesas-cadeiras-garagem", 2, "(a 2ª quase ninguém faz)",
  ["Tenha um caderno ou planilha de reservas.", "Confirme a festa um dia antes.", "Leve peças a mais na entrega.", "Separe o dinheiro do negócio.", "Peça indicação pra cliente satisfeito."],
  "Segue pra não perder a parte 10.", True),
 ("EO", "Cinco erros que ninguém te conta na hora de passar orçamento.", "estoque-cadeiras-empilhadas-sala", 2, "(o 3º perde o cliente)",
  ["Demorar pra responder.", "Mandar só o preço, sem foto.", "Não perguntar a data e o bairro.", "Esquecer de falar do frete.", "Não perguntar se pode reservar."],
  "Salva antes do próximo orçamento.", False),
 ("PF", "Cinco perguntas que ninguém te conta pra fazer ao fornecedor de mesas.", "estoque-mesas-cadeiras-empilhadas-quintal", 2, "(a 4ª evita prejuízo)",
  ["Quanto peso a cadeira aguenta?", "Tem desconto pra quantidade?", "Quanto custa o frete até você?", "Tem peça de reposição?", "Vende o mesmo modelo depois?"],
  "Manda pra quem vai comprar estoque.", False),
 ("MU", "Cinco coisas que ninguém te conta sobre comprar mesas usadas.", "estoque-mesas-cadeiras-garagem-2", 2, "(a 1ª é a mais importante)",
  ["Teste se a mesa balança.", "Confira trinca em cada cadeira.", "Veja se o modelo ainda é vendido.", "Compare com o preço da nova.", "Limpe tudo antes de alugar."],
  "Salva antes de comprar.", False),
 ("FR", "Cinco erros que ninguém te conta na hora de cobrar o frete.", "entrega-cadeiras-picape-carretinha", 2, "(o 1º é o mais comum)",
  ["Dar o frete de graça pra todo mundo.", "Não cobrar ida e volta.", "Esquecer o tempo de montar.", "Não ter uma tabela por bairro.", "Falar do frete só no final."],
  "Salva e segue @lucrocommesas.", False),
 ("LB", "Cinco lugares que ninguém te conta pra comprar mesas e cadeiras.", "estoque-cadeiras-empilhadas-deposito", 2, "(o 3º pouca gente lembra)",
  ["Direto da fábrica.", "Loja de atacado da sua região.", "Buffet que está trocando o estoque.", "Anúncio de usados no seu bairro.", "Loja de artigos de festa."],
  "Manda pra quem quer começar.", False),
 ("IJ", "Cinco itens que ninguém te conta que dá pra alugar junto com a mesa.", "jogo-mesa-preta-4-cadeiras", 2, "(o 2º aumenta o ticket)",
  ["Toalha.", "Capa de cadeira.", "Laço de cadeira.", "Caminho de mesa.", "Centro de mesa."],
  "Salva pra montar seu pacote.", False),
 ("CB", "Cinco sinais que ninguém te conta de que você está cobrando barato.", "estoque-cadeiras-coloridas-sala", 2, "(o 2º é o mais claro)",
  ["A agenda lota e sobra pouco dinheiro.", "Ninguém nunca pede desconto.", "Você paga o frete do seu bolso.", "O concorrente cobra bem mais.", "Peça quebrada vira prejuízo."],
  "Manda pra quem tem vergonha de cobrar.", False),
 ("PT", "Cinco perguntas que ninguém te conta que todo cliente faz.", "cadeiras-empilhadas-varanda", 2, "(a 5ª pega muita gente)",
  ["Quanto fica o jogo?", "Vocês entregam?", "Tem toalha junto?", "Que horas buscam?", "E se quebrar uma cadeira?"],
  "Salva e deixa as respostas prontas.", False),
 ("MT", "Cinco erros que ninguém te conta na hora de montar as mesas.", "cadeiras-numeradas-salao-evento", 2, "(o 4º irrita o cliente)",
  ["Não perguntar onde vai a mesa do bolo.", "Deixar mesa em chão torto.", "Esquecer espaço pra passar.", "Montar sem o cliente ver.", "Deixar cadeira suja na mesa."],
  "Salva pra próxima entrega.", False),
 ("ZR", "Cinco coisas que você não precisa criar do zero pra alugar mesas.", "estoque-cadeiras-empilhadas-varanda-telhado", 2, "(a 2ª economiza horas)",
  ["O contrato de aluguel.", "As mensagens pro cliente.", "A planilha de preços.", "A lista do que comprar primeiro.", "O plano dos primeiros 30 dias."],
  "Tudo pronto no Método Mesa Alugada 2.0. Link na bio.", False),
 ("AG", "Cinco coisas pra saber antes de gastar com estoque.", "cadeiras-brancas-empilhadas-parede-branca", 2, "(a 3ª muda a compra)",
  ["Que festa mais tem perto de você.", "Quanto cobram na sua região.", "Quantos jogos dá pra começar.", "Onde você vai guardar.", "Como vai achar os primeiros clientes."],
  "O guia de R$ 9,90 mostra isso antes da compra. Link na bio.", False),
]

NOBRE = {"P9", "EO", "PF", "CB", "PT"}
MUSICAS = ["the_mountain-jazz-lounge-645579.mp3", "blesksound-rap-beat-638268.mp3", "sub_clair-luxury-571903.mp3",
           "prettyjohn1-motivational-526517.mp3", "blesksound-american-football-633348.mp3",
           "danyvin-this-is-luxury-real-estate-634726.mp3", "blesksound-lo-fi-background-648361.mp3"]
VENDA = {
 "ZR": "📘 Contrato, mensagens, planilha de preços e plano de 30 dias já prontos. Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio.",
 "AG": "📘 Antes de gastar com estoque, gaste R$ 9,90: em 7 dias você sabe o que comprar, quanto cobrar e onde estão os clientes. Método Mesa Alugada 2.0, garantia de 7 dias. Link na bio.",
 "CB": "📘 A planilha de preços pronta tá no Método Mesa Alugada 2.0: R$ 9,90, link na bio.",
}

CTA_VENDA = "📘 Método Mesa Alugada: R$ 9,90, link na bio."


# Obs.: IJ e MT foram re-renderizados (qui1-IJb/MTb) com fotos de festa montada que combinam com cada item; ver roteiros/lote_17-12/IJ.json e MT.json.

def main():
    out = "roteiros/lote_17-12"
    os.makedirs(out, exist_ok=True)
    pool = [p for p in POOL]
    legendas = {}
    for n, (vid, capa, foto, dest, gancho, itens, cta, serie) in enumerate(V):
        cenas = [{"foto": B + foto + ".jpg", "texto": capa, "destaque": dest, "dur": 3.0}]
        fotos = [p for p in pool if p != foto]
        for i, it in enumerate(itens):
            f = fotos[(n * 5 + i * 3) % len(fotos)]
            cenas.append({"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3})
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 400 + n, "musica": MUSICAS[n % len(MUSICAS)], "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("Cinco ", "5 ").replace("cinco ", "5 ").rstrip(".")
        linhas = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, it in enumerate(itens)]
        linhas.append("")
        if True:
            linhas.append("Qual desses você não sabia? Comenta o número 👇")
        linhas.append("💾 Salva pra não esquecer")
        linhas.append("📲 Manda pra quem quer renda extra")
        if serie:
            linhas.append("👉 Siga @lucrocommesas pra não perder a próxima parte")
        else:
            linhas.append("👉 Siga @lucrocommesas pra mais")
        if vid in VENDA:
            linhas.append(VENDA[vid])
        elif n % 2 == 0:
            linhas.append(CTA_VENDA)
        linhas += ["", HASH]
        legendas[vid] = "\n".join(linhas)
    json.dump(legendas, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1)
    print(len(V), "roteiros")


if __name__ == "__main__":
    main()

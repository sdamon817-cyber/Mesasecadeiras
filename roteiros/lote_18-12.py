#!/usr/bin/env python3
"""Lote de 8 Reels de 18/12 — temas novos nas famílias campeãs (erros/perguntas/lugares/sinais/preço/contrato).
Molde saturado: capa VARIADA (posição da caixa, cor do destaque, caixa amarela, foto de festa montada na abertura),
mantendo o gancho "… que ninguém te conta". Fotos escolhidas item a item.
Gera roteiros/lote_18-12/<id>.json e roteiros/lote_18-12/legendas.json.
"""
import json, os

B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"

# variações de capa
CAPAS = {
 "topo_laranja": {"pos": 0.28, "cor": "laranja"},
 "baixo_verde": {"pos": 0.64, "cor": "verde"},
 "amarela": {"pos": 0.40, "cor": "vermelho", "base": "preto", "caixa": [255, 198, 41, 240]},
 "topo_ciano": {"pos": 0.28, "cor": "ciano"},
 "baixo_rosa": {"pos": 0.64, "cor": "rosa"},
 "branca": {"pos": 0.40, "cor": "vermelho", "base": "preto", "caixa": [255, 255, 255, 235]},
}

# (id, capa, foto capa, estilo capa, gancho, [(item, foto)], CTA vídeo, pergunta de comentário, venda?)
V = [
 ("CT", "Cinco erros que ninguém te conta na hora de fazer o contrato.", "salao-tijolo-mesas-toalha-branca-girassol", "topo_laranja", "(o 3º dá mais briga)",
  [("Não colocar data e endereço.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Não listar quantas peças vão.", "estoque-mesas-cadeiras-garagem"),
   ("Não dizer quanto custa peça quebrada.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Não marcar a hora da retirada.", "entrega-cadeiras-picape-carretinha"),
   ("Não pedir assinatura antes da entrega.", "jogo-mesa-cinza-4-cadeiras")],
  "Salva antes do próximo contrato.", "Qual desses você já cometeu? Comenta o número 👇", True),
 ("PE", "Cinco perguntas que ninguém te conta pra fazer antes da entrega.", "entrega-cadeiras-picape-carretinha", "baixo_verde", "(a 2ª evita dor nas costas)",
  [("Qual o endereço certinho?", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Tem escada ou rampa?", "estoque-cadeiras-empilhadas-varanda-telhado"),
   ("Onde dá pra estacionar?", "entrega-cadeiras-picape-carretinha"),
   ("Quem vai receber?", "festa-jardim-mesas-amarelo"),
   ("Que horas posso buscar?", "cadeiras-empilhadas-varanda")],
  "Manda pra quem faz entrega.", "Qual dessas você esquece de perguntar? Comenta o número 👇", False),
 ("LC", "Cinco lugares que ninguém te conta pra deixar seu contato.", "festa-jardim-mesas-capas-azul-marinho", "amarela", "(o 4º pouca gente pensa)",
  [("Loja de bolos e doces.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Loja de artigos de festa.", "festa-infantil-salao-painel-baloes-rosa"),
   ("Salão de beleza do bairro.", "salao-aniversario-mesas-toalha-rosa"),
   ("Padaria perto de casa.", "mesa-toalha-lilas-montada"),
   ("Mural do mercadinho.", "festa-quintal-grande-mesas-toalha-pink")],
  "Salva e testa essa semana.", "Qual desses tem perto de você? Comenta o número 👇", False),
 ("ST", "Cinco sinais que ninguém te conta de que o cliente vai dar trabalho.", "festa-quintal-grande-mesas-toalha-pink", "topo_ciano", "(o 2º é o mais claro)",
  [("Pede desconto antes de saber o preço.", "jogo-mesa-preta-4-cadeiras"),
   ("Não quer pagar o sinal.", "estoque-cadeiras-empilhadas-sala"),
   ("Muda a data toda hora.", "salao-decorado-azul-mesas-capas"),
   ("Não passa o endereço.", "entrega-cadeiras-picape-carretinha"),
   ("Quer entrega sem horário.", "cadeiras-numeradas-salao-evento")],
  "Manda pra quem já passou por isso.", "Qual desses você já viu? Comenta o número 👇", False),
 ("ED", "Cinco erros que ninguém te conta na hora de divulgar.", "festa-jardim-capas-cadeira-laco-vermelho", "baixo_rosa", "(o 2º é o mais comum)",
  [("Postar só o preço.", "estoque-cadeiras-coloridas-sala"),
   ("Não mostrar a mesa montada.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Sumir por uma semana.", "estoque-cadeiras-empilhadas-deposito"),
   ("Não dizer o seu bairro.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Não responder comentário.", "jogo-mesa-cinza-4-cadeiras")],
  "Salva e segue @lucrocommesas.", "Qual desses você já cometeu? Comenta o número 👇", False),
 ("PD", "Cinco perguntas que ninguém te conta pra fazer depois da festa.", "salao-tijolo-mesas-toalha-branca-girassol", "branca", "(a 3ª vale ouro)",
  [("Deu tudo certo?", "festa-jardim-mesas-amarelo"),
   ("Faltou alguma peça?", "estoque-mesas-cadeiras-garagem-2"),
   ("Posso usar a foto da sua festa?", "salao-decorado-azul-mesas-capas"),
   ("Indicaria pra um amigo?", "festa-infantil-rosa-mesas-montadas"),
   ("Quando é a próxima festa?", "festa-infantil-mesas-toalha-rosa-azul")],
  "Salva pra usar no próximo cliente.", "Qual dessas você já faz? Comenta o número 👇", False),
 ("CP", "Cinco coisas que ninguém te conta que precisam entrar no preço.", "jogo-mesa-preta-4-cadeiras", "topo_laranja", "(a 5ª quase ninguém cobra)",
  [("O frete de ida e volta.", "entrega-cadeiras-picape-carretinha"),
   ("O tempo de montar.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("A lavagem da toalha.", "mesa-toalha-lilas-montada"),
   ("A peça que quebra.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("O seu tempo no WhatsApp.", "estoque-cadeiras-empilhadas-sala")],
  "A planilha de preços pronta tá no Método. Link na bio.", "Qual desses você esquece de cobrar? Comenta o número 👇", True),
 ("EE", "Cinco erros que ninguém te conta na hora de entregar.", "festa-jardim-mesas-capas-azul-marinho", "baixo_verde", "(o 2º gera briga)",
  [("Chegar atrasado.", "entrega-cadeiras-picape-carretinha"),
   ("Não conferir as peças com o cliente.", "cadeiras-numeradas-salao-evento"),
   ("Esquecer um pano pra limpar.", "mesa-toalha-lilas-montada"),
   ("Entregar cadeira suja.", "estoque-cadeiras-empilhadas-varanda-telhado"),
   ("Não combinar a retirada.", "cadeiras-empilhadas-varanda")],
  "Salva pra próxima entrega.", "Qual desses você já viu acontecer? Comenta o número 👇", False),
]

MUSICAS = ["sub_clair-luxury-571903.mp3", "prettyjohn1-motivational-526517.mp3", "blesksound-lo-fi-background-648361.mp3",
           "danyvin-this-is-luxury-real-estate-634726.mp3", "the_mountain-jazz-lounge-645579.mp3",
           "blesksound-rap-beat-638268.mp3", "blesksound-american-football-633348.mp3"]
VENDA = {
 "CT": "📘 O modelo de contrato pronto tá no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio.",
 "CP": "📘 A planilha de preços pronta tá no Método Mesa Alugada 2.0: R$ 9,90, link na bio.",
}


def main():
    out = "roteiros/lote_18-12"
    os.makedirs(out, exist_ok=True)
    legendas = {}
    for n, (vid, capa, foto, estilo, gancho, itens, cta, pergunta, venda) in enumerate(V):
        c0 = {"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}
        c0.update(CAPAS[estilo])
        cenas = [c0]
        for i, (it, f) in enumerate(itens):
            cenas.append({"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3})
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 500 + n, "musica": MUSICAS[n % len(MUSICAS)], "cenas": cenas},
                  open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("Cinco ", "5 ").rstrip(".")
        linhas = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, (it, _) in enumerate(itens)]
        linhas += ["", pergunta, "💾 Salva pra não esquecer", "📲 Manda pra quem quer renda extra", "👉 Siga @lucrocommesas pra mais"]
        if venda:
            linhas.append(VENDA[vid])
        linhas += ["", HASH]
        legendas[vid] = "\n".join(linhas)
    json.dump(legendas, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1)
    print(len(V), "roteiros")


if __name__ == "__main__":
    main()

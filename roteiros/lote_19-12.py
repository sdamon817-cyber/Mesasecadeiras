#!/usr/bin/env python3
"""Lote de 6 Reels de 19/12 — temas novos nas famílias campeãs (erros/perguntas/lugares/sinais/preço/contrato).
Molde saturado: capa VARIADA (posição da caixa, cor do destaque, caixa amarela, foto de festa montada na abertura),
mantendo o gancho "… que ninguém te conta". Fotos escolhidas item a item.
Gera roteiros/lote_19-12/<id>.json e roteiros/lote_19-12/legendas.json.
"""
import json, os

B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"

# variações de capa
CAPAS = {
 "topo_amarela": {"pos": 0.26, "cor": "vermelho", "base": "preto", "caixa": [255, 198, 41, 240]},
 "baixo_branca": {"pos": 0.66, "cor": "laranja", "base": "preto", "caixa": [255, 255, 255, 235]},
 "meio_ciano": {"pos": 0.44, "cor": "ciano"},
 "topo_verde": {"pos": 0.26, "cor": "verde"},
 "topo_laranja": {"pos": 0.28, "cor": "laranja"},
 "baixo_verde": {"pos": 0.64, "cor": "verde"},
 "amarela": {"pos": 0.40, "cor": "vermelho", "base": "preto", "caixa": [255, 198, 41, 240]},
 "topo_ciano": {"pos": 0.28, "cor": "ciano"},
 "baixo_rosa": {"pos": 0.64, "cor": "rosa"},
 "branca": {"pos": 0.40, "cor": "vermelho", "base": "preto", "caixa": [255, 255, 255, 235]},
}

# (id, capa, foto capa, estilo capa, gancho, [(item, foto)], CTA vídeo, pergunta de comentário, venda?)
V = [
 ("WR", "Cinco erros que ninguém te conta na hora de responder no WhatsApp.", "festa-infantil-rosa-mesas-montadas", "topo_amarela", "(o 1º perde o cliente)",
  [("Demorar horas pra responder.", "jogo-mesa-cinza-4-cadeiras"),
   ("Mandar só o preço seco.", "estoque-cadeiras-empilhadas-sala"),
   ("Não mandar foto da mesa montada.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Não perguntar a data da festa.", "salao-aniversario-mesas-toalha-rosa"),
   ("Não chamar de novo quem sumiu.", "jogo-mesa-preta-4-cadeiras")],
  "Salva e confere seu WhatsApp hoje.", "Qual desses você já cometeu? Comenta o número 👇", False),
 ("SE", "Cinco sinais que ninguém te conta de que seu estoque tá estragando.", "estoque-mesas-cadeiras-empilhadas-quintal", "baixo_branca", "(o 3º pouca gente vê)",
  [("Cadeira bamba.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Perna de mesa torta.", "estoque-mesas-cadeiras-garagem"),
   ("Plástico manchado de sol.", "estoque-cadeiras-empilhadas-varanda-telhado"),
   ("Parafuso enferrujado.", "estoque-mesas-cadeiras-garagem-2"),
   ("Toalha com mancha que não sai.", "mesa-toalha-lilas-montada")],
  "Salva e confere seu estoque.", "Qual desses você já viu no seu estoque? Comenta o número 👇", False),
 ("PC", "Cinco perguntas que ninguém te conta pra fazer antes de começar.", "estoque-cadeiras-coloridas-sala", "meio_ciano", "(a 4ª decide tudo)",
  [("Onde vou guardar?", "estoque-cadeiras-empilhadas-deposito"),
   ("Como vou entregar?", "entrega-cadeiras-picape-carretinha"),
   ("Quanto posso investir?", "jogo-mesa-preta-4-cadeiras"),
   ("Quem me ajuda a carregar?", "cadeiras-empilhadas-varanda"),
   ("Quantas festas por mês eu aguento?", "festa-quintal-grande-mesas-toalha-pink")],
  "O passo a passo tá no Método. Link na bio.", "Qual dessas você ainda não respondeu? Comenta o número 👇", True),
 ("FS", "Cinco erros que ninguém te conta no fim de semana cheio.", "salao-festa-mesa-comprida-toalha-pink", "topo_verde", "(o 2º derruba tudo)",
  [("Aceitar festa sem conferir o estoque.", "estoque-mesas-cadeiras-garagem"),
   ("Marcar duas entregas no mesmo horário.", "entrega-cadeiras-picape-carretinha"),
   ("Não separar as peças na sexta.", "estoque-cadeiras-empilhadas-sala"),
   ("Esquecer de confirmar com o cliente.", "festa-jardim-mesas-amarelo"),
   ("Não deixar tempo pra limpar entre festas.", "cadeiras-numeradas-salao-evento")],
  "Salva antes do próximo sábado.", "Qual desses já aconteceu com você? Comenta o número 👇", True),
 ("CV", "Cinco sinais que ninguém te conta de que o cliente vai voltar.", "festa-jardim-capas-cadeira-laco-vermelho", "branca", "(o 4º é o melhor)",
  [("Elogia a mesa montada.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Pergunta se você faz outras datas.", "salao-decorado-azul-mesas-capas"),
   ("Pede seu contato pra passar adiante.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Marca você na foto da festa.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Paga certinho no dia.", "salao-tijolo-mesas-toalha-branca-girassol")],
  "Manda pra quem tem cliente assim.", "Qual desses seu cliente já fez? Comenta o número 👇", False),
 ("TO", "Cinco erros que ninguém te conta na hora de comprar toalha.", "mesa-toalha-lilas-montada", "baixo_rosa", "(o 1º é o mais caro)",
  [("Comprar só a cor da moda.", "salao-aniversario-mesas-toalha-rosa"),
   ("Comprar no tamanho errado da mesa.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Comprar tecido que amassa muito.", "mesa-toalha-lilas-montada"),
   ("Ter poucas peças de cada cor.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Não pensar na lavagem.", "festa-infantil-mesas-toalha-rosa-azul")],
  "Salva antes de comprar toalha.", "Qual desses você já cometeu? Comenta o número 👇", False),
]

MUSICAS = ["sub_clair-luxury-571903.mp3", "prettyjohn1-motivational-526517.mp3", "blesksound-lo-fi-background-648361.mp3",
           "danyvin-this-is-luxury-real-estate-634726.mp3", "the_mountain-jazz-lounge-645579.mp3",
           "blesksound-rap-beat-638268.mp3", "blesksound-american-football-633348.mp3"]
VENDA = {
 "PC": "📘 Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio.",
 "FS": "📘 Método Mesa Alugada 2.0: R$ 9,90, pagamento único, link na bio.",
}


def main():
    out = "roteiros/lote_19-12"
    os.makedirs(out, exist_ok=True)
    legendas = {}
    for n, (vid, capa, foto, estilo, gancho, itens, cta, pergunta, venda) in enumerate(V):
        c0 = {"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}
        c0.update(CAPAS[estilo])
        cenas = [c0]
        for i, (it, f) in enumerate(itens):
            cenas.append({"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3})
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 600 + n, "musica": MUSICAS[(n + 3) % len(MUSICAS)], "cenas": cenas},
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

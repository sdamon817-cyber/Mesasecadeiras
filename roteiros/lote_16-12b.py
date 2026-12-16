#!/usr/bin/env python3
"""Lote B de 15 Reels para 16/12 (modo volume) — modelo vencedor "5 coisas que ninguém te conta".
Gera roteiros/lote_16-12b/<id>.json (cenas) e roteiros/lote_16-12b/legendas.json.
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
 ("P7", "Parte 7: cinco coisas que ninguém te conta sobre alugar mesas.", "estoque-mesas-cadeiras-garagem", 2, "(a 4ª evita briga)",
  ["Responda todo orçamento no mesmo dia.", "Tenha uma tabela de preços pronta.", "Cobre o frete à parte.", "Confira as peças com o cliente na retirada.", "Leve um pano pra limpar na entrega."],
  "Segue pra não perder a parte 8.", True),
 ("EC", "Cinco erros que ninguém te conta na hora de comprar cadeiras.", "estoque-cadeiras-empilhadas-deposito", 2, "(o 4º é o mais comum)",
  ["Escolher só pelo preço.", "Misturar vários modelos.", "Não testar se aguenta peso.", "Comprar antes de ter cliente.", "Esquecer onde vai guardar."],
  "Salva antes de comprar.", False),
 ("NG", "Cinco coisas que ninguém te conta sobre dar desconto.", "entrega-cadeiras-picape-carretinha", 2, "(a 2ª muda tudo)",
  ["Desconto só pra quantidade maior.", "Nunca abaixe sem tirar algo do pacote.", "Ofereça mesa e toalha juntas.", "Cobre sinal mesmo com desconto.", "Fale o seu preço com segurança."],
  "Manda pra quem tem vergonha de cobrar.", False),
 ("MD", "Cinco coisas que ninguém te conta sobre mesa dobrável.", "jogo-mesa-cinza-4-cadeiras", 2, "(a 3ª evita acidente)",
  ["Ocupa menos espaço guardada.", "Cabe mais no carro.", "Confira a trava antes de entregar.", "Prefira tampo resistente.", "Cliente gosta de mesa firme."],
  "Salva e segue @lucrocommesas.", False),
 ("LP", "Cinco coisas que ninguém te conta sobre limpar cadeiras.", "cadeiras-brancas-empilhadas-parede-branca", 2, "(a 2ª salva o estoque)",
  ["Use água e sabão neutro.", "Evite produto que risca.", "Seque à sombra.", "Limpe logo depois da festa.", "Cadeira limpa traz cliente de volta."],
  "Salva pra não esquecer.", False),
 ("VG", "Cinco coisas que já vêm prontas no Método Mesa Alugada.", "estoque-mesas-cadeiras-empilhadas-quintal", 2, "(a 2ª economiza horas)",
  ["Contrato de aluguel pronto.", "Oito mensagens de WhatsApp prontas.", "Planilhas de controle.", "Plano de 7 e de 30 dias.", "Guia do MEI 2026."],
  "Só troca seu nome e começa. Link na bio.", False),
 ("TR", "Cinco coisas que ninguém te conta sobre transportar cadeiras.", "entrega-cadeiras-picape-carretinha", 2, "(a 2ª evita prejuízo)",
  ["Mesa vai por baixo.", "Amarre bem a carga.", "Proteja com cobertor ou papelão.", "Não empilhe alto demais.", "Planeje a rota antes de sair."],
  "Manda pra quem faz entrega.", False),
 ("AN", "Cinco coisas que ninguém te conta sobre aniversário de adulto.", "estoque-cadeiras-empilhadas-sala", 2, "(a 5ª é ouro)",
  ["É uma das festas mais comuns do ano.", "Quase sempre é em casa.", "Pedem mesa pra comida e pro bolo.", "Toalha simples resolve.", "O aniversário volta todo ano."],
  "Salva e segue @lucrocommesas.", False),
 ("AV", "Cinco coisas que ninguém te conta sobre peça quebrada.", "estoque-mesas-cadeiras-garagem-2", 2, "(a 1ª te protege)",
  ["Fotografe tudo na entrega.", "Combine o valor da avaria antes.", "Confira junto com o cliente.", "Cobre com educação.", "Tenha peças reservas."],
  "Salva pra usar no próximo aluguel.", False),
 ("VL", "Cinco contas que ninguém te conta sobre um guia de R$ 9,90.", "estoque-cadeiras-empilhadas-varanda-telhado", 2, "(a 3ª é a que pesa)",
  ["Custa menos que um lanche.", "Você paga uma vez só.", "Um erro de compra custa bem mais.", "Tem garantia de 7 dias.", "Em 7 dias você tem o plano pronto."],
  "Método Mesa Alugada, link na bio.", False),
 ("FB", "Cinco coisas que ninguém te conta sobre festa de bairro.", "cadeiras-numeradas-salao-evento", 2, "(a 2ª abre portas)",
  ["Tem quermesse, festa de rua e campeonato.", "Fale com a associação de moradores.", "Pedem muitas cadeiras de uma vez.", "Entrega e retirada no mesmo dia.", "O bairro todo conhece seu nome."],
  "Manda pra quem quer renda extra.", False),
 ("CR", "Cinco coisas que ninguém te conta sobre chá revelação.", "estoque-mesas-cadeiras-garagem", 2, "(a 5ª vira cliente fixo)",
  ["Quase sempre é em casa.", "Pedem mesa pra decoração.", "Toalha branca combina com tudo.", "É festa pequena, mas frequente.", "Depois vem o aniversário do bebê."],
  "Salva e segue @lucrocommesas.", False),
 ("HR", "Cinco coisas que ninguém te conta sobre o horário de entrega.", "estoque-cadeiras-coloridas-sala", 2, "(a 2ª evita estresse)",
  ["Combine uma janela de horário.", "Chegue antes do buffet.", "Avise quando sair de casa.", "Deixe a retirada combinada na reserva.", "Pontualidade vira indicação."],
  "Salva e segue @lucrocommesas.", False),
 ("VS", "Cinco coisas que ninguém te conta sobre começar pequeno.", "jogo-mesa-preta-4-cadeiras", 2, "(a 1ª surpreende)",
  ["Dá pra começar com 6 jogos.", "Comece atendendo seu bairro.", "Guarde na garagem ou no quintal.", "Cresça com o dinheiro dos aluguéis.", "Compre mais só quando a agenda pedir."],
  "O plano de 30 dias tá no guia. Link na bio.", False),
 ("PC", "Cinco coisas que ninguém te conta sobre o primeiro cliente.", "cadeiras-empilhadas-varanda", 2, "(a 4ª ninguém faz)",
  ["Quase sempre é alguém conhecido.", "Capriche na entrega.", "Peça uma foto da festa.", "Peça uma avaliação no Google.", "Ele abre a porta pros próximos."],
  "Manda pra quem quer começar.", False),
]

NOBRE = {"P7", "EC", "NG"}
MUSICAS = ["prettyjohn1-motivational-526517.mp3", "blesksound-rap-beat-638268.mp3",
           "blesksound-lo-fi-background-648361.mp3", "blesksound-american-football-633348.mp3"]
VENDA = {
 "VG": "📘 Preguiçoso também começa: contrato, mensagens e planilhas já vêm prontos no Método Mesa Alugada 2.0. Só troca seu nome. R$ 9,90, link na bio.",
 "VL": "📘 Um erro de compra custa centenas; o guia que te ajuda a evitar custa R$ 9,90, menos que um lanche. Pagamento único e garantia de 7 dias. Link na bio.",
 "VS": "📘 Você compra uma vez e usa o plano de 30 dias pra crescer com o dinheiro dos aluguéis. Método Mesa Alugada 2.0: R$ 9,90, link na bio.",
}

CTA_VENDA = "📘 Método Mesa Alugada: R$ 9,90, link na bio."


def main():
    out = "roteiros/lote_16-12b"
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
        json.dump({"semente": 100 + n, "musica": MUSICAS[n % len(MUSICAS)], "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("Cinco ", "5 ").replace("cinco ", "5 ").rstrip(".")
        linhas = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, it in enumerate(itens)]
        linhas.append("")
        if n % 3 == 2:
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

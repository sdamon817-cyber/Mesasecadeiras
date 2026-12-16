#!/usr/bin/env python3
"""Lote C de 15 Reels para 16/12 (modo volume) — modelo vencedor "5 coisas que ninguém te conta".
Gera roteiros/lote_16-12c/<id>.json (cenas) e roteiros/lote_16-12c/legendas.json.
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
 ("P8", "Parte 8: cinco coisas que ninguém te conta sobre alugar mesas.", "estoque-mesas-cadeiras-empilhadas-quintal", 2, "(a 3ª pouca gente faz)",
  ["Tenha um número só pro negócio.", "Responda com foto do estoque.", "Mande o contrato antes da festa.", "Agradeça depois da retirada.", "Guarde o contato de todo cliente."],
  "Segue pra não perder a parte 9.", True),
 ("PM", "Cinco erros que ninguém te conta no primeiro mês.", "estoque-cadeiras-empilhadas-deposito", 2, "(o 2º é o mais comum)",
  ["Comprar estoque demais.", "Não cobrar sinal.", "Esquecer de anotar a reserva.", "Cobrar barato pra agradar.", "Desistir antes do primeiro fim de semana cheio."],
  "Salva antes de começar.", False),
 ("PQ", "Cinco perguntas que ninguém te conta pra fazer antes de comprar mesas.", "estoque-mesas-cadeiras-garagem", 2, "(a 4ª muda a compra)",
  ["Onde eu vou guardar?", "Como eu vou entregar?", "Que festa mais tem no meu bairro?", "Quantos jogos eu aluguei esse mês?", "Quanto o concorrente cobra?"],
  "Manda pra quem quer começar.", False),
 ("DV", "Cinco lugares que ninguém te conta pra divulgar seu aluguel de mesas.", "entrega-cadeiras-picape-carretinha", 2, "(o 3º é de graça)",
  ["Status do WhatsApp.", "Grupo de moradores do bairro.", "Perfil no Google.", "Placa no portão de casa.", "Buffet e decoradora da região."],
  "Salva e segue @lucrocommesas.", False),
 ("RT", "Cinco coisas que ninguém te conta sobre a retirada depois da festa.", "estoque-cadeiras-empilhadas-varanda-telhado", 2, "(a 2ª evita prejuízo)",
  ["Combine o horário na reserva.", "Conte as peças na frente do cliente.", "Leve saco pra toalha suja.", "Confira se tem peça quebrada.", "Peça a avaliação na hora."],
  "Salva pra usar no próximo aluguel.", False),
 ("ST", "Cinco coisas que ninguém te conta sobre o Status do WhatsApp.", "cadeiras-empilhadas-varanda", 2, "(a 1ª é a mais simples)",
  ["Poste foto do estoque montado.", "Mostre a agenda do fim de semana.", "Poste a festa pronta com autorização.", "Coloque o preço de um jogo.", "Poste todo dia, mesmo que pouco."],
  "Manda pra quem tem negócio.", False),
 ("GB", "Cinco coisas que ninguém te conta sobre grupo de bairro.", "estoque-cadeiras-coloridas-sala", 2, "(a 4ª traz cliente)",
  ["Leia as regras do grupo.", "Não poste propaganda todo dia.", "Ajude quando alguém pedir indicação.", "Responda rápido no privado.", "Mostre que você é do bairro."],
  "Salva e segue @lucrocommesas.", False),
 ("EM", "Cinco coisas que ninguém te conta sobre festa de fim de ano da empresa.", "cadeiras-numeradas-salao-evento", 2, "(a 3ª fecha negócio)",
  ["Pedem muitas cadeiras de uma vez.", "Costuma ser em dia de semana.", "Pedem nota ou recibo.", "Querem tudo no horário certo.", "Empresa satisfeita volta no ano seguinte."],
  "Manda pra quem quer renda extra.", False),
 ("FE", "Cinco coisas que ninguém te conta sobre as férias de janeiro.", "estoque-mesas-cadeiras-garagem", 2, "(a 2ª enche a agenda)",
  ["Tem festa no meio da semana.", "Aniversário de criança em casa.", "Churrasco de família.", "Festa na piscina e no quintal.", "Quem divulga em dezembro aluga em janeiro."],
  "Salva e segue @lucrocommesas.", False),
 ("RQ", "Cinco coisas que ninguém te conta sobre mesa redonda e quadrada.", "jogo-mesa-preta-4-cadeiras", 2, "(a 4ª decide a compra)",
  ["Quadrada é mais fácil de guardar.", "Quadrada junta e vira mesa comprida.", "Redonda fica bonita em casamento.", "Pra começar, quadrada resolve quase tudo.", "Pergunte o que o cliente da sua região pede."],
  "Salva antes de comprar.", False),
 ("SN", "Cinco coisas que ninguém te conta sobre o sinal da reserva.", "jogo-mesa-cinza-4-cadeiras", 2, "(a 1ª evita calote)",
  ["Sem sinal, a data não está garantida.", "Pix na hora da reserva.", "Mande o comprovante no contrato.", "Combine o que acontece se cancelar.", "Cliente que paga sinal aparece."],
  "Manda pra quem tem vergonha de cobrar.", False),
 ("D7", "Cinco coisas que você descobre nos primeiros 7 dias com o guia.", "estoque-mesas-cadeiras-garagem-2", 2, "(a 3ª é a que mais pesa)",
  ["O que comprar primeiro.", "Quanto cobrar pelo jogo.", "Onde estão os primeiros clientes.", "Como fechar com contrato pronto.", "O que fazer nos próximos 30 dias."],
  "Método Mesa Alugada 2.0. Link na bio.", False),
 ("CM", "Cinco coisas que quase sempre custam mais que R$ 9,90.", "estoque-cadeiras-empilhadas-sala", 2, "(a 5ª é a mais irônica)",
  ["Um lanche na rua.", "Uma pizza no aplicativo.", "Uma corrida de carro por aplicativo.", "Um combo de cinema.", "Uma cadeira de plástico."],
  "O guia que ensina a alugar custa R$ 9,90. Link na bio.", False),
 ("AN2", "Cinco coisas que ninguém te conta sobre o primeiro anúncio.", "cadeiras-brancas-empilhadas-parede-branca", 2, "(a 2ª dobra a resposta)",
  ["Foto real vale mais que foto bonita.", "Coloque o preço de um jogo.", "Diga o bairro que você atende.", "Deixe o WhatsApp no texto.", "Repita o anúncio toda semana."],
  "Salva e segue @lucrocommesas.", False),
 ("HC", "Cinco sinais que ninguém te conta de que é hora de comprar mais mesas.", "estoque-mesas-cadeiras-empilhadas-quintal", 2, "(o 1º é o mais claro)",
  ["Você recusou cliente por falta de peça.", "A agenda lota todo fim de semana.", "Clientes pedem mais jogos por festa.", "O dinheiro dos aluguéis já paga a compra.", "Você tem onde guardar."],
  "Salva e segue @lucrocommesas.", False),
]

NOBRE = {"P8", "PM", "PQ", "DV"}
MUSICAS = ["blesksound-rap-beat-638268.mp3", "prettyjohn1-motivational-526517.mp3",
           "blesksound-american-football-633348.mp3", "blesksound-lo-fi-background-648361.mp3"]
VENDA = {
 "D7": "📘 Em 7 dias você sabe o que comprar, quanto cobrar e onde estão os clientes. Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio.",
 "CM": "📘 Menos que um lanche: o Método Mesa Alugada 2.0 custa R$ 9,90, pagamento único, com contrato, mensagens e planilhas prontas. Link na bio.",
 "HC": "📘 Dá pra começar pequeno e crescer com o dinheiro dos aluguéis. O plano de 30 dias tá no Método Mesa Alugada 2.0: R$ 9,90, link na bio.",
}

CTA_VENDA = "📘 Método Mesa Alugada: R$ 9,90, link na bio."


def main():
    out = "roteiros/lote_16-12c"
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
        json.dump({"semente": 300 + n, "musica": MUSICAS[n % len(MUSICAS)], "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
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

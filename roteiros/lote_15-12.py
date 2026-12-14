#!/usr/bin/env python3
"""Lote de 27 Reels para 15/12 (modo volume) — modelo vencedor "5 coisas que ninguém te conta".
Gera roteiros/lote_15-12/<id>.json (cenas) e roteiros/lote_15-12/legendas.json.
"""
import json, os

B = "banco-de-imagens/"
POOL = [
    "cadeiras-brancas-empilhadas-parede-branca", "salao-tijolo-mesas-toalha-branca-girassol",
    "festa-infantil-mesas-toalha-rosa-azul", "estoque-cadeiras-empilhadas-deposito",
    "festa-quintal-mesas-brancas-baloes-coracao", "festa-jardim-gramado-mesas-toalha-branca",
    "festa-jardim-capas-cadeira-laco-vermelho", "estoque-cadeiras-empilhadas-varanda-telhado",
    "festa-quintal-grande-mesas-toalha-pink", "cadeiras-numeradas-salao-evento",
    "entrega-cadeiras-picape-carretinha", "estoque-cadeiras-empilhadas-sala",
    "estoque-mesas-cadeiras-empilhadas-quintal", "estoque-mesas-cadeiras-garagem",
    "festa-infantil-rosa-mesas-montadas", "festa-jardim-mesas-capas-azul-marinho",
    "salao-aniversario-mesas-toalha-rosa", "salao-decorado-azul-mesas-capas",
    "estoque-mesas-cadeiras-garagem-2", "festa-jardim-mesas-amarelo",
]
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"

# (id, capa, foto da capa, destaque da capa, gancho extra da legenda, 5 itens, CTA do vídeo, série)
V = [
 ("P4", "Parte 4: cinco coisas que ninguém te conta sobre alugar mesas.", "cadeiras-brancas-empilhadas-parede-branca", 2, "(a 3ª quase ninguém faz)",
  ["Dezembro lota a agenda primeiro.", "Cadeira branca combina com qualquer festa.", "Peça foto da festa montada pro cliente.", "Recolha cedo no dia seguinte.", "Cliente bem atendido vira cliente fixo."],
  "Segue pra não perder a parte 5.", True),
 ("P5", "Parte 5: cinco coisas que ninguém te conta sobre alugar mesas.", "estoque-cadeiras-empilhadas-varanda-telhado", 2, "(a 5ª fecha mais aluguel)",
  ["Pergunte quantos convidados, não quantas mesas.", "Leve algumas cadeiras extras.", "Combine o horário de entrega e de retirada.", "Confira cada cadeira na volta.", "Quem responde primeiro no WhatsApp fecha."],
  "Segue pra não perder a parte 6.", True),
 ("C1", "Cinco contas de festa que ninguém te conta.", "festa-quintal-grande-mesas-toalha-pink", 2, "(salva essa tabela)",
  ["20 pessoas = 5 mesas e 20 cadeiras.", "40 pessoas = 10 mesas e 40 cadeiras.", "60 pessoas = 15 mesas e 60 cadeiras.", "80 pessoas = 20 mesas e 80 cadeiras.", "100 pessoas = 25 mesas e 100 cadeiras."],
  "Salva essa tabela e segue @lucrocommesas.", False),
 ("E1", "Cinco erros que ninguém te conta de quem começa a alugar mesas.", "estoque-mesas-cadeiras-garagem", 2, "(o 1º é o mais perigoso)",
  ["Comprar cadeira sem selo do Inmetro.", "Não numerar as cadeiras.", "Reservar sem pedir sinal.", "Esquecer a taxa de entrega.", "Fechar sem contrato."],
  "Salva pra não cair nesses erros.", False),
 ("D1", "Cinco festas de dezembro que ninguém te conta que precisam de mesa.", "salao-tijolo-mesas-toalha-branca-girassol", 3, "(a 4ª lota rápido)",
  ["Confraternização da firma.", "Natal em família.", "Amigo secreto.", "Réveillon no quintal.", "Aniversário nas férias."],
  "Manda pro amigo que quer renda extra.", False),
 ("Q1", "Cinco coisas que ninguém te conta sobre festa no quintal.", "festa-quintal-mesas-brancas-baloes-coracao", 2, "(a 1ª pega muita gente)",
  ["Chão de terra afunda o pé da cadeira.", "Leve toalha extra.", "Sol forte pede sombra nas mesas.", "Deixe as cadeiras longe da churrasqueira.", "Tenha uma lona se chover."],
  "Salva e segue @lucrocommesas.", False),
 ("G1", "Cinco coisas que ninguém te conta sobre guardar cadeiras.", "estoque-cadeiras-empilhadas-deposito", 2, "(a 2ª faz durar anos)",
  ["Pilhas sempre da mesma altura.", "Longe do sol direto.", "Lave antes de guardar.", "Cubra com lona.", "Conte o estoque toda semana."],
  "Salva e manda pra quem vai começar.", False),
 ("I1", "Cinco coisas que ninguém te conta sobre festa infantil.", "festa-infantil-mesas-toalha-rosa-azul", 2, "(a 5ª é ouro)",
  ["Toalha colorida chama atenção.", "A mãe decide pelo visual.", "Cadeira limpa é obrigatório.", "Toalha na cor do tema vende mais.", "Aniversário se repete todo ano."],
  "Salva e segue @lucrocommesas.", False),
 ("T1", "Cinco coisas que ninguém te conta sobre toalha de mesa.", "salao-tijolo-mesas-toalha-branca-girassol", 3, "(a 1ª aumenta o ticket)",
  ["Toalha pode ser alugada junto.", "Branca combina com tudo.", "Lave logo depois da festa.", "Passe antes de entregar.", "Tenha rosa e azul pra festa infantil."],
  "Salva e manda pro amigo CLT.", False),
 ("K1", "Cinco coisas que ninguém te conta sobre casamento.", "festa-jardim-gramado-mesas-toalha-branca", 1, "(a 4ª evita correria)",
  ["Pergunte o número de convidados.", "Mesa redonda ou quadrada? Pergunte antes.", "Capa de cadeira é um extra.", "Entregue na véspera.", "Confirme tudo por escrito."],
  "Salva e segue @lucrocommesas.", False),
 ("S1", "Cinco sinais que ninguém te conta de que seu bairro precisa de aluguel de mesas.", "festa-quintal-grande-mesas-toalha-pink", 3, "(quantos o seu bairro tem?)",
  ["Tem festa todo fim de semana.", "Tem salão de festa perto.", "Ninguém aluga por perto.", "Vizinho pedindo cadeira emprestada.", "Igreja com evento todo mês."],
  "Manda pro amigo do seu bairro.", False),
 ("F1", "Cinco coisas que ninguém te conta sobre confraternização de fim de ano.", "salao-decorado-azul-mesas-capas", 3, "(a 2ª é a mais esquecida)",
  ["Dezembro lota rápido.", "Empresa reserva com antecedência.", "Toalha branca combina com tudo.", "Cobre sinal na reserva.", "Combine a retirada no dia seguinte."],
  "Salva e segue @lucrocommesas.", False),
 ("A1", "Cinco perguntas que ninguém te conta pra fazer ao cliente.", "cadeiras-numeradas-salao-evento", 2, "(a 2ª evita prejuízo)",
  ["Quantos convidados?", "Qual o endereço e o acesso?", "Que horas é a entrega?", "Precisa de toalha?", "Quando posso retirar?"],
  "Salva esse checklist.", False),
 ("Z1", "Cinco coisas que ninguém te conta sobre o primeiro estoque.", "estoque-cadeiras-empilhadas-sala", 2, "(a 1ª é a mais importante)",
  ["Comece pequeno e reinvista.", "Faça três orçamentos.", "Prefira cadeira com selo do Inmetro.", "Negocie desconto no Pix.", "Guarde a nota fiscal."],
  "O passo a passo tá no Método Mesa Alugada.", False),
 ("CP", "Cinco coisas que ninguém te conta sobre cadeira de plástico.", "cadeiras-brancas-empilhadas-parede-branca", 3, "(a 4ª estraga o estoque)",
  ["Empilha fácil.", "Limpa rápido.", "Dura anos se bem cuidada.", "Palha de aço risca: nunca use.", "Combina com qualquer festa."],
  "Salva e segue @lucrocommesas.", False),
 ("L1", "Cinco lugares que ninguém te conta onde achar clientes.", "festa-infantil-rosa-mesas-montadas", 1, "(o 3º indica toda semana)",
  ["Grupo do bairro no WhatsApp.", "Confeiteiras.", "Decoradoras.", "Igrejas.", "Salões de festa."],
  "Manda pra quem quer começar.", False),
 ("CLT", "Cinco coisas que ninguém te conta sobre ser CLT e alugar mesas.", "entrega-cadeiras-picape-carretinha", 2, "(a 5ª muda tudo)",
  ["Festa é no fim de semana.", "Entrega pode ser sábado cedo.", "Retirada no domingo à noite.", "Agenda pelo WhatsApp depois do trabalho.", "Dá pra começar sem largar o emprego."],
  "Manda pro amigo CLT.", False),
 ("W1", "Cinco coisas que ninguém te conta sobre o WhatsApp do negócio.", "salao-aniversario-mesas-toalha-rosa", 2, "(a 4ª vende sozinha)",
  ["Use o WhatsApp Business.", "Monte um catálogo com fotos.", "Mensagem automática de boas-vindas.", "Poste festas montadas no status.", "Responda rápido."],
  "Salva e segue @lucrocommesas.", False),
 ("R1", "Cinco coisas que ninguém te conta sobre a devolução.", "estoque-mesas-cadeiras-empilhadas-quintal", 2, "(a 3ª te protege)",
  ["Conte as cadeiras na frente do cliente.", "Veja se tem trinca.", "Combine avaria no contrato.", "Lave no mesmo dia.", "Agradeça e peça indicação."],
  "Salva pra sua primeira festa.", False),
 ("GG", "Cinco coisas que ninguém te conta sobre aparecer no Google.", "festa-jardim-mesas-amarelo", 2, "(é de graça)",
  ["Crie o Google Meu Negócio.", "Coloque fotos reais.", "Peça avaliação pro cliente.", "Responda as avaliações.", "Quem procura perto te acha."],
  "Salva e segue @lucrocommesas.", False),
 ("CH", "Cinco coisas que ninguém te conta sobre churrasco de família.", "festa-jardim-gramado-mesas-toalha-branca", 2, "(o 5º garante cliente o ano todo)",
  ["20 pessoas = 5 mesas e 20 cadeiras.", "Quintal precisa de chão firme.", "Mesa na sombra.", "Retirada no dia seguinte.", "Churrasco acontece o ano todo."],
  "Manda pra quem faz churrasco.", False),
 ("FS", "Cinco coisas que ninguém te conta sobre o fim de semana de quem aluga mesas.", "entrega-cadeiras-picape-carretinha", 2, "(a 4ª ninguém lembra)",
  ["Sábado e domingo concentram as festas.", "Entrega na sexta à noite ou sábado cedo.", "Retirada no domingo à noite.", "Segunda é dia de lavar.", "A semana é pra divulgar."],
  "Salva e segue @lucrocommesas.", False),
 ("SL", "Cinco coisas que ninguém te conta sobre festa no salão.", "salao-tijolo-mesas-toalha-branca-girassol", 2, "(a 2ª evita dor de cabeça)",
  ["Pergunte o horário de acesso.", "Veja se tem escada ou elevador.", "Leve um carrinho de carga.", "Monte as mesas alinhadas.", "Combine quem desmonta."],
  "Salva pra sua próxima entrega.", False),
 ("DC", "Cinco coisas que ninguém te conta sobre decoradoras.", "festa-infantil-mesas-toalha-rosa-azul", 1, "(a 2ª enche a agenda)",
  ["Toda decoradora precisa de mesa e cadeira.", "Faça parceria com ela.", "Ofereça comissão por indicação.", "Mesa limpa valoriza a foto.", "A foto da festa vira propaganda."],
  "Manda pra uma decoradora.", False),
 ("PR", "Cinco coisas que ninguém te conta sobre o preço do aluguel.", "estoque-mesas-cadeiras-garagem-2", 2, "(a 4ª derruba muita gente)",
  ["Pesquise três concorrentes.", "Cobre a entrega à parte.", "Peça sinal na reserva.", "Não dê desconto de cara.", "Tabela clara passa confiança."],
  "O passo a passo tá no Método Mesa Alugada.", False),
 ("CA", "Cinco coisas que ninguém te conta sobre capa de cadeira.", "festa-jardim-capas-cadeira-laco-vermelho", 3, "(a 3ª aumenta o ticket)",
  ["Capa deixa a cadeira chique.", "Serve pra casamento e formatura.", "Pode ser alugada à parte.", "Lave e passe depois.", "Laço na cor do tema."],
  "Salva e segue @lucrocommesas.", False),
 ("PM", "Cinco coisas que ninguém te conta antes de comprar a primeira mesa.", "jogo-mesa-cinza-4-cadeiras", 2, "(a 4ª economiza)",
  ["Mesa quadrada é a mais pedida em festa de casa.", "Cada mesa leva quatro cadeiras.", "Teste se é firme.", "Compre em jogos.", "Branca combina com tudo."],
  "O passo a passo tá no Método Mesa Alugada.", False),
]

CTA_VENDA = "📘 Método Mesa Alugada: R$ 9,90, link na bio."


def main():
    out = "roteiros/lote_15-12"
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
        json.dump({"semente": n, "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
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
        if n % 2 == 0 or "Método" in cta:
            linhas.append(CTA_VENDA)
        linhas += ["", HASH]
        legendas[vid] = "\n".join(linhas)
    json.dump(legendas, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1)
    print(len(V), "roteiros")


if __name__ == "__main__":
    main()

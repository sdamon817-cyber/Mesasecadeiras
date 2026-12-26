#!/usr/bin/env python3
"""Lote 27-12 — temas minuciosos que geram interesse no negócio (pedido do Sr. Santos 20/12: "vamos vender").
Base: rodada 26/12 10h30 (métricas 26/12 00h57). 25/12 média 1.065/post: datas 2027 2.540, pronto antes do 1º cliente 1.267,
repor estoque 1.265, sem contrato 1.220. Famílias fortes: datas/agenda, contrato, estoque, clientes, preparação pra começar.
Capa clássica (caixa central, destaque amarelo), a das campeãs.
Temas novos: sinais de que dá pra começar agora (CTA), erros que fazem desistir, erros na capa de cadeira,
conferir antes de mandar o contrato (CTA), empresas que alugam mesas, peças pra comprar primeiro com pouco dinheiro,
festas que acontecem toda semana do ano, o que o cliente olha antes de fechar (CTA)."""
import json, os
B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
CTA1 = "📘 Contrato, orçamento e plano de 7 dias prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
CTA2 = "📘 Contrato, planilha de reservas e recibo prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
CTA3 = "📘 Mensagens prontas pra cada etapa do orçamento no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."
V = [
 ("L1", "Cinco sinais que ninguém te conta de que dá pra começar a alugar mesas agora.", "festa-quintal-grande-mesas-toalha-pink", "(o 2º é o mais forte)",
  [("Todo mês tem festa na sua rua.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Os conhecidos já te pedem cadeira emprestada.", "cadeiras-empilhadas-varanda"),
   ("Você tem espaço pra guardar o estoque.", "estoque-mesas-cadeiras-garagem"),
   ("Tem como levar as peças até o cliente.", "entrega-cadeiras-picape-carretinha"),
   ("Pouca gente aluga no seu bairro.", "festa-jardim-gramado-mesas-toalha-branca")],
  "Começa pequeno, mas começa certo.", "Quantos desses você já tem? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3", CTA1),
 ("L2", "Cinco erros que ninguém te conta que fazem quem aluga mesas desistir.", "estoque-cadeiras-empilhadas-deposito", "(o 1º é o mais comum)",
  [("Querer lucro alto já no primeiro mês.", "jogo-mesa-preta-4-cadeiras"),
   ("Parar de divulgar quando a agenda esvazia.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Cobrar barato e trabalhar no prejuízo.", "jogo-mesa-cinza-4-cadeiras"),
   ("Não guardar as peças do jeito certo.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Fazer tudo sem contrato e sem anotação.", "salao-aniversario-mesas-toalha-rosa")],
  "Quem ajusta, continua.", "Qual desses quase te fez desistir? Comenta o número 👇", "the_mountain-jazz-lounge-645579.mp3", None),
 ("L3", "Cinco erros que ninguém te conta na hora de escolher capa de cadeira.", "festa-jardim-capas-cadeira-laco-vermelho", "(o 3º é o mais caro)",
  [("Comprar capa que não serve na sua cadeira.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Escolher cor que só combina com uma festa.", "salao-decorado-azul-mesas-capas"),
   ("Comprar tecido que amassa e mancha fácil.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Não oferecer a capa junto no orçamento.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Esquecer de cobrar a lavagem.", "festa-jardim-capas-cadeira-laco-vermelho")],
  "Capa certa deixa a festa mais bonita.", "Qual desses você já cometeu? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3", None),
 ("L4", "Cinco coisas que ninguém te conta pra conferir antes de mandar o contrato.", "salao-tijolo-mesas-toalha-branca-girassol", "(a 4ª evita briga)",
  [("Nome completo e documento do cliente.", "jogo-mesa-preta-4-cadeiras"),
   ("Data, endereço e horário da festa.", "festa-infantil-salao-painel-baloes-rosa"),
   ("Quantidade de cada peça alugada.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("O que acontece se uma peça quebrar.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Valor total, sinal e data do restante.", "jogo-mesa-cinza-4-cadeiras")],
  "Contrato conferido, festa tranquila.", "Qual dessas você esquece de conferir? Comenta o número 👇", "blesksound-lo-fi-background-648361.mp3", CTA2),
 ("L5", "Cinco empresas que ninguém te conta que alugam mesas e cadeiras.", "cadeiras-numeradas-salao-evento", "(a 2ª aluga o ano todo)",
  [("Buffets que fazem festa em casa.", "festa-infantil-rosa-mesas-montadas"),
   ("Escolas em festa junina e formatura.", "cadeiras-numeradas-salao-evento"),
   ("Decoradoras que montam a festa toda.", "salao-decorado-azul-mesas-capas"),
   ("Salões de festa sem estoque próprio.", "salao-aniversario-mesas-toalha-rosa"),
   ("Lojas que fazem evento de lançamento.", "salao-festa-mesa-comprida-toalha-pink")],
  "Um cliente empresa aluga de novo.", "Qual dessas tem perto de você? Comenta o número 👇", "blesksound-gospel-649933.mp3", None),
 ("L6", "Cinco peças que ninguém te conta pra comprar primeiro com pouco dinheiro.", "estoque-mesas-cadeiras-empilhadas-quintal", "(a 1ª sai em toda festa)",
  [("Jogo de mesa com quatro cadeiras.", "jogo-mesa-preta-4-cadeiras"),
   ("Cadeiras a mais pra completar pedido.", "estoque-cadeiras-empilhadas-sala"),
   ("Toalhas de cor neutra.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Uma mesa comprida pro bolo e doces.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Algumas capas de cadeira pra oferecer.", "festa-jardim-mesas-capas-azul-marinho")],
  "O resto você compra com o que entrar.", "Qual dessas você compraria primeiro? Comenta o número 👇", "sub_clair-luxury-571903.mp3", None),
 ("L7", "Cinco festas que ninguém te conta que acontecem toda semana do ano.", "festa-jardim-mesas-amarelo", "(a 3ª quase ninguém lembra)",
  [("Aniversário de criança.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Churrasco de família no fim de semana.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Culto e evento de igreja.", "cadeiras-numeradas-salao-evento"),
   ("Chá de bebê e chá de panela.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Reunião de condomínio e de empresa.", "salao-tijolo-mesas-toalha-branca-girassol")],
  "Festa não tem temporada, tem agenda.", "Qual dessas mais tem no seu bairro? Comenta o número 👇", "blesksound-rap-beat-638268.mp3", None),
 ("L8", "Cinco coisas que ninguém te conta que o cliente olha antes de fechar.", "festa-jardim-gramado-mesas-toalha-branca", "(a 1ª decide tudo)",
  [("Foto real das suas peças montadas.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Se você responde rápido no WhatsApp.", "festa-infantil-rosa-mesas-montadas"),
   ("Orçamento claro, com tudo escrito.", "jogo-mesa-cinza-4-cadeiras"),
   ("Se as peças estão limpas e inteiras.", "estoque-cadeiras-empilhadas-varanda-telhado"),
   ("Se você manda contrato e recibo.", "salao-aniversario-mesas-toalha-rosa")],
  "O cliente fecha com quem passa confiança.", "Qual dessas você já mostra? Comenta o número 👇", "blesksound-american-football-633348.mp3", CTA3),
]
def main():
    out = "roteiros/lote_27-12"; os.makedirs(out, exist_ok=True); leg = {}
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

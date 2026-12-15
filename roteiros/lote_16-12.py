#!/usr/bin/env python3
"""Lote de 15 Reels para 16/12 (modo volume) — modelo vencedor "5 coisas que ninguém te conta".
Gera roteiros/lote_16-12/<id>.json (cenas) e roteiros/lote_16-12/legendas.json.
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
 ("P6", "Parte 6: cinco coisas que ninguém te conta sobre alugar mesas.", "estoque-cadeiras-empilhadas-deposito", 2, "(a 2ª evita prejuízo)",
  ["Anote cada reserva no mesmo dia.", "Confirme a festa na véspera.", "Tenha um ajudante pro fim de semana.", "Foto de festa montada vende mais que anúncio.", "Cliente satisfeito indica outro."],
  "Segue pra não perder a parte 7.", True),
 ("RV", "Cinco coisas que ninguém te conta sobre alugar mesas no Réveillon.", "estoque-mesas-cadeiras-empilhadas-quintal", 2, "(a 3ª pouca gente faz)",
  ["Reserva começa semanas antes.", "Muita festa é no quintal de casa.", "Combine a retirada no dia 1º.", "Cobre sinal na reserva.", "Quem reserva no Réveillon volta no ano."],
  "Salva e manda pra quem quer começar.", False),
 ("NT", "Cinco coisas que ninguém te conta sobre a festa de Natal.", "cadeiras-numeradas-salao-evento", 2, "(a 4ª salva a ceia)",
  ["Família grande não cabe na mesa de casa.", "Mesa comprida junta todo mundo.", "Toalha branca ou vermelha combina.", "Entregue no dia 24 cedo.", "Retire no dia 25 à tarde."],
  "Manda pra quem vai fazer a ceia.", False),
 ("CT", "Cinco coisas que ninguém te conta sobre o contrato de aluguel.", "estoque-mesas-cadeiras-garagem", 2, "(a 3ª te protege)",
  ["Escreva a quantidade de peças.", "Coloque data e horário.", "Combine o valor da avaria.", "Peça o documento do cliente.", "Os dois assinam."],
  "Salva pra usar no próximo aluguel.", False),
 ("CV", "Cinco coisas que ninguém te conta sobre festa com chuva.", "cadeiras-empilhadas-varanda", 2, "(a 1ª evita dor de cabeça)",
  ["Pergunte se tem área coberta.", "Leve uma lona extra.", "Seque as cadeiras antes de empilhar.", "Não deixe mesa no barro.", "Avise o cliente da previsão."],
  "Salva e segue @lucrocommesas.", False),
 ("IN", "Cinco jeitos que ninguém te conta de ganhar indicação.", "entrega-cadeiras-picape-carretinha", 2, "(o 5º funciona sempre)",
  ["Entregue no horário.", "Cadeira limpa e sem trinca.", "Mande mensagem depois da festa.", "Peça uma foto da festa.", "Peça a indicação na hora da retirada."],
  "Manda pra quem quer renda extra.", False),
 ("FM", "Cinco coisas que ninguém te conta sobre festa de formatura.", "estoque-cadeiras-empilhadas-sala", 2, "(a 2ª muita gente esquece)",
  ["Tem formatura de escolinha a faculdade.", "Fim de ano concentra as formaturas.", "Capa de cadeira valoriza a foto.", "Confirme o número de convidados.", "Entregue cedo no dia."],
  "Salva e segue @lucrocommesas.", False),
 ("DT", "Cinco datas que ninguém te conta que enchem a agenda de quem aluga mesas.", "estoque-cadeiras-empilhadas-varanda-telhado", 2, "(a 3ª é a mais esquecida)",
  ["Páscoa.", "Dia das Mães.", "Festa Junina.", "Dia das Crianças.", "Fim de ano."],
  "Salva esse calendário.", False),
 ("IG", "Cinco coisas que ninguém te conta sobre evento de igreja.", "cadeiras-brancas-empilhadas-parede-branca", 2, "(a 4ª vira cliente fixo)",
  ["Tem evento quase todo mês.", "Pedem muitas cadeiras de uma vez.", "Combine a entrega com o responsável.", "Um bom atendimento vira parceria.", "Os membros também fazem festa em casa."],
  "Manda pra quem é de igreja.", False),
 ("FT", "Cinco coisas que ninguém te conta sobre a foto que vende.", "estoque-cadeiras-coloridas-sala", 2, "(a 1ª muda tudo)",
  ["Foto de festa montada vende mais.", "Use luz do dia.", "Mostre o estoque organizado.", "Poste no status todo dia.", "Peça foto ao cliente depois da festa."],
  "Salva e segue @lucrocommesas.", False),
 ("AG", "Cinco coisas que ninguém te conta sobre a agenda de reservas.", "estoque-mesas-cadeiras-garagem-2", 2, "(a 2ª evita reserva dobrada)",
  ["Anote tudo num só lugar.", "Confira o estoque antes de confirmar.", "Separe entrega e retirada.", "Reserva só vale com sinal.", "Confirme na véspera."],
  "Salva pra organizar sua agenda.", False),
 ("IM", "Cinco imprevistos que ninguém te conta de quem aluga mesas.", "entrega-cadeiras-picape-carretinha", 2, "(o 4º acontece muito)",
  ["Cliente muda o endereço.", "Convidado a mais de última hora.", "Chuva no dia da festa.", "Cadeira volta suja.", "Retirada atrasa."],
  "Salva e segue @lucrocommesas.", False),
 ("EX", "Cinco coisas que ninguém te conta sobre aumentar o estoque.", "estoque-cadeiras-empilhadas-deposito", 2, "(a 1ª é a mais importante)",
  ["Compre quando a agenda pedir.", "Reinvista parte de cada aluguel.", "Compre do mesmo modelo.", "Prefira cadeira com selo do Inmetro.", "Compre em jogos de mesa e quatro cadeiras."],
  "O passo a passo tá no Método Mesa Alugada.", False),
 ("CF", "Cinco coisas que ninguém te conta sobre cliente fixo.", "estoque-mesas-cadeiras-empilhadas-quintal", 2, "(a 3ª fideliza)",
  ["Salve o contato de todo cliente.", "Lembre o aniversário do ano que vem.", "Ofereça a mesma toalha da última festa.", "Atenda rápido no WhatsApp.", "Cliente fixo indica a família toda."],
  "Manda pra quem quer começar.", False),
 ("CD", "Cinco coisas que ninguém te conta sobre festa em condomínio.", "cadeiras-numeradas-salao-evento", 2, "(a 2ª pega muita gente)",
  ["Salão de festa tem poucas cadeiras.", "Avise a portaria da entrega.", "Pergunte se tem elevador de carga.", "Respeite o horário do condomínio.", "Um condomínio tem muitos clientes."],
  "Salva e segue @lucrocommesas.", False),
]

CTA_VENDA = "📘 Método Mesa Alugada: R$ 9,90, link na bio."


def main():
    out = "roteiros/lote_16-12"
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

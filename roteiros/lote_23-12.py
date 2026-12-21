#!/usr/bin/env python3
"""Lote 23-12 — temas minuciosos que geram interesse no negócio (pedido do Sr. Santos 20/12: "vamos vender").
Famílias fortes (análise 15–19/12): contas/dinheiro, clientes/fechar orçamento, primeiro estoque, datas, erros.
Capa clássica (caixa central, destaque amarelo), a das campeãs. 3 de 8 com CTA de venda. Temas novos (21/12 20h30, análise 18–21/12: contrato 2.949, itens junto 2.115, clientes de janeiro 1.957, ferramentas prontas 1.780, orçamento 1.868, estoque demais 1.309): recibo, itens que o cliente esquece, clientes de fevereiro, Instagram, peças de retorno, modelos salvos, cliente que não volta, o que o orçamento precisa ter."""
import json, os
B = "banco-de-imagens/"
HASH = "#alugueldemesas #rendaextra #mesasecadeiras #empreendedorismo #negocioproprio"
V = [
 ("H1", "Cinco coisas que ninguém te conta que o recibo precisa ter.", "jogo-mesa-preta-4-cadeiras", "(a 4ª evita dor de cabeça)",
  [("Nome e telefone de quem alugou.", "salao-aniversario-mesas-toalha-rosa"),
   ("Quantas mesas e cadeiras foram.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("Data da entrega e da retirada.", "entrega-cadeiras-picape-carretinha"),
   ("Quanto foi pago e quanto falta.", "jogo-mesa-cinza-4-cadeiras"),
   ("Assinatura de quem recebeu.", "cadeiras-numeradas-salao-evento")],
  "Papel claro evita briga.", "Qual dessas falta no seu recibo? Comenta o número 👇", "the_mountain-jazz-lounge-645579.mp3",
  "📘 Modelo de contrato, recibo e mensagens prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
 ("H2", "Cinco itens que ninguém te conta que o cliente esquece de pedir.", "festa-jardim-capas-cadeira-laco-vermelho", "(o 3º quase todo mundo esquece)",
  [("Toalha pra todas as mesas.", "mesa-toalha-lilas-montada"),
   ("Capa e laço pras cadeiras.", "festa-jardim-mesas-capas-azul-marinho"),
   ("Mesa comprida pro bolo.", "salao-festa-mesa-comprida-toalha-pink"),
   ("Cadeiras a mais pra quem chega depois.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("Mesa de apoio pras bebidas.", "festa-quintal-grande-mesas-toalha-pink")],
  "Pergunta antes de fechar.", "Qual desses seu cliente mais esquece? Comenta o número 👇", "blesksound-lo-fi-background-648361.mp3", None),
 ("H3", "Cinco lugares que ninguém te conta onde estão os clientes de fevereiro.", "festa-infantil-salao-painel-baloes-rosa", "(o 2º quase ninguém lembra)",
  [("Mãe da festa de volta às aulas.", "festa-infantil-mesas-toalha-rosa-azul"),
   ("Bloquinho e festa de Carnaval do bairro.", "festa-jardim-mesas-amarelo"),
   ("Aniversário que ficou pra depois das férias.", "salao-aniversario-mesas-toalha-rosa"),
   ("Igreja com retiro e encontro.", "cadeiras-numeradas-salao-evento"),
   ("Família com churrasco de fim de semana.", "festa-quintal-mesas-brancas-baloes-coracao")],
  "Começa a falar com eles agora.", "Qual desses tem perto de você? Comenta o número 👇", "blesksound-american-football-633348.mp3", None),
 ("H4", "Cinco erros que ninguém te conta no Instagram de quem aluga mesas.", "salao-decorado-azul-mesas-capas", "(o 1º é o mais comum)",
  [("Postar só foto de cadeira empilhada.", "estoque-cadeiras-empilhadas-deposito"),
   ("Não mostrar a mesa montada na festa.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("Esconder a cidade onde você atende.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Não ter o WhatsApp na bio.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Sumir por semanas sem postar.", "estoque-mesas-cadeiras-garagem")],
  "Mostra a festa, não o depósito.", "Qual desses você já cometeu? Comenta o número 👇", "sub_clair-luxury-571903.mp3", None),
 ("H5", "Cinco peças que ninguém te conta que se pagam mais rápido.", "estoque-mesas-cadeiras-garagem-2", "(a 1ª quase todo mundo subestima)",
  [("A cadeira simples que sai em toda festa.", "cadeiras-brancas-empilhadas-parede-branca"),
   ("A mesa quadrada que junta e vira grande.", "jogo-mesa-cinza-4-cadeiras"),
   ("A toalha branca que combina com tudo.", "festa-jardim-gramado-mesas-toalha-branca"),
   ("A capa de cadeira que sobe o valor.", "festa-jardim-capas-cadeira-laco-vermelho"),
   ("A mesa comprida do bolo.", "salao-festa-mesa-comprida-toalha-pink")],
  "Começa pelo que mais sai.", "Qual dessas você compraria primeiro? Comenta o número 👇", "prettyjohn1-motivational-526517.mp3", None),
 ("H6", "Cinco modelos que ninguém te conta que você precisa ter salvos no celular.", "jogo-mesa-cinza-4-cadeiras", "(o 2º fecha mais)",
  [("Mensagem de boas-vindas pro cliente.", "salao-aniversario-mesas-toalha-rosa"),
   ("Orçamento com tudo que está incluso.", "festa-quintal-grande-mesas-toalha-pink"),
   ("Contrato pra mandar antes da reserva.", "cadeiras-numeradas-salao-evento"),
   ("Recibo do sinal e do restante.", "jogo-mesa-preta-4-cadeiras"),
   ("Mensagem pra pedir foto e indicação.", "festa-jardim-mesas-amarelo")],
  "Pronto na hora economiza venda.", "Qual desses você ainda não tem? Comenta o número 👇", "danyvin-this-is-luxury-real-estate-634726.mp3",
  "📘 Esses modelos já vêm prontos no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
 ("H7", "Cinco erros que ninguém te conta que fazem o cliente não voltar.", "festa-infantil-rosa-mesas-montadas", "(o 4º pouca gente percebe)",
  [("Chegar atrasado com as mesas.", "entrega-cadeiras-picape-carretinha"),
   ("Levar cadeira suja ou riscada.", "estoque-cadeiras-coloridas-sala"),
   ("Faltar peça no dia da festa.", "estoque-cadeiras-empilhadas-varanda-telhado"),
   ("Não mandar mensagem depois da festa.", "salao-tijolo-mesas-toalha-branca-girassol"),
   ("Cobrar diferente do combinado.", "jogo-mesa-preta-4-cadeiras")],
  "Cliente que volta vale ouro.", "Qual desses você já viu acontecer? Comenta o número 👇", "blesksound-rap-beat-638268.mp3", None),
 ("H8", "Cinco coisas que ninguém te conta que o orçamento precisa ter.", "festa-jardim-mesas-capas-azul-marinho", "(a 3ª evita desconto)",
  [("Data, horário e endereço da festa.", "festa-quintal-mesas-brancas-baloes-coracao"),
   ("Quantas peças e de que modelo.", "estoque-mesas-cadeiras-empilhadas-quintal"),
   ("O que está incluso no valor.", "festa-jardim-capas-cadeira-laco-vermelho"),
   ("Quanto é o sinal pra reservar.", "salao-aniversario-mesas-toalha-rosa"),
   ("Até quando o valor vale.", "festa-infantil-mesas-toalha-rosa-azul")],
  "Orçamento claro fecha mais.", "Qual dessas falta no seu orçamento? Comenta o número 👇", "blesksound-gospel-649933.mp3",
  "📘 Modelo de orçamento, contrato e planilha de preços no Método Mesa Alugada 2.0: R$ 9,90, pagamento único, garantia de 7 dias. Link na bio."),
]
def main():
    out = "roteiros/lote_23-12"; os.makedirs(out, exist_ok=True); leg = {}
    for n, (vid, capa, foto, gancho, itens, cta, perg, mus, venda) in enumerate(V):
        cenas = [{"foto": B + foto + ".jpg", "texto": capa, "destaque": 2, "dur": 3.0}]
        cenas += [{"foto": B + f + ".jpg", "texto": f"{i+1}. {it}", "destaque": 2, "dur": 2.3} for i, (it, f) in enumerate(itens)]
        cenas.append({"foto": B + foto + ".jpg", "texto": cta, "destaque": 2, "cor": "verde", "dur": 2.3})
        json.dump({"semente": 880 + n, "musica": mus, "cenas": cenas}, open(f"{out}/{vid}.json", "w"), ensure_ascii=False, indent=1)
        primeira = capa.replace("Cinco ", "5 ").rstrip(".")
        L = [f"{primeira} 👀 {gancho}"] + [f"{i+1}. {it.rstrip('.')}" for i, (it, _) in enumerate(itens)]
        L += ["", perg, "💾 Salva pra não esquecer", "📲 Manda pra quem quer renda extra", "👉 Siga @lucrocommesas pra mais"]
        if venda:
            L += [venda]
        L += ["", HASH]; leg[vid] = "\n".join(L)
    json.dump(leg, open(f"{out}/legendas.json", "w"), ensure_ascii=False, indent=1); print(len(V))
if __name__ == "__main__": main()

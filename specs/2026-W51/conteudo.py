"""Semana 2026-W51 (14/12 a 20/12/2026). Gera carrosseis.json e posts.json nesta pasta.

Mudança de 05/12 (humanizar): 4 carrosséis do agente (seg, qua, sex, dom), alternando claro e escuro.
Ter, qui e sáb são dias da equipe (roteiros no relatório da semana).

Teste da semana (um só): carrossel de dica curto, 5 slides (capa + 3 + fundador), na seg e na sex,
contra 7 slides nos carrosséis de dica das semanas anteriores (24 a 78 contas alcançadas).

Números reais (Supabase, contagem agregada de 13/12/2026, sem nomes): 22 inscritos, 10 estados,
17 cidades; 18 inscritos em 13 cidades que não são capital e 4 em 4 capitais.
Regiões: Sul 8 (SC 7, PR 1) · Sudeste 7 (MG 4, SP 2, ES 1) · Nordeste 4 (CE 3, PE 1) · Norte 2 (AM 1, PA 1) · Centro-Oeste 1 (GO 1).

Preço: R$ 34,90/mês nos 6 primeiros meses, depois R$ 74,90 (contexto do projeto de 02/12/2026,
o mesmo dos posts aprovados e publicados na semana de 07/12). O manual (seção 2) ainda diz R$ 35 e R$ 69,90.
"""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PRECO = "R$ 34,90/mês nos 6 primeiros meses, depois R$ 74,90"
CTA_TOPO = "Fotógrafo ou videomaker? Restam {vagas_restantes} vagas de fundador, link na bio."
CTA_FIM = "A inscrição de fundador leva 1 minuto, não pede cartão e nada é cobrado agora. Garanta a sua no link da bio."


def fundador(chamada):
    return {"tipo": "fundador", "chamada": chamada, "preco": PRECO}


def leg(*partes):
    return "\n\n".join(partes)


carrosseis = [
 # SEG 14/12 · claro · Dor do fotógrafo · 5 slides (teste)
 {"id": "2026-12-14-entrega-natal", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Dezembro", "titulo": "“Consegue me entregar *antes do Natal*?”",
   "sub": "Se essa pergunta já chegou, aqui vão 3 respostas prontas para copiar, sem prometer o que não dá."},
  {"tipo": "ponto", "num": "01", "titulo": "Dê o prazo real, por escrito",
   "texto": "“Consigo te entregar tudo até [data]. Se fechar comigo, esse prazo fica combinado por escrito.” Prazo escrito não vira discussão em janeiro."},
  {"tipo": "ponto", "num": "02", "titulo": "Ofereça uma prévia",
   "texto": "“Antes do Natal eu te mando uma prévia com algumas das melhores fotos. O restante chega até [data].” O cliente já tem o que mostrar, e a edição não sai atropelada."},
  {"tipo": "ponto", "num": "03", "titulo": "Pressa tem preço",
   "texto": "“Para entregar tudo antes do dia 24, consigo como entrega expressa, com um valor a mais.” Se nem assim der, diga já, não no dia 23."},
  fundador("No Showframe, o pedido chega pelo chat e a proposta sai com valor, data e sinal.")]},

 # QUA 16/12 · escuro · Fundador (prova social com números reais) · 5 slides
 {"id": "2026-12-16-fora-da-capital", "tema": "escuro", "slides": [
  {"tipo": "capa", "kicker": "Números reais", "titulo": "“Isso é só pra fotógrafo de *capital*?”",
   "sub": "Contamos as inscrições de fundador até 13/12/2026. Sem nomes, só os números."},
  {"tipo": "ponto", "num": "18", "titulo": "dos 22 fundadores são de fora das capitais",
   "texto": "Eles estão em 13 cidades que não são capital. Os outros 4 estão em 4 capitais."},
  {"tipo": "lista", "titulo": "Fundadores nas *5 regiões*", "itens": [
    {"rotulo": "8", "texto": "no Sul · SC 7, PR 1"},
    {"rotulo": "7", "texto": "no Sudeste · MG 4, SP 2, ES 1"},
    {"rotulo": "4", "texto": "no Nordeste · CE 3, PE 1"},
    {"rotulo": "2", "texto": "no Norte · AM 1, PA 1"},
    {"rotulo": "1", "texto": "no Centro-Oeste · GO 1"}],
   "nota": "Contagem das inscrições de fundador em 13/12/2026: 22 de 50, em 17 cidades."},
  {"tipo": "tela", "num": "Brasil inteiro", "titulo": "O cliente busca pela cidade do evento",
   "texto": "Quem contrata procura por cidade, estilo e tipo de evento, e chega no seu portfólio.", "tela": "busca"},
  fundador("Sua cidade pode entrar na lista. A inscrição leva 1 minuto e não pede cartão.")]},

 # SEX 18/12 · claro · Momento (fechar o ano) · 5 slides (teste)
 {"id": "2026-12-18-origem-clientes", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Fechando 2026", "titulo": "De onde veio *cada cliente* de 2026?",
   "sub": "Indicação, Instagram, WhatsApp, cliente que voltou. Uma lista simples mostra onde colocar energia em 2027."},
  {"tipo": "ponto", "num": "01", "titulo": "Liste os trabalhos do ano",
   "texto": "Abra a agenda, as conversas e os recebimentos. Anote cada trabalho de 2026: mês, tipo e valor."},
  {"tipo": "ponto", "num": "02", "titulo": "Anote de onde veio cada um",
   "texto": "Indicação, Instagram, WhatsApp, cliente que voltou ou outro canal. Depois some quanto cada origem trouxe no ano."},
  {"tipo": "ponto", "num": "03", "titulo": "Olhe os meses vazios",
   "texto": "Quais meses ficaram parados e de onde veio o pouco que entrou neles. É ali que 2027 precisa de mais de um canal."},
  fundador("Mais um canal para 2027: no Showframe, o cliente te encontra pela cidade do evento.")]},

 # DOM 20/12 · escuro · Fundador (conversão: o que o fundador ganha) · 7 slides
 {"id": "2026-12-20-vou-esperar", "tema": "escuro", "slides": [
  {"tipo": "capa", "kicker": "Vaga de fundador", "titulo": "“Vou esperar o app *lançar* pra ver.”",
   "sub": "Pode esperar. Só que algumas coisas existem só para os 50 fundadores."},
  {"tipo": "ponto", "num": "01", "titulo": "Selo dourado, para sempre",
   "texto": "O selo de Fundador fica no seu perfil, nos seus posts e no seu card da busca. Quem entra depois não tem."},
  {"tipo": "ponto", "num": "02", "titulo": "Na frente por 6 meses",
   "texto": "Nos 6 primeiros meses, os posts de fundador aparecem acima dos outros no feed e no Explorar."},
  {"tipo": "ponto", "num": "03", "titulo": "Destaque no lançamento",
   "texto": "Fundador ganha destaque no Explorar quando o app chegar, no início de 2027, e tem acesso antecipado à primeira versão."},
  {"tipo": "ponto", "num": "04", "titulo": "Preço de fundador",
   "texto": "R$ 34,90/mês nos 6 primeiros meses, depois R$ 74,90. A assinatura é feita no app, no lançamento, pela App Store ou Google Play."},
  {"tipo": "ponto", "num": "05", "titulo": "Inscrever não obriga a assinar",
   "texto": "A inscrição leva 1 minuto, não pede cartão e nada é cobrado agora. A assinatura só acontece no app, se você decidir assinar, e dá para cancelar quando quiser."},
  fundador("São 50 vagas, edição única. A inscrição só reserva a sua.")]},
]

posts = [
 {"id": "2026-12-14-entrega-natal", "data": "2026-12-14", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo",
  "titulo": "“Consegue me entregar antes do Natal?” 3 respostas",
  "legenda": leg("“Consegue me entregar antes do Natal?” 3 respostas prontas para copiar. 🎄\n" + CTA_TOPO,
                 "1. Dê o prazo real, por escrito, antes de fechar.\n2. Ofereça uma prévia antes do Natal e o restante numa data combinada.\n3. Pressa tem preço: entrega expressa, com valor a mais. Se nem assim der, diga já.",
                 "Prometer o que não dá é o jeito mais rápido de perder o cliente de 2027.",
                 "No Showframe, o pedido chega pelo chat e a proposta sai com valor, data e sinal. " + CTA_FIM),
  "hashtags": "#fotografo #videomaker #fimdeano #fotografodeeventos #showframe"},

 {"id": "2026-12-16-fora-da-capital", "data": "2026-12-16", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador",
  "titulo": "“Isso é só pra fotógrafo de capital?” 18 dos 22 fundadores não são",
  "legenda": leg("“Isso é só pra fotógrafo de capital?” Não: 18 dos 22 fundadores são de fora das capitais. 📍\n" + CTA_TOPO,
                 "Contagem das inscrições até 13/12, sem nomes:\n• 18 fundadores em 13 cidades que não são capital, 4 em capitais\n• Sul 8 · Sudeste 7 · Nordeste 4 · Norte 2 · Centro-Oeste 1",
                 "O Showframe funciona no Brasil inteiro: quem contrata procura pela cidade do evento.",
                 CTA_FIM),
  "hashtags": "#fotografo #videomaker #filmmaker #fotografodointerior #showframe"},

 {"id": "2026-12-18-origem-clientes", "data": "2026-12-18", "formato": "carrossel", "tema": "claro", "pilar": "Momento",
  "titulo": "De onde veio cada cliente de 2026?",
  "legenda": leg("De onde veio cada cliente de 2026? Antes de planejar 2027, vale descobrir. 📊\n" + CTA_TOPO,
                 "1. Liste os trabalhos do ano: mês, tipo e valor.\n2. Anote de onde veio cada um: indicação, Instagram, WhatsApp, cliente que voltou.\n3. Olhe os meses vazios e de onde veio o pouco que entrou neles.",
                 "Quem sabe de onde vem o cliente sabe onde colocar energia.",
                 "No Showframe, o cliente te encontra pela cidade do evento: mais um canal para 2027. " + CTA_FIM),
  "hashtags": "#fotografo #videomaker #planejamento2027 #vidadefotografo #showframe"},

 {"id": "2026-12-20-vou-esperar", "data": "2026-12-20", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador",
  "titulo": "“Vou esperar o app lançar pra ver.” O que só o fundador tem",
  "legenda": leg("“Vou esperar o app lançar pra ver.” Pode. Mas a vaga de fundador é edição única. 👇\n" + CTA_TOPO,
                 "Só os 50 fundadores têm:\n• Selo dourado de Fundador, para sempre\n• Posts acima dos outros no feed e no Explorar nos 6 primeiros meses\n• Destaque no Explorar no lançamento e acesso antecipado\n• " + PRECO,
                 "E inscrever não obriga a assinar: a assinatura só acontece no app, no lançamento, pela App Store ou Google Play, e dá para cancelar quando quiser.",
                 CTA_FIM),
  "hashtags": "#fotografo #videomaker #filmmaker #fotografodecasamento #showframe"},
]

json.dump(carrosseis, open(AQUI / "carrosseis.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(posts, open(AQUI / "posts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for p in posts:
    linha1 = p["legenda"].split("\n")[0]
    tags = p["hashtags"].split()
    assert len(tags) == 5 and "#showframe" in tags, p["id"]
    assert len(linha1) <= 125, (p["id"], len(linha1))
    assert "{vagas_restantes}" in p["legenda"], p["id"]
    assert "R$ 35" not in p["legenda"] and "69,90" not in p["legenda"], p["id"]
    print(p["id"], "| linha 1:", len(linha1), "| legenda:", len(p["legenda"]))
for c in carrosseis:
    assert c["slides"][-1]["tipo"] == "fundador", c["id"]

"""Semana 2026-W50 (07/12 a 13/12/2026) + 1 coringa. Gera carrosseis.json e posts.json nesta pasta.

Mudança de 05/12 (humanizar): 4 carrosséis do agente (seg, qua, sex, dom), alternando claro e escuro.
Ter, qui e sáb são dias da equipe (roteiros no relatório da semana).

Preço: R$ 34,90/mês nos 6 primeiros meses, depois R$ 74,90 (contexto do projeto de 02/12/2026).
O manual (seção 2) ainda diz R$ 35 e R$ 69,90: o Artur precisa confirmar antes de aprovar.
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
 {"id": "2026-12-07-data-ocupada", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Agenda de dezembro", "titulo": "“Essa data já está *fechada*.” E agora?",
   "sub": "Agenda lotada não precisa virar cliente perdido. 4 respostas prontas para copiar."},
  {"tipo": "ponto", "num": "01", "titulo": "Ofereça outra data, com um motivo",
   "texto": "“Nesse sábado já tenho casamento. Domingo de manhã eu consigo, e a luz cedo fica linda para ensaio.”"},
  {"tipo": "ponto", "num": "02", "titulo": "Indique alguém de confiança",
   "texto": "“Nesse dia não consigo, mas confio no trabalho de um colega e posso te passar o contato.” Quem indica também é lembrado."},
  {"tipo": "ponto", "num": "03", "titulo": "Abra uma lista de espera",
   "texto": "“Se essa data abrir, você é a primeira pessoa que eu chamo.” Anote nome, data e o que a pessoa quer. Cancelamento acontece."},
  {"tipo": "ponto", "num": "04", "titulo": "Venda o depois",
   "texto": "“No evento eu não consigo, mas posso fazer os retratos de vocês na semana seguinte.” Um ensaio curto também é trabalho."},
  {"tipo": "tela", "num": "05", "titulo": "Responda já sabendo o que está livre",
   "texto": "No Showframe, a data entra na agenda sozinha quando o cliente aceita a proposta.", "tela": "agenda"},
  fundador("No Showframe, o cliente te encontra pela cidade do evento e pede orçamento pelo chat.")]},

 {"id": "2026-12-09-fundadores-estados", "tema": "escuro", "slides": [
  {"tipo": "capa", "kicker": "Números reais", "titulo": "Já tem fundador em *10 estados*. O seu está na lista?",
   "sub": "Inscrições de fundador até 06/12/2026. Sem nomes, só a contagem."},
  {"tipo": "lista", "titulo": "Onde estão os *22*", "itens": [
    {"rotulo": "SC", "texto": "7 fundadores"},
    {"rotulo": "MG", "texto": "4 fundadores"},
    {"rotulo": "CE", "texto": "3 fundadores"},
    {"rotulo": "SP", "texto": "2 fundadores"},
    {"rotulo": "+6", "texto": "AM, ES, GO, PA, PE e PR, com 1 cada"}],
   "nota": "Contagem das inscrições de fundador em 06/12/2026."},
  {"tipo": "lista", "titulo": "O que eles *fazem*", "itens": [
    {"rotulo": "13", "texto": "fazem foto e vídeo"},
    {"rotulo": "5", "texto": "fazem vídeo"},
    {"rotulo": "4", "texto": "fazem foto"}],
   "nota": "São 17 cidades diferentes."},
  {"tipo": "ponto", "num": "17", "titulo": "estados ainda sem nenhum fundador",
   "texto": "Rio de Janeiro, Bahia, Rio Grande do Sul, Distrito Federal e mais 13. Se você é de um deles, pode ser o primeiro fundador do seu estado."},
  {"tipo": "ponto", "num": "50", "titulo": "vagas, edição única",
   "texto": "O cliente busca pela cidade do evento. Fundador tem selo dourado no perfil e posts acima dos outros no feed e no Explorar nos 6 primeiros meses."},
  fundador("Leva 1 minuto e não pede cartão. Seu estado pode ser o próximo da lista.")]},

 {"id": "2026-12-11-backup-fim-de-ano", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Fim de ano", "titulo": "“O HD *não liga* mais.”",
   "sub": "A frase que nenhum fotógrafo quer dizer. Checklist de backup para fechar 2026."},
  {"tipo": "ponto", "num": "01", "titulo": "Junte 2026 num lugar só",
   "texto": "Cartões esquecidos, pastas no notebook, HD da mochila. Antes de organizar, descubra onde está tudo."},
  {"tipo": "ponto", "num": "3·2·1", "titulo": "3 cópias, 2 mídias, 1 fora de casa",
   "texto": "Por exemplo: o HD de trabalho, um HD de cópia e uma nuvem. Se um falhar, o trabalho continua existindo."},
  {"tipo": "ponto", "num": "03", "titulo": "Nome que você acha em segundos",
   "texto": "Data, tipo de trabalho e cliente:\n2026-12-12_casamento_sobrenome\nDaqui a dois anos, o cliente pode pedir de novo."},
  {"tipo": "ponto", "num": "04", "titulo": "Formate o cartão só depois de conferir",
   "texto": "Abra a cópia, veja se as fotos abrem e só então formate. Cartão formatado com cópia ruim é trabalho perdido."},
  {"tipo": "ponto", "num": "05", "titulo": "Anote até quando você guarda",
   "texto": "Se você prometeu guardar os arquivos por um tempo, anote a data. Se nunca combinou, decida agora e avise o cliente."},
  fundador("Comece 2027 organizado: portfólio, serviços e preços num perfil só, no Showframe.")]},

 {"id": "2026-12-13-depois-da-inscricao", "tema": "escuro", "slides": [
  {"tipo": "capa", "kicker": "Fundador", "titulo": "“Me inscrevi. *E agora?*”",
   "sub": "O caminho da vaga de fundador, da inscrição ao lançamento."},
  {"tipo": "ponto", "num": "01", "titulo": "Hoje: 1 minuto no site",
   "texto": "Você se inscreve em showframe.com.br. Não pede cartão e nada é cobrado. Sua vaga fica reservada entre os 50."},
  {"tipo": "ponto", "num": "02", "titulo": "Antes do lançamento",
   "texto": "Fundador fica sabendo antes de todo mundo e tem acesso antecipado à primeira versão do app."},
  {"tipo": "ponto", "num": "03", "titulo": "No lançamento, no início de 2027",
   "texto": "A assinatura é feita no app, pela App Store ou Google Play, se você quiser seguir: " + PRECO + "."},
  {"tipo": "ponto", "num": "04", "titulo": "Nos 6 primeiros meses",
   "texto": "Seus posts aparecem acima dos outros no feed e no Explorar. E fundador tem destaque no Explorar no lançamento."},
  {"tipo": "ponto", "num": "05", "titulo": "Para sempre",
   "texto": "Selo dourado de Fundador no perfil, nos posts e no card da busca. E dá para cancelar quando quiser, nos ajustes da loja."},
  fundador("São só 50 vagas, edição única. Leva 1 minuto.")]},

 # ---- coringa ----
 {"id": "coringa-checklist-evento", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Dia do evento", "titulo": "“Esqueci a bateria *reserva*.” Nunca mais.",
   "sub": "Checklist para revisar na véspera de todo trabalho."},
  {"tipo": "lista", "titulo": "Na *véspera*", "itens": [
    {"rotulo": "Baterias", "texto": "Todas carregadas, inclusive as reservas"},
    {"rotulo": "Cartões", "texto": "Vazios, só depois de conferir o backup do último trabalho"},
    {"rotulo": "Lentes", "texto": "Limpas, e o sensor também"},
    {"rotulo": "Roteiro", "texto": "Horários, endereço e o contato de quem organiza"}]},
  {"tipo": "lista", "titulo": "Na *bolsa*", "itens": [
    {"rotulo": "Plano B", "texto": "Segundo corpo ou câmera reserva"},
    {"rotulo": "Extras", "texto": "Cartões, baterias e pilhas do flash"},
    {"rotulo": "Cuidado", "texto": "Pano de limpeza, carregador e capa de chuva"},
    {"rotulo": "Você", "texto": "Água, lanche e roupa confortável"}]},
  {"tipo": "lista", "titulo": "No *dia*", "itens": [
    {"rotulo": "Chegada", "texto": "Chegue cedo, veja o local e teste a luz"},
    {"rotulo": "Momentos", "texto": "Combine os principais com quem organiza"},
    {"rotulo": "Plano B", "texto": "Chuva, atraso, mudança de local: o que acontece fica combinado antes com o cliente"}],
   "nota": "Ninguém decide bem na correria."},
  fundador("No Showframe, o pedido chega pelo chat com data e local, e a data entra na agenda quando o cliente aceita.")]},
]

posts = [
 {"id": "2026-12-07-data-ocupada", "data": "2026-12-07", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo",
  "titulo": "“Essa data já está fechada.” E agora?",
  "legenda": leg("“Essa data já está fechada.” Não precisa perder o cliente. 📅\n" + CTA_TOPO,
                 "4 respostas para copiar quando a agenda lotar:\n1. Ofereça outra data, com um motivo.\n2. Indique um colega de confiança.\n3. Abra uma lista de espera: cancelamento acontece.\n4. Venda o depois: um ensaio curto na semana seguinte.",
                 "Quem não fecha hoje pode fechar depois, se sair bem atendido.",
                 "No Showframe, a data entra na agenda sozinha quando o cliente aceita a proposta. " + CTA_FIM),
  "hashtags": "#fotografo #videomaker #agendacheia #fotografodecasamento #showframe"},

 {"id": "2026-12-09-fundadores-estados", "data": "2026-12-09", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador",
  "titulo": "Já tem fundador em 10 estados. O seu está na lista?",
  "legenda": leg("Já tem fundador do Showframe em 10 estados. O seu está na lista? 🗺️\n" + CTA_TOPO,
                 "Até 06/12, eram 22 inscritos de 17 cidades:\n• SC 7 · MG 4 · CE 3 · SP 2\n• AM, ES, GO, PA, PE e PR, com 1 cada\n13 fazem foto e vídeo, 5 fazem vídeo e 4 fazem foto.",
                 "Até 06/12, Rio de Janeiro, Bahia, Rio Grande do Sul e Distrito Federal ainda não tinham nenhum fundador.",
                 CTA_FIM),
  "hashtags": "#fotografo #videomaker #filmmaker #fotografiadecasamento #showframe"},

 {"id": "2026-12-11-backup-fim-de-ano", "data": "2026-12-11", "formato": "carrossel", "tema": "claro", "pilar": "Momento",
  "titulo": "“O HD não liga mais.” Checklist de backup para fechar 2026",
  "legenda": leg("“O HD não liga mais.” Feche 2026 sem passar por isso. 💾\n" + CTA_TOPO,
                 "Checklist de backup de fim de ano:\n1. Junte tudo de 2026 num lugar só.\n2. Regra 3-2-1: 3 cópias, 2 tipos de mídia, 1 fora de casa.\n3. Nomeie com data, tipo de trabalho e cliente.\n4. Formate o cartão só depois de abrir a cópia.\n5. Anote até quando você prometeu guardar os arquivos.",
                 "No Showframe, portfólio, serviços e preços ficam num perfil só. " + CTA_FIM),
  "hashtags": "#fotografo #videomaker #backup #vidadefotografo #showframe"},

 {"id": "2026-12-13-depois-da-inscricao", "data": "2026-12-13", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador",
  "titulo": "“Me inscrevi. E agora?” O caminho da vaga de fundador",
  "legenda": leg("“Me inscrevi. E agora?” O caminho da vaga de fundador. 👇\n" + CTA_TOPO,
                 "• Hoje: inscrição em 1 minuto no site, sem cartão. Nada é cobrado.\n• Antes do lançamento: você fica sabendo antes de todo mundo e tem acesso antecipado.\n• No lançamento, no início de 2027: assinatura no app, pela App Store ou Google Play. " + PRECO + ".\n• Nos 6 primeiros meses: seus posts acima dos outros no feed e no Explorar.\n• Para sempre: selo dourado de Fundador. Dá para cancelar quando quiser, nos ajustes da loja.",
                 "São só 50 vagas, edição única. Garanta a sua no link da bio."),
  "hashtags": "#fotografo #videomaker #filmmaker #fotografiaprofissional #showframe"},

 {"id": "coringa-checklist-evento", "data": None, "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo", "coringa": True,
  "titulo": "“Esqueci a bateria reserva.” Checklist da véspera",
  "legenda": leg("“Esqueci a bateria reserva.” Checklist para isso nunca mais acontecer. 📋\n" + CTA_TOPO,
                 "Na véspera: baterias carregadas, cartões vazios (só depois do backup), lentes limpas e o roteiro com horários e contato.\nNa bolsa: câmera reserva, cartões e baterias extras, pano, carregador, capa de chuva, água e lanche.\nNo dia: chegue antes, ache a luz e combine o plano B com o cliente.",
                 "No Showframe, o pedido chega pelo chat e a data entra na agenda quando o cliente aceita a proposta. " + CTA_FIM),
  "hashtags": "#fotografo #videomaker #fotografodeeventos #vidadefotografo #showframe"},
]

json.dump(carrosseis, open(AQUI / "carrosseis.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(posts, open(AQUI / "posts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for p in posts:
    linha1 = p["legenda"].split("\n")[0]
    tags = p["hashtags"].split()
    assert len(tags) == 5 and "#showframe" in tags, p["id"]
    assert len(linha1) <= 125, (p["id"], len(linha1))
    assert "{vagas_restantes}" in p["legenda"], p["id"]
    print(p["id"], "| linha 1:", len(linha1), "| legenda:", len(p["legenda"]))

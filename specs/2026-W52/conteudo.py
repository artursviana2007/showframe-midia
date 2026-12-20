"""Semana 2026-W52 (21/12 a 27/12/2026). Gera carrosseis.json e posts.json nesta pasta.

4 carrosséis do agente (seg, qua, sex, dom), alternando claro e escuro. Ter, qui e sáb são dias da equipe.
Seg e qua são atemporais de propósito: a equipe planejou Reels para 21 e 23/12; se eles forem ao ar,
estes dois posts passam para a semana seguinte sem mexer na arte.

Teste da semana: nenhum novo. Repete o carrossel curto (5 slides) para fechar o teste da semana 51,
que ficou com uma leitura só (36 contas em 14/12).

Números reais (Supabase, contagem agregada de 20/12/2026, sem nomes): 22 inscritos de 50.
O que cada um marcou na inscrição: 13 foto e vídeo, 5 só vídeo, 4 só foto (18 trabalham com vídeo).

Preço (manual, seção 2): R$ 34,90/mês nos 6 primeiros meses, depois R$ 74,90.
Conta do slide "R$ 240": (74,90 - 34,90) x 6 = 240,00.

Coringas "portfolio" e "pos-entrega": mesmos slides, com o preço novo no slide final e legenda com uma ação só.

Revisão de 20/12/2026, à noite (decisões do Artur depois do diagnóstico da Zimm):
- teste de 4 semanas com 3 posts no feed por semana: o agente faz seg (dor) e qua (prova real);
  sex 25/12 e dom 27/12 ficam fora do plano (reserva).
- chamada dos posts do agente: "Manda FUNDADOR no direct" (legenda e slide final).
- "inscrição grátis" sai: o slide final diz "Sem cobrança na inscrição".
"""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PRECO = "R$ 34,90/mês nos 6 primeiros meses, depois R$ 74,90"
CTA_TOPO = "Fotógrafo ou videomaker? Restam {vagas_restantes} vagas de fundador. Manda FUNDADOR no direct."
CTA_FIM = "Manda FUNDADOR no direct que a gente te explica e passa o link. A inscrição leva 1 minuto, não pede cartão e nada é cobrado agora."


def fundador(chamada):
    return {"tipo": "fundador", "chamada": chamada, "preco": PRECO, "cta": ["Manda FUNDADOR", "no direct"]}


def leg(*partes):
    return "\n\n".join(partes)


carrosseis = [
 # SEG 21/12 · claro · Dor do fotógrafo · 5 slides
 {"id": "2026-12-21-cliente-sumiu", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Cliente sumido", "titulo": "“Vou ver aqui em casa e te *falo*.”",
   "sub": "E nunca mais respondeu. 3 mensagens para copiar e retomar a conversa sem parecer cobrança."},
  {"tipo": "ponto", "num": "01", "titulo": "Depois de 2 dias, ajude a decidir",
   "texto": "“Oi, [nome]! Conseguiram conversar? Se ficou alguma dúvida no orçamento, me fala que eu explico por aqui.” Curta, gentil e sem pressão."},
  {"tipo": "ponto", "num": "02", "titulo": "Depois de 1 semana, dê um prazo",
   "texto": "“[Nome], sua data ainda está livre. Consigo segurar até [dia]. Depois disso, abro para outros pedidos.” Só mande se for verdade: prazo falso queima a confiança."},
  {"tipo": "ponto", "num": "03", "titulo": "Por último, deixe a porta aberta",
   "texto": "“Imagino que vocês tenham seguido por outro caminho, e tudo bem! Se precisar para outro evento, é só me chamar.” Depois disso, pare de insistir. A conversa termina bem."},
  fundador("No Showframe, o cliente aceita, recusa ou faz uma contraproposta no próprio chat.")]},

 # QUA 23/12 · escuro · Fundador (prova social com números reais) · 5 slides
 {"id": "2026-12-23-so-filmo", "tema": "escuro", "slides": [
  {"tipo": "capa", "kicker": "Números reais", "titulo": "“Eu só *filmo*. Tem lugar pra mim?”",
   "sub": "Contamos o que cada fundador marcou na inscrição, até 20/12/2026. Sem nomes, só os números."},
  {"tipo": "ponto", "num": "18", "titulo": "dos 22 fundadores trabalham com vídeo",
   "texto": "É o que cada um marcou na inscrição. Quem só fotografa é a menor parte do grupo."},
  {"tipo": "lista", "titulo": "O que os 22 *fazem*", "itens": [
    {"rotulo": "13 fazem", "texto": "Foto e vídeo"},
    {"rotulo": "5 fazem", "texto": "Só vídeo"},
    {"rotulo": "4 fazem", "texto": "Só foto"}],
   "nota": "Inscrições de fundador em 20/12/2026: 22 de 50, em 10 estados."},
  {"tipo": "lista", "titulo": "No seu perfil, o cliente *encontra*", "itens": [
    {"rotulo": "Portfólio", "texto": "Seus trabalhos, com a sua cara."},
    {"rotulo": "Serviços", "texto": "O que você faz e o que inclui."},
    {"rotulo": "Preços", "texto": "Quanto custa, logo de cara."},
    {"rotulo": "Avaliações", "texto": "De quem já te contratou."}],
   "nota": "Ele chega pela busca: cidade do evento, estilo e tipo de evento."},
  fundador("Filma, fotografa ou faz os dois? A inscrição leva 1 minuto e não pede cartão.")]},

 # SEX 25/12 · claro · Momento (Natal) · 6 slides
 {"id": "2026-12-25-cade-voce-na-foto", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Natal", "titulo": "“Cadê *você* na foto da família?”",
   "sub": "“Eu tava fotografando.” Todo ano é igual. 4 jeitos de sair de trás da câmera ainda hoje."},
  {"tipo": "ponto", "num": "01", "titulo": "Temporizador e uma estante",
   "texto": "Apoie a câmera ou o celular em algo firme, na altura dos olhos. Ligue o temporizador de 10 segundos e faça várias seguidas: alguém sempre pisca."},
  {"tipo": "ponto", "num": "02", "titulo": "Deixe pronto e entregue a câmera",
   "texto": "Acerte luz, foco e enquadramento. Passe para alguém e peça uma coisa só: “aperta várias vezes, sem sair do lugar”."},
  {"tipo": "ponto", "num": "03", "titulo": "Deixe o celular filmando",
   "texto": "Apoiado num canto da mesa, por alguns minutos. Você conversa, ri e esquece que ele está ali. Depois é só separar os melhores trechos."},
  {"tipo": "ponto", "num": "04", "titulo": "Troque de lugar",
   "texto": "Você faz uma foto de todo mundo. Na seguinte, alguém sai e você entra. Não precisa ficar perfeita. Precisa ter você."},
  fundador("Hoje é dia de família. Quando sobrar 1 minuto, manda FUNDADOR no direct.")]},

 # DOM 27/12 · escuro · Fundador (conversão: as vagas que restam) · 6 slides
 {"id": "2026-12-27-em-janeiro-eu-resolvo", "tema": "escuro", "slides": [
  {"tipo": "capa", "kicker": "Último domingo de 2026", "titulo": "“Em *janeiro* eu resolvo isso.”",
   "sub": "Portfólio, preço, agenda. A lista de janeiro já está cheia. Este item dá para riscar hoje."},
  {"tipo": "ponto", "num": "1 min", "titulo": "É o tempo da inscrição",
   "texto": "Nome, contato, cidade e o que você faz. Não pede cartão e não tem cobrança na inscrição."},
  {"tipo": "ponto", "num": "50", "titulo": "vagas, edição única",
   "texto": "Em 20/12, 22 já estavam ocupadas. Depois da 50ª, a inscrição no site vira lista de espera."},
  {"tipo": "ponto", "num": "R$ 240", "titulo": "a menos em 6 meses",
   "texto": "O plano Pro custa R$ 74,90/mês. Fundador paga R$ 34,90/mês nos 6 primeiros meses, depois R$ 74,90. A assinatura só acontece no app, no lançamento, se você quiser."},
  {"tipo": "ponto", "num": "2027", "titulo": "O app chega no início do ano",
   "texto": "Fundador fica sabendo antes do público e tem acesso antecipado à primeira versão."},
  fundador("Um item a menos na lista de janeiro. A inscrição só reserva a sua vaga.")]},

 # ---- coringas com o preço novo ----
 {"id": "coringa-portfolio", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Portfólio", "titulo": "O que colocar no portfólio *(e o que tirar)*", "sub": "Seu portfólio atrai o tipo de trabalho que ele mostra."},
  {"tipo": "ponto", "num": "01", "titulo": "Tire as fotos repetidas", "texto": "Dez fotos parecidas do mesmo evento cansam. Fique com as duas ou três melhores de cada trabalho."},
  {"tipo": "ponto", "num": "02", "titulo": "Tire o que você não quer mais fazer", "texto": "Se não quer mais fotografar aniversário infantil, não mostre aniversário infantil."},
  {"tipo": "ponto", "num": "03", "titulo": "Coloque o melhor primeiro", "texto": "A primeira linha decide se a pessoa continua olhando. Comece pelo trabalho mais forte."},
  {"tipo": "ponto", "num": "04", "titulo": "Coloque o contexto", "texto": "Tipo de evento, cidade e um detalhe da história. O cliente se imagina ali."},
  {"tipo": "tela", "num": "05", "titulo": "Mostre um trabalho inteiro", "texto": "Do começo ao fim de um evento. Mostra que você entrega o dia todo, não só a foto boa.", "tela": "perfil"},
  fundador("No Showframe, o portfólio fica junto dos serviços, preços e avaliações, num perfil só.")]},
 {"id": "coringa-pos-entrega", "tema": "escuro", "slides": [
  {"tipo": "capa", "kicker": "Pós-entrega", "titulo": "Entregou o trabalho? Mande *estas 5 coisas*", "sub": "É aqui que nasce a próxima indicação."},
  {"tipo": "ponto", "num": "01", "titulo": "Um obrigado de verdade", "texto": "Curto e pessoal. Cite um momento do dia que você lembra."},
  {"tipo": "ponto", "num": "02", "titulo": "Como baixar e guardar", "texto": "Explique o link e o prazo, e peça para salvar em mais de um lugar."},
  {"tipo": "ponto", "num": "03", "titulo": "Um pedido de avaliação", "texto": "Com o link pronto. Quanto mais fácil, mais gente avalia."},
  {"tipo": "ponto", "num": "04", "titulo": "Um pedido de indicação", "texto": "“Se alguém perguntar por fotógrafo, pode passar meu contato.” Simples assim."},
  {"tipo": "ponto", "num": "05", "titulo": "Um lembrete para o futuro", "texto": "Aniversário de casamento, gestação, formatura. Anote a data e chame de novo."},
  fundador("No Showframe, o cliente avalia depois da entrega e a nota aparece no seu perfil.")]},
]

posts = [
 {"id": "2026-12-21-cliente-sumiu", "data": "2026-12-21", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo",
  "titulo": "“Vou ver aqui em casa e te falo.” 3 mensagens para o cliente que sumiu",
  "legenda": leg("“Vou ver aqui em casa e te falo.” E sumiu. 3 mensagens para copiar e retomar a conversa. 💬\n" + CTA_TOPO,
                 "1. Depois de 2 dias: pergunte se ficou alguma dúvida no orçamento.\n2. Depois de 1 semana: diga até quando você segura a data (só se for verdade).\n3. Por último: deixe a porta aberta e pare de insistir.",
                 "Retomar não é cobrar. Às vezes a pessoa só se perdeu na correria.",
                 "No Showframe, a proposta vai pelo chat, e o cliente aceita, recusa ou faz uma contraproposta ali mesmo. " + CTA_FIM),
  "hashtags": "#fotografo #videomaker #atendimentoaocliente #fotografodecasamento #showframe"},

 {"id": "2026-12-23-so-filmo", "data": "2026-12-23", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador",
  "titulo": "“Eu só filmo. Tem lugar pra mim?” 18 dos 22 fundadores trabalham com vídeo",
  "legenda": leg("“Eu só filmo. Tem lugar pra mim?” Tem: 18 dos 22 fundadores trabalham com vídeo. 🎥\n" + CTA_TOPO,
                 "O que cada um marcou na inscrição, até 20/12, sem nomes:\n• 13 fazem foto e vídeo\n• 5 só filmam\n• 4 só fotografam",
                 "No Showframe, o cliente procura pela cidade do evento, pelo estilo e pelo tipo de evento, e encontra portfólio, serviços, preços e avaliações num perfil só.",
                 CTA_FIM),
  "hashtags": "#videomaker #filmmaker #fotografo #videodecasamento #showframe"},

 {"id": "2026-12-25-cade-voce-na-foto", "data": "2026-12-25", "formato": "carrossel", "tema": "claro", "pilar": "Momento",
  "titulo": "“Cadê você na foto da família?” 4 jeitos de aparecer hoje",
  "legenda": leg("“Cadê você na foto da família?” “Eu tava fotografando.” Hoje não. 🎄\n" + CTA_TOPO,
                 "4 jeitos de sair de trás da câmera:\n1. Temporizador de 10 segundos e a câmera apoiada numa estante.\n2. Deixe tudo pronto e entregue a câmera: “aperta várias vezes, sem sair do lugar”.\n3. Celular apoiado na mesa, filmando por alguns minutos.\n4. Troque de lugar uma vez: alguém sai, você entra.",
                 "Ainda dá tempo hoje. E vale para a virada também. Feliz Natal da equipe Showframe!",
                 CTA_FIM),
  "hashtags": "#fotografo #videomaker #natal #vidadefotografo #showframe"},

 {"id": "2026-12-27-em-janeiro-eu-resolvo", "data": "2026-12-27", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador",
  "titulo": "“Em janeiro eu resolvo isso.” A vaga de fundador leva 1 minuto",
  "legenda": leg("“Em janeiro eu resolvo isso.” A vaga de fundador dá para resolver hoje, em 1 minuto. ✅\n" + CTA_TOPO,
                 "• São 50 vagas, edição única. Depois da última, a inscrição vira lista de espera.\n• Fundador paga " + PRECO + ". São R$ 240 a menos em 6 meses de Pro.\n• A assinatura só acontece no app, no lançamento, no início de 2027, pela App Store ou Google Play. Dá para cancelar quando quiser.",
                 "Um item a menos na lista de janeiro.",
                 CTA_FIM),
  "hashtags": "#fotografo #videomaker #filmmaker #planejamento2027 #showframe"},

 {"id": "coringa-portfolio", "data": None, "coringa": True, "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo",
  "titulo": "O que colocar no portfólio (e o que tirar)",
  "legenda": leg("Seu portfólio atrai o tipo de trabalho que ele mostra. O que colocar e o que tirar. 📸\n" + CTA_TOPO,
                 "Tire: fotos repetidas e o tipo de trabalho que você não quer mais fazer.\nColoque: o melhor primeiro, o contexto (evento, cidade, história) e pelo menos um trabalho inteiro, do começo ao fim.",
                 "No Showframe, o portfólio fica junto dos serviços, preços e avaliações, num perfil só. " + CTA_FIM),
  "hashtags": "#fotografo #videomaker #portfoliofotografico #fotografiaprofissional #showframe"},

 {"id": "coringa-pos-entrega", "data": None, "coringa": True, "formato": "carrossel", "tema": "escuro", "pilar": "Dor do fotógrafo",
  "titulo": "Entregou o trabalho? Mande estas 5 coisas",
  "legenda": leg("Entregou o trabalho? É aqui que nasce a próxima indicação. ✨\n" + CTA_TOPO,
                 "Mande estas 5 coisas:\n1. Um obrigado de verdade, citando um momento do dia\n2. Como baixar e guardar os arquivos\n3. Um pedido de avaliação, com o link pronto\n4. Um pedido de indicação\n5. Um lembrete para o futuro (aniversário, gestação, formatura)",
                 "No Showframe, o cliente avalia depois da entrega e a nota aparece no seu perfil. " + CTA_FIM),
  "hashtags": "#fotografo #videomaker #atendimentoaocliente #vidadefotografo #showframe"},
]

json.dump(carrosseis, open(AQUI / "carrosseis.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(posts, open(AQUI / "posts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for p in posts:
    linha1 = p["legenda"].split("\n")[0]
    tags = p["hashtags"].split()
    assert len(tags) == 5 and "#showframe" in tags, p["id"]
    assert len(linha1) <= 125, (p["id"], len(linha1))
    assert "{vagas_restantes}" in p["legenda"], p["id"]
    assert "link da bio" not in p["legenda"] and "link na bio" not in p["legenda"] and "grátis" not in p["legenda"], p["id"]
    assert p["legenda"].count("Manda FUNDADOR no direct") == 2, p["id"]
    print(p["id"], "| linha 1:", len(linha1), "| legenda:", len(p["legenda"]))
for c in carrosseis:
    assert c["slides"][-1]["tipo"] == "fundador", c["id"]
txt = json.dumps([carrosseis, posts], ensure_ascii=False)
assert "R$ 35" not in txt and "69,90" not in txt
for parte in txt.split("R$ 34,90")[1:]:  # preço sempre completo
    assert parte.startswith("/mês nos 6 primeiros meses, depois R$ 74,90"), parte[:60]

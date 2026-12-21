"""Semana 2026-W52 (21/12 a 27/12/2026). Gera carrosseis.json e posts.json nesta pasta.

Versão de 20/12/2026, 21h30: refeita pelo agente a pedido do Artur, com os números da semana de 14 a 20/12
e o diagnóstico de perfil da Zimm. Não há mais equipe de marketing: só o Artur e o agente.

Plano (teste da Zimm, semana 1 de 4): 3 posts no feed, cada um com uma função, todos às 20h40.
- seg 21/12 · claro · Série do João, capítulo 1 "E quanto fica?" (a saída do capítulo 0: calculadora de preço e proposta).
- qua 23/12 · escuro · prova real: "Eu só filmo. Tem lugar pra mim?" (18 dos 22 fundadores trabalham com vídeo).
- dom 27/12 · claro · dor: "Vou ver aqui em casa e te falo." 3 mensagens para o cliente que sumiu.
Capas novas (a Zimm apontou que todas tinham a mesma cara): balão de conversa (seg e dom) e número grande (qua).
Chamada: "Manda FUNDADOR no direct". Nunca "inscrição grátis": "sem cobrança na inscrição".

Números reais (Supabase, contagem agregada de 20/12/2026, sem nomes): 22 inscritos de 50, 10 estados, 17 cidades,
18 em cidades que não são capital; 13 foto e vídeo, 5 só vídeo, 4 só foto.
O João é personagem fictício (série da equipe). Detalhes do capítulo 0 (dia 27, aluguel no dia 5, R$ 1.280 na conta)
vêm do diagnóstico da Zimm. Conta da calculadora ilustrativa: (6 + 10) h x R$ 90 + 120 + 80 + 100 = R$ 1.740; sinal 30% = R$ 522.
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


CHECKLIST = {"id": "coringa-checklist-evento", "tema": "claro", "slides": [{"tipo": "capa", "kicker": "Dia do evento", "titulo": "“Esqueci a bateria *reserva*.” Nunca mais.", "sub": "Checklist para revisar na véspera de todo trabalho."}, {"tipo": "lista", "titulo": "Na *véspera*", "itens": [{"rotulo": "Baterias", "texto": "Todas carregadas, inclusive as reservas"}, {"rotulo": "Cartões", "texto": "Vazios, só depois de conferir o backup do último trabalho"}, {"rotulo": "Lentes", "texto": "Limpas, e o sensor também"}, {"rotulo": "Roteiro", "texto": "Horários, endereço e o contato de quem organiza"}]}, {"tipo": "lista", "titulo": "Na *bolsa*", "itens": [{"rotulo": "Plano B", "texto": "Segundo corpo ou câmera reserva"}, {"rotulo": "Extras", "texto": "Cartões, baterias e pilhas do flash"}, {"rotulo": "Cuidado", "texto": "Pano de limpeza, carregador e capa de chuva"}, {"rotulo": "Você", "texto": "Água, lanche e roupa confortável"}]}, {"tipo": "lista", "titulo": "No *dia*", "itens": [{"rotulo": "Chegada", "texto": "Chegue cedo, veja o local e teste a luz"}, {"rotulo": "Momentos", "texto": "Combine os principais com quem organiza"}, {"rotulo": "Plano B", "texto": "Chuva, atraso, mudança de local: o que acontece fica combinado antes com o cliente"}], "nota": "Ninguém decide bem na correria."}, {"tipo": "fundador", "chamada": "No Showframe, o pedido chega pelo chat com data e local, e a data entra na agenda quando o cliente aceita.", "preco": "R$ 34,90/mês nos 6 primeiros meses, depois R$ 74,90"}]}
CHECKLIST["slides"][-1] = fundador(CHECKLIST["slides"][-1]["chamada"])

carrosseis = [
 # SEG 21/12 · claro · Série do João, capítulo 1 · 7 slides
 {"id": "2026-12-21-joao-cap1", "tema": "claro", "slides": [
  {"tipo": "conversa", "kicker": "A história do João · capítulo 1", "grande": True,
   "bolhas": [{"lado": "in", "nome": "Camila", "texto": "Amei teu trabalho! E quanto fica?", "hora": "21:47"}],
   "titulo": "O João leu, travou e deixou pra *depois*.",
   "nota": "Personagem fictício. A história é de muita gente."},
  {"tipo": "frase", "texto": "Dia 27. Aluguel vence dia 5. *R$ 1.280* na conta.", "assinatura": "Onde o João estava no capítulo 0"},
  {"tipo": "conversa", "titulo": "Ele quase mandou *isso*.",
   "bolhas": [{"lado": "out", "texto": "Faço por R$ 500, pode ser?", "riscado": True}],
   "texto": "Um valor chutado no aperto. Ele nem sabia quanto aquele trabalho custava pra ele."},
  {"tipo": "tela", "num": "A saída", "titulo": "Desta vez, ele fez a conta",
   "texto": "Horas no evento, horas de edição, deslocamento, custos e impostos. O app sugere o preço.",
   "tela": "calculadora", "dados": {"linhas": [["Horas no evento", "6 h"], ["Horas de edição", "10 h"], ["Valor da hora", "R$ 90"],
                                              ["Deslocamento", "R$ 120"], ["Outros custos", "R$ 80"], ["Impostos", "R$ 100"]],
                                    "total": "R$ 1.740"}},
  {"tipo": "tela", "num": "No chat", "titulo": "E mandou a proposta",
   "texto": "Valor, data e sinal num lugar só. A Camila aceita, recusa ou faz uma contraproposta.",
   "tela": "proposta", "dados": {"tipo": "EVENTO · FOTO", "valor": "R$ 1.740",
                                 "linhas": [["Cliente", "Camila"], ["Data", "Sáb, 23/01/2027"], ["Duração", "6 horas"], ["Sinal", "30% · R$ 522"]]}},
  {"tipo": "conversa",
   "bolhas": [{"lado": "in", "nome": "Camila", "texto": "Fechado! Te mando o sinal amanhã.", "hora": "22:31"},
              {"lado": "sistema", "texto": "Proposta aceita · 23/01 entrou na agenda"}],
   "titulo": "R$ 1.740. Não R$ *500*.",
   "texto": "Preço com conta não precisa de desculpa. O capítulo 2 vem aí."},
  fundador("No Showframe, o preço sai da conta e a proposta vai pelo chat.")]},

 # QUA 23/12 · escuro · prova real (números reais) · 5 slides
 {"id": "2026-12-23-so-filmo", "tema": "escuro", "slides": [
  {"tipo": "capa", "kicker": "Números reais · 20/12", "num": "18/22", "titulo": "“Eu só *filmo*. Tem lugar pra mim?”",
   "sub": "18 dos 22 fundadores trabalham com vídeo. Contamos o que cada um marcou na inscrição, sem nomes."},
  {"tipo": "lista", "titulo": "O que os 22 *fazem*", "itens": [
    {"rotulo": "13 fazem", "texto": "Foto e vídeo"},
    {"rotulo": "5 fazem", "texto": "Só vídeo"},
    {"rotulo": "4 fazem", "texto": "Só foto"}],
   "nota": "Inscrições de fundador em 20/12/2026: 22 de 50."},
  {"tipo": "ponto", "num": "10", "titulo": "estados, nas 5 regiões",
   "texto": "E 18 dos 22 fundadores são de cidades que não são capital. Contagem de 20/12/2026, sem nomes."},
  {"tipo": "lista", "titulo": "No seu perfil, o cliente *encontra*", "itens": [
    {"rotulo": "Portfólio", "texto": "Seus trabalhos, com a sua cara."},
    {"rotulo": "Serviços", "texto": "O que você faz e o que inclui."},
    {"rotulo": "Preços", "texto": "Quanto custa, logo de cara."},
    {"rotulo": "Avaliações", "texto": "De quem já te contratou."}],
   "nota": "Ele chega pela busca: cidade do evento, estilo e tipo de evento."},
  fundador("Filma, fotografa ou faz os dois? A inscrição leva 1 minuto e não pede cartão.")]},

 # DOM 27/12 · claro · dor · 5 slides
 {"id": "2026-12-27-cliente-sumiu", "tema": "claro", "slides": [
  {"tipo": "conversa", "kicker": "Cliente sumido", "grande": True,
   "bolhas": [{"lado": "in", "nome": "Cliente", "texto": "Vou ver aqui em casa e te falo.", "hora": "19:02"},
              {"lado": "sistema", "texto": "Visualizada · 3 dias sem resposta"}],
   "titulo": "E nunca mais *respondeu*?",
   "texto": "3 mensagens para copiar e retomar a conversa sem parecer cobrança."},
  {"tipo": "conversa", "titulo": "Depois de 2 dias, ajude a *decidir*",
   "bolhas": [{"lado": "out", "texto": "Oi, [nome]! Conseguiram conversar? Se ficou alguma dúvida no orçamento, me fala que eu explico por aqui."}],
   "texto": "Curta, gentil e sem pressão."},
  {"tipo": "conversa", "titulo": "Depois de 1 semana, dê um *prazo*",
   "bolhas": [{"lado": "out", "texto": "[Nome], sua data ainda está livre. Consigo segurar até [dia]. Depois disso, abro para outros pedidos."}],
   "texto": "Só mande se for verdade: prazo falso queima a confiança."},
  {"tipo": "conversa", "titulo": "Por último, deixe a porta *aberta*",
   "bolhas": [{"lado": "out", "texto": "Imagino que vocês tenham seguido por outro caminho, e tudo bem! Se precisar para outro evento, é só me chamar."}],
   "texto": "Depois disso, pare de insistir. A conversa termina bem."},
  fundador("No Showframe, o cliente aceita, recusa ou faz uma contraproposta no próprio chat.")]},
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
 CHECKLIST,
]

posts = [
 {"id": "2026-12-21-joao-cap1", "data": "2026-12-21", "formato": "carrossel", "tema": "claro", "pilar": "Série do João",
  "titulo": "A história do João · cap. 1: “E quanto fica?”",
  "legenda": leg("“E quanto fica?” O João quase respondeu R$ 500. Capítulo 1 da série. 🎬\n" + CTA_TOPO,
                 "No capítulo 0, era dia 27, o aluguel vencia dia 5 e ele tinha R$ 1.280 na conta. Quando a Camila perguntou o preço, ele quase chutou um valor no aperto.",
                 "Desta vez ele fez a conta: horas no evento, edição, deslocamento, custos e impostos. E mandou a proposta pelo chat, com valor, data e sinal. R$ 1.740, não R$ 500.",
                 "O João é um personagem, mas a história é de muita gente. Telas ilustrativas: o app lança no início de 2027.",
                 CTA_FIM),
  "hashtags": "#ahistoriadojoao #fotografo #videomaker #precificacao #showframe"},

 {"id": "2026-12-23-so-filmo", "data": "2026-12-23", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador",
  "titulo": "“Eu só filmo. Tem lugar pra mim?” 18 dos 22 fundadores trabalham com vídeo",
  "legenda": leg("“Eu só filmo. Tem lugar pra mim?” Tem: 18 dos 22 fundadores trabalham com vídeo. 🎥\n" + CTA_TOPO,
                 "O que cada um marcou na inscrição, até 20/12, sem nomes:\n• 13 fazem foto e vídeo\n• 5 só filmam\n• 4 só fotografam\nSão fundadores de 10 estados, e 18 deles são de fora das capitais.",
                 "No Showframe, o cliente procura pela cidade do evento, pelo estilo e pelo tipo de evento, e encontra portfólio, serviços, preços e avaliações num perfil só.",
                 CTA_FIM),
  "hashtags": "#videomaker #filmmaker #fotografo #videodecasamento #showframe"},

 {"id": "2026-12-27-cliente-sumiu", "data": "2026-12-27", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo",
  "titulo": "“Vou ver aqui em casa e te falo.” 3 mensagens para o cliente que sumiu",
  "legenda": leg("“Vou ver aqui em casa e te falo.” E sumiu. 3 mensagens para copiar e retomar a conversa. 💬\n" + CTA_TOPO,
                 "1. Depois de 2 dias: pergunte se ficou alguma dúvida no orçamento.\n2. Depois de 1 semana: diga até quando você segura a data (só se for verdade).\n3. Por último: deixe a porta aberta e pare de insistir.",
                 "Retomar não é cobrar. Às vezes a pessoa só se perdeu na correria do fim de ano.",
                 "No Showframe, a proposta vai pelo chat, e o cliente aceita, recusa ou faz uma contraproposta ali mesmo. " + CTA_FIM),
  "hashtags": "#fotografo #videomaker #atendimentoaocliente #fotografodecasamento #showframe"},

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
 {"id": "coringa-checklist-evento", "data": None, "coringa": True, "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo",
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
    assert "link da bio" not in p["legenda"] and "link na bio" not in p["legenda"] and "grátis" not in p["legenda"], p["id"]
    assert p["legenda"].count("Manda FUNDADOR no direct") == 2, p["id"]
    print(p["id"], "| linha 1:", len(linha1), "| legenda:", len(p["legenda"]))
for c in carrosseis:
    assert c["slides"][-1]["tipo"] == "fundador", c["id"]
txt = json.dumps([carrosseis, posts], ensure_ascii=False)
assert "R$ 35" not in txt and "69,90" not in txt
for parte in txt.split("R$ 34,90")[1:]:  # preço sempre completo
    assert parte.startswith("/mês nos 6 primeiros meses, depois R$ 74,90"), parte[:60]

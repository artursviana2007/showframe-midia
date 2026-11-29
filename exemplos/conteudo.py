"""Semana 1 (30/11 a 06/12/2026) + banco de coringas. Gera carrosseis.json e posts.json."""
import json

CTA_FUND = "Fotógrafo ou videomaker? Restam {vagas_restantes} vagas de fundador. Inscrição grátis no link da bio."

carrosseis = [
 {"id": "2026-12-01-erros-orcamento", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Orçamento", "titulo": "5 erros no orçamento que *espantam* o cliente", "sub": "Salve para revisar antes de mandar o próximo."},
  {"tipo": "ponto", "num": "01", "titulo": "Demorar para responder", "texto": "Quem pede orçamento quase sempre chama mais de um profissional. Quem responde primeiro começa a conversa na frente."},
  {"tipo": "ponto", "num": "02", "titulo": "Mandar só o preço", "texto": "Um número solto vira comparação. Diga o que está incluso: horas, quantidade de fotos, prazo de entrega."},
  {"tipo": "ponto", "num": "03", "titulo": "Não perguntar nada antes", "texto": "Data, local, duração e o que o cliente imagina. Sem isso, o valor é um chute, para cima ou para baixo."},
  {"tipo": "ponto", "num": "04", "titulo": "Orçamento sem validade", "texto": "Sem prazo, o cliente deixa para depois. “Esse valor vale até sexta” dá um motivo para decidir."},
  {"tipo": "ponto", "num": "05", "titulo": "Sumir depois de enviar", "texto": "Uma mensagem educada dois ou três dias depois destrava muito orçamento parado. Isso é atendimento, não insistência."},
  {"tipo": "fundador", "chamada": "No Showframe, o pedido chega pelo chat e a proposta sai com valor, data e sinal."}]},
 {"id": "2026-12-03-datas-2027", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Calendário 2027", "titulo": "As datas fortes de *2027* para quem fotografa e filma", "sub": "Salve agora e abra a agenda antes da concorrência."},
  {"tipo": "lista", "titulo": "1º semestre", "itens": [
    {"rotulo": "6 a 10 fev", "texto": "Carnaval (a terça é dia 9)"},
    {"rotulo": "28 mar", "texto": "Páscoa"},
    {"rotulo": "9 mai", "texto": "Dia das Mães"},
    {"rotulo": "12 jun", "texto": "Dia dos Namorados, num sábado"}], "nota": "Junho ainda tem as festas juninas no país inteiro."},
  {"tipo": "lista", "titulo": "2º semestre", "itens": [
    {"rotulo": "8 ago", "texto": "Dia dos Pais"},
    {"rotulo": "12 out", "texto": "Dia das Crianças, numa terça"},
    {"rotulo": "26 nov", "texto": "Black Friday"},
    {"rotulo": "25 dez", "texto": "Natal"}], "nota": "Dezembro também é mês de formaturas e confraternizações."},
  {"tipo": "ponto", "num": "+1", "titulo": "Divulgue umas 6 semanas antes", "texto": "Ensaio de Dia das Mães se vende em março e abril, não na véspera. Monte o pacote, poste e abra a agenda cedo."},
  {"tipo": "ponto", "num": "+2", "titulo": "Venda também os dias parados", "texto": "Dia de semana sem evento é agenda livre. Crie um pacote só para esses dias, sem mexer no preço do sábado."},
  {"tipo": "fundador", "chamada": "No Showframe, a data entra na agenda sozinha quando o cliente aceita a proposta."}]},
 {"id": "2026-12-05-tres-pacotes", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Preço", "titulo": "Como montar *3 pacotes* que se vendem sozinhos", "sub": "O cliente para de perguntar “quanto é?” e começa a escolher."},
  {"tipo": "ponto", "num": "01", "titulo": "Por que três?", "texto": "Com uma opção, a conversa vira “sim ou não”. Com três, vira “qual delas”."},
  {"tipo": "ponto", "num": "02", "titulo": "O primeiro é o essencial", "texto": "O mínimo bem feito, para quem tem orçamento curto e não quer sair sem você."},
  {"tipo": "ponto", "num": "03", "titulo": "O do meio é o que você quer vender", "texto": "Coloque nele o que faz sentido para a maioria. Ele precisa parecer o melhor custo-benefício."},
  {"tipo": "ponto", "num": "04", "titulo": "O último é o completo", "texto": "Mais horas, vídeo, segundo fotógrafo. Ele faz o do meio parecer acessível."},
  {"tipo": "tela", "num": "05", "titulo": "Dê nome, não número", "texto": "“Dia inteiro” explica mais que “Pacote 2”. E deixe claro o que muda de um para o outro.", "tela": "servicos"},
  {"tipo": "fundador", "chamada": "No Showframe, seus serviços e preços ficam no perfil, prontos para o cliente comparar."}]},
 {"id": "2026-12-06-duvidas-fundador", "tema": "escuro", "slides": [
  {"tipo": "capa", "kicker": "Fundador", "titulo": "Vaga de fundador: as dúvidas que *já* recebemos", "sub": "Respostas curtas e diretas. Arrasta."},
  {"tipo": "ponto", "num": "01", "titulo": "Preciso pagar agora?", "texto": "Não. A inscrição só reserva a sua vaga entre os 50. A assinatura é feita no app, no lançamento, se você quiser."},
  {"tipo": "ponto", "num": "02", "titulo": "De onde vêm os clientes?", "texto": "Do próprio app, que é grátis para quem contrata. O cliente busca por cidade, estilo e tipo de evento."},
  {"tipo": "ponto", "num": "03", "titulo": "Já tenho Instagram. Pra que mais um?", "texto": "No Instagram, o alcance depende do algoritmo. No Showframe, quem está ali já quer contratar alguém."},
  {"tipo": "ponto", "num": "04", "titulo": "Posso cancelar?", "texto": "Sim, a qualquer momento, nos ajustes de assinatura da App Store ou do Google Play."},
  {"tipo": "ponto", "num": "05", "titulo": "Quando lança e onde funciona?", "texto": "No início de 2027, no Brasil inteiro. Os fundadores ficam sabendo antes de todo mundo."},
  {"tipo": "fundador", "chamada": "Ficou alguma dúvida? Manda no direct que a gente responde."}]},
 # ---- coringas ----
 {"id": "coringa-portfolio", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Portfólio", "titulo": "O que colocar no portfólio *(e o que tirar)*", "sub": "Seu portfólio atrai o tipo de trabalho que ele mostra."},
  {"tipo": "ponto", "num": "01", "titulo": "Tire as fotos repetidas", "texto": "Dez fotos parecidas do mesmo evento cansam. Fique com as duas ou três melhores de cada trabalho."},
  {"tipo": "ponto", "num": "02", "titulo": "Tire o que você não quer mais fazer", "texto": "Se não quer mais fotografar aniversário infantil, não mostre aniversário infantil."},
  {"tipo": "ponto", "num": "03", "titulo": "Coloque o melhor primeiro", "texto": "A primeira linha decide se a pessoa continua olhando. Comece pelo trabalho mais forte."},
  {"tipo": "ponto", "num": "04", "titulo": "Coloque o contexto", "texto": "Tipo de evento, cidade e um detalhe da história. O cliente se imagina ali."},
  {"tipo": "tela", "num": "05", "titulo": "Mostre um trabalho inteiro", "texto": "Do começo ao fim de um evento. Mostra que você entrega o dia todo, não só a foto boa.", "tela": "perfil"},
  {"tipo": "fundador", "chamada": "No Showframe, o portfólio fica junto dos serviços, preços e avaliações, num perfil só."}]},
 {"id": "coringa-pos-entrega", "tema": "escuro", "slides": [
  {"tipo": "capa", "kicker": "Pós-entrega", "titulo": "Entregou o trabalho? Mande *estas 5 coisas*", "sub": "É aqui que nasce a próxima indicação."},
  {"tipo": "ponto", "num": "01", "titulo": "Um obrigado de verdade", "texto": "Curto e pessoal. Cite um momento do dia que você lembra."},
  {"tipo": "ponto", "num": "02", "titulo": "Como baixar e guardar", "texto": "Explique o link e o prazo, e peça para salvar em mais de um lugar."},
  {"tipo": "ponto", "num": "03", "titulo": "Um pedido de avaliação", "texto": "Com o link pronto. Quanto mais fácil, mais gente avalia."},
  {"tipo": "ponto", "num": "04", "titulo": "Um pedido de indicação", "texto": "“Se alguém perguntar por fotógrafo, pode passar meu contato.” Simples assim."},
  {"tipo": "ponto", "num": "05", "titulo": "Um lembrete para o futuro", "texto": "Aniversário de casamento, gestação, formatura. Anote a data e chame de novo."},
  {"tipo": "fundador", "chamada": "No Showframe, o cliente avalia depois da entrega e a nota aparece no seu perfil."}]},
 {"id": "coringa-instagram-x-showframe", "tema": "claro", "slides": [
  {"tipo": "capa", "kicker": "Por que o Showframe", "titulo": "Instagram e Showframe *não* fazem a mesma coisa", "sub": "Os dois servem. Para coisas diferentes."},
  {"tipo": "lista", "titulo": "Onde cada um ajuda", "itens": [
    {"rotulo": "Chegada", "texto": "Instagram: algoritmo. Showframe: busca por cidade, estilo e evento."},
    {"rotulo": "Quem vê", "texto": "Instagram: quem rola o feed. Showframe: quem quer contratar."},
    {"rotulo": "Orçamento", "texto": "Instagram: direct misturado. Showframe: pedido e proposta no chat."}]},
  {"tipo": "lista", "titulo": "E depois do sim", "itens": [
    {"rotulo": "Agenda", "texto": "Instagram: data anotada à parte. Showframe: entra sozinha na agenda."},
    {"rotulo": "Perfil", "texto": "Instagram: trabalho no meio da vida pessoal. Showframe: portfólio, serviços, preços e avaliações."}]},
  {"tipo": "frase", "texto": "O Instagram continua útil. O Showframe é *mais um canal*, feito para fechar trabalho.", "assinatura": "Showframe"},
  {"tipo": "fundador", "chamada": "Quer os dois trabalhando para você? Comece pela vaga de fundador."}]},
]

def leg(*partes):
    return "\n\n".join(partes)

posts = [
 {"id": "2026-11-30-faz-por-menos", "data": "2026-11-30", "formato": "reel", "tema": "escuro", "pilar": "Dor do fotógrafo",
  "titulo": "“Faz por menos?” 3 respostas sem baixar o preço",
  "legenda": leg("“Faz por menos?” Antes de baixar o preço, tenta isso. 👇",
                 "1. Mude o pacote, não o preço: tira horas ou itens e mantém o seu valor.\n2. Pergunte quanto ele pode investir: às vezes um pacote menor já resolve.\n3. Mostre o que está incluso: quem entende o que leva compara menos.",
                 "Desconto sem troca ensina o cliente a sempre pedir.",
                 "Qual foi o pedido de desconto mais absurdo que você já recebeu? Conta aqui 👇",
                 "No Showframe, seus serviços e preços ficam no perfil e o cliente já chega sabendo quanto custa. " + CTA_FUND),
  "hashtags": "#fotografo #videomaker #precificacao #vidadefotografo #showframe"},
 {"id": "2026-12-01-erros-orcamento", "data": "2026-12-01", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo",
  "titulo": "5 erros no orçamento que espantam o cliente",
  "legenda": leg("5 erros no orçamento que espantam o cliente. 👀",
                 "1. Demorar para responder\n2. Mandar só o preço, sem dizer o que está incluso\n3. Não perguntar data, local e duração antes de cotar\n4. Orçamento sem prazo de validade\n5. Sumir depois de enviar",
                 "Salva pra revisar antes de mandar o próximo e manda pro amigo que vive no vácuo.",
                 "Qual desses você já cometeu? Comenta o número 👇",
                 "No Showframe, o pedido chega pelo chat e a proposta sai com valor, data e sinal. " + CTA_FUND),
  "hashtags": "#fotografo #videomaker #orcamento #fotografiaprofissional #showframe"},
 {"id": "2026-12-02-pedido-agenda", "data": "2026-12-02", "formato": "reel", "tema": "escuro", "pilar": "Produto",
  "titulo": "Do pedido à agenda, sem sair do app",
  "legenda": leg("Do pedido à agenda, sem sair do app. 📲",
                 "1. O cliente te encontra pela cidade, estilo e tipo de evento.\n2. Pede orçamento pelo chat e você recebe a notificação.\n3. Você manda a proposta com valor, data e sinal.\n4. Ele aceita e a data entra sozinha na sua agenda.",
                 "Telas ilustrativas, com um perfil fictício. O pagamento do serviço continua combinado direto entre vocês.",
                 "O que mais te toma tempo hoje: responder, negociar ou organizar a agenda? 👇",
                 "O Showframe lança no início de 2027. " + CTA_FUND),
  "hashtags": "#fotografo #videomaker #filmmaker #app #showframe"},
 {"id": "2026-12-03-datas-2027", "data": "2026-12-03", "formato": "carrossel", "tema": "claro", "pilar": "Momento",
  "titulo": "As datas fortes de 2027 para quem fotografa e filma",
  "legenda": leg("Salva esse calendário: as datas fortes de 2027 para quem fotografa e filma. 📅",
                 "• Carnaval: 6 a 10 de fevereiro\n• Páscoa: 28 de março\n• Dia das Mães: 9 de maio\n• Dia dos Namorados: 12 de junho (sábado)\n• Dia dos Pais: 8 de agosto\n• Dia das Crianças: 12 de outubro\n• Black Friday: 26 de novembro\n• Natal: 25 de dezembro",
                 "Dica: divulgue o pacote umas 6 semanas antes de cada data.",
                 "Qual dessas datas mais enche a sua agenda? 👇",
                 "No Showframe, a data entra na agenda sozinha quando o cliente aceita a proposta. " + CTA_FUND),
  "hashtags": "#fotografo #videomaker #calendario2027 #fotografiaprofissional #showframe"},
 {"id": "2026-12-04-agenda-janeiro", "data": "2026-12-04", "formato": "reel", "tema": "escuro", "pilar": "Momento",
  "titulo": "Sua agenda de janeiro começa agora",
  "legenda": leg("Dezembro chegou. E a agenda de janeiro? 📆",
                 "4 coisas para fazer esta semana:\n1. Chame quem já te contratou, com as datas livres de janeiro.\n2. Monte um pacote de férias: ensaio curto, entrega rápida, preço fechado.\n3. Divulgue o Carnaval já. Em 2027 ele vai de 6 a 10 de fevereiro.\n4. Peça avaliação dos trabalhos de dezembro.",
                 "Manda pro amigo que ainda tá com janeiro em branco.",
                 "No Showframe, as avaliações ficam no perfil, junto do portfólio e dos preços. " + CTA_FUND),
  "hashtags": "#fotografo #videomaker #agendacheia #vidadefotografo #showframe"},
 {"id": "2026-12-05-tres-pacotes", "data": "2026-12-05", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo",
  "titulo": "Como montar 3 pacotes que se vendem sozinhos",
  "legenda": leg("Com uma opção, a conversa vira “sim ou não”. Com três, vira “qual delas”. 💡",
                 "Como montar seus 3 pacotes:\n• Essencial: o mínimo bem feito, para orçamento curto.\n• O do meio: o que você quer vender, com cara de melhor custo-benefício.\n• Completo: mais horas, vídeo, segundo fotógrafo. Faz o do meio parecer acessível.",
                 "E dê nome, não número: “Dia inteiro” explica mais que “Pacote 2”.",
                 "Hoje você trabalha com pacotes ou com valor por hora? 👇",
                 "No Showframe, seus serviços e preços ficam no perfil, prontos para o cliente comparar. " + CTA_FUND),
  "hashtags": "#fotografo #videomaker #precificacao #fotografodecasamento #showframe"},
 {"id": "2026-12-06-duvidas-fundador", "data": "2026-12-06", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador",
  "titulo": "Vaga de fundador: as dúvidas que já recebemos",
  "legenda": leg("As dúvidas que mais aparecem no nosso direct, respondidas. 👇",
                 "• Preciso pagar agora? Não. A inscrição só reserva a vaga.\n• De onde vêm os clientes? Do próprio app, que é grátis para quem contrata.\n• Já tenho Instagram, pra que mais um? Lá o alcance depende do algoritmo; aqui, quem está procurando já quer contratar.\n• Posso cancelar? Sim, a qualquer momento, pela App Store ou Google Play.\n• Quando lança? No início de 2027, no Brasil inteiro.",
                 "Preço de fundador: R$ 35/mês nos 6 primeiros meses, depois R$ 69,90. Selo dourado para sempre e seus posts na frente nos 6 primeiros meses.",
                 "Ficou alguma dúvida? Comenta aqui ou manda no direct.",
                 CTA_FUND),
  "hashtags": "#fotografo #videomaker #filmmaker #fotografiaprofissional #showframe"},
 # ---- coringas ----
 {"id": "coringa-portfolio", "data": None, "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo", "coringa": True,
  "titulo": "O que colocar no portfólio (e o que tirar)",
  "legenda": leg("Seu portfólio atrai o tipo de trabalho que ele mostra. 📸",
                 "Tire: fotos repetidas e o tipo de trabalho que você não quer mais fazer.\nColoque: o melhor primeiro, o contexto (evento, cidade, história) e pelo menos um trabalho inteiro, do começo ao fim.",
                 "Salva pra fazer a faxina no portfólio no fim de semana.",
                 "Qual foto você tiraria hoje do seu portfólio? 👇",
                 "No Showframe, o portfólio fica junto dos serviços, preços e avaliações, num perfil só. " + CTA_FUND),
  "hashtags": "#fotografo #videomaker #portfoliofotografico #fotografiaprofissional #showframe"},
 {"id": "coringa-pos-entrega", "data": None, "formato": "carrossel", "tema": "escuro", "pilar": "Dor do fotógrafo", "coringa": True,
  "titulo": "Entregou o trabalho? Mande estas 5 coisas",
  "legenda": leg("Entregou o trabalho? É aqui que nasce a próxima indicação. ✨",
                 "Mande estas 5 coisas:\n1. Um obrigado de verdade, citando um momento do dia\n2. Como baixar e guardar os arquivos\n3. Um pedido de avaliação, com o link pronto\n4. Um pedido de indicação\n5. Um lembrete para o futuro (aniversário, gestação, formatura)",
                 "Salva e usa no próximo trabalho.",
                 "Você costuma pedir avaliação depois da entrega? 👇",
                 "No Showframe, o cliente avalia depois da entrega e a nota aparece no seu perfil. " + CTA_FUND),
  "hashtags": "#fotografo #videomaker #atendimentoaocliente #vidadefotografo #showframe"},
 {"id": "coringa-instagram-x-showframe", "data": None, "formato": "carrossel", "tema": "claro", "pilar": "Produto", "coringa": True,
  "titulo": "Instagram e Showframe não fazem a mesma coisa",
  "legenda": leg("Instagram e Showframe não fazem a mesma coisa. E tudo bem. 🤝",
                 "No Instagram, quem chega vem pelo algoritmo e está rolando o feed. No Showframe, o cliente busca por cidade, estilo e tipo de evento, e já quer contratar.\nO orçamento vira pedido e proposta no chat, e a data entra sozinha na agenda.",
                 "O Instagram continua útil. O Showframe é mais um canal, feito para fechar trabalho.",
                 "Hoje, de onde vem a maior parte dos seus clientes? 👇",
                 CTA_FUND),
  "hashtags": "#fotografo #videomaker #filmmaker #marketingparafotografos #showframe"},
]

json.dump(carrosseis, open("carrosseis.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(posts, open("posts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for p in posts:
    full = p["legenda"].replace("{vagas_restantes}", "33") + "\n\n" + p["hashtags"]
    assert len(full) <= 2200, (p["id"], len(full))
    assert p["hashtags"].count("#") == 5, p["id"]
print(len(carrosseis), "carrosseis,", len(posts), "posts")

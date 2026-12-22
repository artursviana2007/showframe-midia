"""Posts de 23/12/2026 a 17/01/2027 (plano único de 22/12/2026). Gera limpos.json, carrosseis.json e posts.json nesta pasta.

Esqueleto da semana: seg = dica com fonte · qua = gente · dom = dor ou história. Exceções: sex 25/12 (Natal)
e sex 08/01 (Dia do Fotógrafo, montado com as fotos dos fundadores que autorizarem até 05/01).

Artes em arte/: feitas em 22/12 e usadas sem mexer. O resto é do motor/limpo.py.

Fatos conferidos em 22/12/2026:
- MEI: LC 238/2026, arts. 1º, 2º, 3º e 10 (Planalto); gov.br/memp de 17/12/2026 (DAS de dezembro vence em 20/01; pedido
  até 29/01); orientação da Receita de 18/12/2026, lida em reprodução: até R$ 97.200, volta automática em 1º/01/2027; até
  R$ 110 mil, pedido de 4 a 29/01; só para quem comunicou o excesso. Reconferir na semana do post: o orçamento de 2027
  esperava sanção em 22/12.
- IBGE, Registro Civil 2025 (9/12/2026): 88,5 + 95,9 + 97,1 + 103,7 = 385,2 mil de 966,8 mil = 39,8%.
- Lei 9.610/98, arts. 79 e 108 (TJDFT); STJ, REsp 1.831.080 (ConJur, 12/01/2024).
- Easy Weddings, pesquisa anual 2025 (Austrália, sem tamanho de amostra divulgado).
- Recibo: 0h20 + 0h40 + 1h10 + 1h00 + 1h30 + 3h00 + 0h30 + 0h10 = 8h20. R$ 300 / 8h20 = R$ 36 por hora.
- Supabase, 22/12/2026: 23 inscritos de 50, 10 estados, 18 cidades, 19 fora das capitais; 13 foto e vídeo, 6 só vídeo, 4 só foto.
"""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PRECO = "R$ 34,90/mês nos 6 primeiros meses, depois R$ 74,90"
PS = "Fotografa ou filma? Restam {vagas_restantes} vagas de fundador da Showframe. Manda FUNDADOR no direct."
CTA_TOPO = "Fotógrafo ou videomaker? Restam {vagas_restantes} vagas de fundador. Manda FUNDADOR no direct."
CTA_FIM = "Manda FUNDADOR no direct que a gente te explica e passa o link. A inscrição leva 1 minuto, não pede cartão e nada é cobrado agora."
IBGE = "Fonte: IBGE, Estatísticas do Registro Civil 2025 (divulgadas em 9/12/2026)."


def leg(*partes):
    return "\n\n".join(partes)


def artes(nome, de, ate):
    return [{"tipo": "imagem", "arquivo": f"arte/{nome}-{i}.jpg"} for i in range(de, ate + 1)]


MODELO_RESPOSTA = "Oi, [nome]! Faço sim. O [serviço] sai R$ [valor]: [duração], [quantas fotos], entrega em [prazo]. Tenho [data 1] ou [data 2]. Qual fica melhor pra você?"
MODELO_CREDITO = ("Oi, tudo bem? Vi que vocês usaram uma foto minha em [link]. Que bom que gostaram! Ela é de minha autoria e saiu sem crédito. "
                  "Podem incluir “Foto: [teu nome]” até [data]? Se for uso comercial, me chamem que eu mando o valor da licença. Fico no aguardo!")
MODELO_OCUPADO = "Oi! Tô em um trabalho agora. Me diz a data, a cidade e o tipo de evento que hoje até as [hora] eu te respondo com valor."

limpos = [
    {"id": "2026-12-28-meses-de-casamento", "fundo": "branco", "slides": [
        {"tipo": "capa", "titulo": "O Brasil tem *4 meses* que concentram casamento", "numero": "4 em 10",
         "texto": "casamentos registrados acontecem entre setembro e dezembro. O que vender de janeiro a abril.", "fonte": IBGE},
        {"tipo": "colunas", "titulo": "Casamentos por mês, *em mil*",
         "colunas": [["Jan", 67.8], ["Fev", 63.0, "baixa"], ["Mar", 64.6], ["Abr", 71.5], ["Mai", 83.2], ["Jun", 74.2], ["Jul", 82.3], ["Ago", 75.1],
                     ["Set", 88.5, "alta"], ["Out", 95.9, "alta"], ["Nov", 97.1, "alta"], ["Dez", 103.7, "alta"]],
         "texto": "Dezembro teve 103,7 mil. Fevereiro, 63 mil: 39% a menos.", "fonte": IBGE},
        {"tipo": "texto", "titulo": "Pra quem fecha 6 meses antes, *a temporada começa em março*",
         "paragrafos": ["Casamento de setembro começa a ser fechado bem antes. Olha no teu histórico: quantos meses antes o casal costuma te chamar?",
                        "Conta esse tempo pra trás a partir de setembro. É aí que teu portfólio de casamento precisa estar em dia."],
         "fonte": "O prazo de 6 meses é um exemplo. Usa o teu."},
        {"tipo": "linhas", "titulo": "O que vender *nos meses fracos*",
         "itens": [["Janeiro", "Ensaio de férias e de família, com entrega rápida."],
                   ["Fevereiro", "Foto pra negócio: quem começa o ano precisa de imagem nova."],
                   ["Março", "Ensaio de casal pra quem casa no fim do ano."],
                   ["Abril", "Dia das Mães: divulga antes, fotografa antes."]],
         "fonte": "Sugestões nossas, a partir dos meses com menos casamentos."},
        {"tipo": "linhas", "titulo": "Faz a tua *conta de 10 minutos*",
         "itens": [["Lista teus trabalhos de 2026", "Só mês e valor."],
                   ["Marca os 3 meses mais vazios", "São esses que precisam de um plano."],
                   ["Escolhe um serviço pra cada um", "E divulga 6 semanas antes. O de janeiro começa hoje."]],
         "destaque": "Faz ainda esta semana."}]},
    {"id": "2026-12-30-um-da-a-ideia", "fundo": "preto", "slides": artes("fundadores", 1, 4) + [
        {"tipo": "numero", "numero": "23", "titulo": "fotógrafos e videomakers já entraram *com a gente*.",
         "texto": "De 18 cidades e 10 estados, até 22 de dezembro.",
         "cta": ["Manda FUNDADOR no direct", "Leva 1 minuto e não tem cobrança na inscrição."]}]},
    {"id": "2027-01-03-so-uma-fotinho", "fundo": "ouro", "slides": [
        {"tipo": "imagem", "arquivo": "arte/fotinho-1.jpg", "seta": True},
        {"tipo": "conta", "titulo": "E se saiu por *R$ 300*?",
         "linhas": [["Valor do job", "R$ 300"], ["Horas do recibo", "8h20"]], "total": ["POR HORA", "R$ 36"],
         "destaque": "Antes de gasolina, equipamento, programa e imposto.", "fonte": "Exemplo ilustrativo."},
        {"tipo": "linhas", "titulo": "Faz a conta do *teu último job*",
         "itens": [["Soma todas as horas", "Da primeira mensagem até o link entregue."],
                   ["Divide o valor pelas horas", "É quanto tu ganhou por hora, antes dos custos."],
                   ["Olha pro número", "Por esse valor, tu aceitaria o mesmo job amanhã?"]],
         "destaque": "Manda pra quem já ouviu essa frase."}]},
    {"id": "2027-01-04-mei-2027", "fundo": "branco", "slides": [
        {"tipo": "capa", "titulo": "Passou de R$ 81 mil em 2026? *Talvez dê pra ficar no MEI.*", "numero": "29/01",
         "texto": "é o último dia pra pedir, se for o teu caso. O teto novo é de R$ 110 mil por ano.",
         "fonte": "Fontes: Lei Complementar 238/2026 e Receita Federal (18/12/2026)."},
        {"tipo": "barras", "titulo": "O limite, *ano a ano*",
         "barras": [["2026", 81, "R$ 81 mil"], ["2027", 110, "R$ 110 mil"], ["2028", 140, "R$ 140 mil"]],
         "texto": "Na média, 2027 permite uns R$ 9.166 por mês. Em 2026 eram R$ 6.750.",
         "fonte": "Fonte: Lei Complementar 238/2026 (planalto.gov.br). O aumento depende da previsão no orçamento da União de cada ano (art. 3º)."},
        {"tipo": "linhas", "titulo": "Quanto tu faturou *em 2026*?",
         "itens": [["Até R$ 97.200", "Volta pro MEI sozinho em 1º de janeiro de 2027. Não precisa pedir."],
                   ["De R$ 97.200 a R$ 110 mil", "Pode pedir a volta de 4 a 29/01, no Portal do Simples Nacional. O ano de 2026 é acertado fora do MEI."],
                   ["Mais de R$ 110 mil", "Não entra nessa regra. Fala com um contador."]],
         "destaque": "Só vale pra quem comunicou que passou do limite.",
         "fonte": "Fontes: Receita Federal (18/12/2026) e gov.br/memp (17/12/2026). Abriu o MEI em 2026? O limite é proporcional aos meses."},
        {"tipo": "linhas", "titulo": "Fotógrafo e filmador *podem ser MEI*",
         "itens": [["Fotógrafo(a) independente", "CNAE 7420-0/01"],
                   ["Filmador(a) independente", "Filmagem de festas e eventos, CNAE 7420-0/04"],
                   ["Quanto custa por mês", "Um valor fixo, o DAS (INSS e ISS). Muda todo ano com o salário mínimo."]],
         "texto": "Faz os dois? Dá pra ter uma ocupação principal e outras secundárias.",
         "fonte": "Fonte: Resolução CGSN 140/2018, Anexo XI (via ccmei.com.br e consultoriarr.com.br)."},
        {"tipo": "linhas", "titulo": "Marca *na agenda*",
         "itens": [["Hoje", "Soma o que tu faturou em 2026, com ou sem nota. Passou de R$ 81 mil? Comunica no Portal do Simples."],
                   ["20 de janeiro", "Vence o DAS de dezembro, mesmo se tu não faturou no mês."],
                   ["29 de janeiro", "Último dia pra pedir a volta ao MEI, se for o teu caso."]],
         "destaque": "Manda pra um fotógrafo que vive perto do limite.",
         "fonte": "Fontes: gov.br/memp e Receita Federal. Conteúdo informativo. Não substitui um contador."}]},
    {"id": "2027-01-10-duas-respostas", "fundo": "creme", "slides": artes("respostas", 1, 4) + [
        {"tipo": "bolha", "titulo": "Copia da legenda e *troca os colchetes*", "bolha": MODELO_RESPOSTA,
         "cta": ["Manda FUNDADOR no direct", "No app da Showframe, que está pra lançar, serviços e preços ficam no seu perfil."]}]},
    {"id": "2027-01-11-foto-sem-credito", "fundo": "preto", "slides": artes("credito", 1, 4) + [
        {"tipo": "bolha", "titulo": "A mensagem *pronta*", "bolha": MODELO_CREDITO,
         "texto": "Começa gentil. Muita gente erra sem saber. O texto tá na legenda pra copiar.",
         "destaque": "Manda pra um amigo que já passou por isso."}]},
    {"id": "2027-01-17-primeiro-que-responde", "fundo": "ouro", "slides": [
        {"tipo": "numero", "numero": "66%", "titulo": "dos casais australianos fecham com o *primeiro* que responde.",
         "texto": "Não dá pra viver no celular. Dá pra deixar uma resposta salva que avisa a hora em que tu volta com o valor.",
         "fonte": "Pesquisa anual da Easy Weddings, 2025. O site não diz quantos casais ouviu."},
        {"tipo": "bolha", "titulo": "Deixa isto *salvo*", "bolha": MODELO_OCUPADO.replace("[hora]", "**[hora]**"),
         "texto": "Responder rápido não é dar preço na hora. É mostrar que tu viu.",
         "destaque": "O texto tá na legenda. Só troca a hora."},
        {"tipo": "linhas", "titulo": "Como salvar no *WhatsApp Business*",
         "itens": [["Abre Ferramentas comerciais", "No menu do aplicativo. Depois, Respostas rápidas."],
                   ["Toca no +", "Cola o texto e cria um atalho curto, tipo /oi."],
                   ["Usa na conversa", "Digita / e escolhe a resposta."]],
         "destaque": "Salva e faz hoje.",
         "fonte": "Fontes: Canaltech e Zenvia. O caminho pode mudar com a versão do app."}]},
]

# Prova real de quarta, 23/12, com a contagem de 22/12 (a versão aprovada tinha a de 20/12: 22 inscritos).
SO_FILMO = json.loads((AQUI.parent / "2026-W52" / "carrosseis.json").read_text(encoding="utf-8"))
SO_FILMO = next(c for c in SO_FILMO if c["id"] == "2026-12-23-so-filmo")
s = SO_FILMO["slides"]
s[0].update(kicker="Números reais · 22/12", num="19/23",
            sub="19 dos 23 fundadores trabalham com vídeo. Contamos o que cada um marcou na inscrição, sem nomes.")
s[1].update(titulo="O que os 23 *fazem*", nota="Inscrições de fundador em 22/12/2026: 23 de 50.")
s[1]["itens"][1]["rotulo"] = "6 fazem"
s[2]["texto"] = "E 19 dos 23 fundadores são de cidades que não são capital. Contagem de 22/12/2026, sem nomes."
carrosseis = [SO_FILMO]

posts = [
    {"id": "2026-12-23-so-filmo", "data": "2026-12-23", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador", "funcao": "Gente",
     "titulo": "“Eu só filmo. Tem lugar pra mim?” 19 dos 23 fundadores trabalham com vídeo",
     "legenda": leg("“Eu só filmo. Tem lugar pra mim?” Tem: 19 dos 23 fundadores trabalham com vídeo. 🎥\n" + CTA_TOPO,
                    "O que cada um marcou na inscrição, até 22/12, sem nomes:\n• 13 fazem foto e vídeo\n• 6 só filmam\n• 4 só fotografam\n"
                    "São fundadores de 10 estados, e 19 deles são de fora das capitais.",
                    "Na Showframe, que lança no início de 2027, o cliente vai procurar pela cidade do evento, pelo estilo e pelo tipo de evento, e encontrar portfólio, serviços, preços e avaliações num perfil só.",
                    CTA_FIM),
     "hashtags": "#videomaker #filmmaker #fotografo #videodecasamento #showframe"},
    {"id": "2026-12-25-214-fotos", "data": "2026-12-25", "formato": "reel", "tema": "claro", "pilar": "História", "funcao": "Dor ou história",
     "titulo": "Ele tirou 214 fotos neste Natal. Não aparece em nenhuma.",
     "legenda": leg("Ele tirou 214 fotos neste Natal. Não aparece em nenhuma. 📸",
                    "A avó, o tio, a criança: todo mundo aparece. Menos o fotógrafo, que tava atrás da câmera.",
                    "Ainda dá tempo neste fim de ano: pega a câmera da mão dele e tira uma com ele dentro. (A última do vídeo foi no timer, pra ninguém ficar de fora.)",
                    "Marca aqui o fotógrafo da tua família, aquele que nunca aparece."),
     "hashtags": "#fotografo #videomaker #natal #vidadefotografo #showframe"},
    {"id": "2026-12-28-meses-de-casamento", "data": "2026-12-28", "formato": "carrossel", "tema": "claro", "pilar": "Momento", "funcao": "Dica com fonte",
     "titulo": "4 em cada 10 casamentos acontecem em 4 meses. E o resto do ano?",
     "legenda": leg("4 em cada 10 casamentos registrados no Brasil acontecem entre setembro e dezembro. E o resto do ano? 📅",
                    "Em 2025, dezembro teve 103,7 mil casamentos. Fevereiro teve 63 mil.",
                    "No carrossel tem ideia do que vender de janeiro a abril e uma conta de 10 minutos pra achar os teus meses fracos.",
                    "Qual é o mês mais vazio da tua agenda?",
                    "Fonte: IBGE, Estatísticas do Registro Civil 2025.", PS),
     "hashtags": "#fotografo #videomaker #fotografodecasamento #planejamento2027 #showframe",
     "fontes": ["https://www.tnh1.com.br/noticia/nid/dezembro-e-o-mes-preferido-do-brasileiro-para-se-casar-veja-o-ranking/"]},
    {"id": "2026-12-30-um-da-a-ideia", "data": "2026-12-30", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador", "funcao": "Gente",
     "titulo": "Um dá a ideia. O outro faz funcionar.",
     "legenda": leg("Um dá a ideia. O outro faz funcionar. 🤝\n" + CTA_TOPO,
                    "O Guilherme pensa, o Artur executa. A Showframe nasceu de um problema que eles viram dos dois lados: fotógrafo bom sem cliente, e cliente bom sem achar fotógrafo.",
                    "Manda FUNDADOR no direct que um de nós dois te responde. A inscrição leva 1 minuto, não pede cartão e nada é cobrado agora."),
     "hashtags": "#fotografo #videomaker #filmmaker #empreendedorismo #showframe"},
    {"id": "2027-01-03-so-uma-fotinho", "data": "2027-01-03", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo", "funcao": "Dor ou história",
     "titulo": "“É só uma fotinho, rapidinho”: 8h20 de trabalho",
     "legenda": leg("“É só uma fotinho, rapidinho.” 🧾",
                    "A foto leva uma hora. O resto ninguém vê: responder, separar equipamento, ir e voltar, escolher, editar, fazer backup.",
                    "No exemplo, deu 8h20. Se o job saiu por R$ 300, foram R$ 36 por hora, antes de gasolina, equipamento, programa e imposto.",
                    "O que mais entra no teu recibo e o cliente nem imagina?",
                    "Manda pra quem já ouviu essa frase.", PS),
     "hashtags": "#fotografo #videomaker #vidadefotografo #precificacao #showframe"},
    {"id": "2027-01-04-mei-2027", "data": "2027-01-04", "formato": "carrossel", "tema": "claro", "pilar": "Momento", "funcao": "Dica com fonte",
     "titulo": "Passou de R$ 81 mil em 2026? Talvez dê pra ficar no MEI.",
     "legenda": leg("Passou de R$ 81 mil em 2026? Talvez dê pra ficar no MEI. 📌",
                    "O teto subiu para R$ 110 mil por ano. Pra quem passou do limite em 2026 e comunicou isso à Receita:\n• até R$ 97.200: volta pro MEI sozinho em 1º de janeiro\n"
                    "• de R$ 97.200 a R$ 110 mil: pode pedir a volta de 4 a 29/01, no Portal do Simples Nacional. O ano de 2026 é acertado fora do MEI\n"
                    "• mais de R$ 110 mil: não entra nessa regra. Fala com um contador",
                    "Fotógrafo e filmador podem ser MEI. Quem abriu em 2026 tem limite proporcional aos meses.",
                    "Manda pra um fotógrafo que vive perto do limite.",
                    "Fontes: Receita Federal (18/12/2026), Ministério do Empreendedorismo (17/12/2026) e Lei Complementar 238/2026. Conteúdo informativo, não substitui um contador.", PS),
     "hashtags": "#fotografo #videomaker #mei2027 #fotografiaprofissional #showframe",
     "fontes": ["https://www8.receita.fazenda.gov.br/simplesnacional/Noticias/NoticiaCompleta.aspx?id=c89ad002-be81-401e-8b4f-9fdbd0879fd7",
                "https://www.gov.br/memp/pt-br/assuntos/noticias/meis-e-pequenos-negocios-devem-ficar-atentos-aos-prazos-de-janeiro",
                "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp238.htm", "https://www.ccmei.com.br/cnae-mei/fotografo/"]},
    {"id": "2027-01-10-duas-respostas", "data": "2027-01-10", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo", "funcao": "Dor ou história",
     "titulo": "Mesmo cliente, mesmo preço. Qual dos dois você contrataria?",
     "legenda": leg("Mesmo cliente, mesmo preço, duas respostas. Qual dos dois você contrataria? 💬\n" + CTA_TOPO,
                    "A resposta B diz o que vem junto, dá prazo, oferece duas datas e termina com pergunta. Pra copiar e trocar os colchetes:",
                    f"“{MODELO_RESPOSTA}”",
                    "Exemplo ilustrativo. No app da Showframe, que está pra lançar, serviços e preços ficam no seu perfil, e o cliente já chega sabendo quanto custa."),
     "hashtags": "#fotografo #videomaker #atendimentoaocliente #precificacao #showframe"},
    {"id": "2027-01-11-foto-sem-credito", "data": "2027-01-11", "formato": "carrossel", "tema": "escuro", "pilar": "Dor do fotógrafo", "funcao": "Dica com fonte",
     "titulo": "Usaram tua foto sem crédito? O que a lei diz e a mensagem pronta",
     "legenda": leg("“Foto: reprodução” não é o teu nome. 📷",
                    "A Lei 9.610/98 diz que quem usa tua foto precisa indicar o autor. O STJ já manteve a condenação de uma agência que usou a foto de um fotógrafo nas redes sem autorização.",
                    "Pra copiar e trocar os colchetes:\n“" + MODELO_CREDITO + "”",
                    "Já aconteceu contigo? Conta aqui.",
                    "Conteúdo informativo. Cada caso é um caso: pra processo, procura um advogado.", PS),
     "hashtags": "#fotografo #videomaker #direitoautoral #fotografiaprofissional #showframe",
     "fontes": ["https://www.tjdft.jus.br/institucional/imprensa/campanhas-e-produtos/direito-facil/edicao-semanal/violacao-de-direito-autoral-fotografia",
                "https://www.conjur.com.br/2024-jan-12/uso-irregular-de-fotografia-gera-dano-moral-e-material-decide-stj/",
                "https://www.tjdft.jus.br/consultas/jurisprudencia/jurisprudencia-em-temas/dano-moral-no-tjdft/midia/utilizacao-de-fotografia-sem-a-autorizacao-do-autor/hipoteses-de-nao-cabimento"]},
    {"id": "2027-01-13-comissao", "data": "2027-01-13", "formato": "reel", "tema": "escuro", "pilar": "Fundador", "funcao": "Gente",
     "titulo": "“Vocês ficam com parte do meu trabalho?” (Reel com o Gui)",
     "legenda": leg("“Vocês ficam com parte do meu trabalho?” Não. 0% de comissão.\n" + CTA_TOPO,
                    "O valor do job é combinado e pago direto entre você e o cliente. A Showframe cobra assinatura, que só começa quando o app for lançado.",
                    f"Fundador paga {PRECO}. Não tem cobrança na inscrição.",
                    "Ficou com outra dúvida? Manda no direct que a gente responde em vídeo."),
     "hashtags": "#fotografo #videomaker #filmmaker #fotografodecasamento #showframe"},
    {"id": "2027-01-17-primeiro-que-responde", "data": "2027-01-17", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo", "funcao": "Dor ou história",
     "titulo": "66% dos casais australianos fecham com o primeiro que responde",
     "legenda": leg("66% dos casais australianos fecham com o primeiro fornecedor que responde. ⏱️",
                    "O número é de um site de casamentos de lá, mas a cena é conhecida: o pedido chega no meio de um job e tu só vê de noite.",
                    "Deixa isto salvo nas respostas rápidas do WhatsApp Business:\n“" + MODELO_OCUPADO + "”",
                    "Em quanto tempo tu costuma responder?",
                    "Fonte: Easy Weddings, pesquisa anual 2025.", PS),
     "hashtags": "#fotografo #videomaker #atendimentoaocliente #fotografodecasamento #showframe",
     "fontes": ["https://www.easyweddings.com.au/pro-education/critical-role-response-time",
                "https://zenvia.com/blog/respostas-rapidas-no-whatsapp/"]},
]

for p in posts:
    l1 = p["legenda"].split("\n")[0]
    assert len(l1) <= 125, (p["id"], len(l1))
    assert len(p["hashtags"].split()) == 5 and "#showframe" in p["hashtags"], p["id"]
    assert len(p["legenda"]) + len(p["hashtags"]) + 2 <= 2200, p["id"]
    if "34,90" in p["legenda"]:
        assert "depois R$ 74,90" in p["legenda"], p["id"]

for nome, dado in (("limpos.json", limpos), ("carrosseis.json", carrosseis), ("posts.json", posts)):
    (AQUI / nome).write_text(json.dumps(dado, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(limpos), "carrosséis limpos ·", len(carrosseis), "do motor antigo ·", len(posts), "posts")

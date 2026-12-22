"""Posts de 25/12/2026 a 17/01/2027 (plano único de 22/12/2026). Gera limpos.json, carrosseis.json e posts.json nesta pasta.

Esqueleto da semana: seg = dica com fonte · qua = gente · dom = dor ou história. Exceções: sex 25/12 (Natal)
e sex 08/01 (Dia do Fotógrafo, montado com as fotos dos fundadores que autorizarem até 05/01).

Artes em arte/: feitas em 22/12 e usadas sem mexer.
Refeito aqui: o carrossel do MEI (a versão anterior dizia que quem passou de R$ 81 mil sairia do MEI, e a regra
divulgada pelo governo em dezembro é outra), os slides 2 e 3 de "só uma fotinho" e de "66%" (o Instagram só aceita
carrossel com 2 ou mais imagens pela conexão) e o último slide de "Um dá a ideia" (número com data).

Fatos conferidos em 22/12/2026:
- MEI: LC 238/2026, arts. 1º, 2º e 10 (Planalto); gov.br/memp de 17/12/2026 (até R$ 97.200 segue automático; até
  R$ 110 mil pede até 29/01; DAS de dezembro vence em 20/01); AEN Paraná de 15/12/2026 (pedido de 4 a 29/01).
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


def leg(*partes):
    return "\n\n".join(partes)


def artes(nome, n):
    return [{"tipo": "imagem", "arquivo": f"arte/{nome}-{i}.jpg"} for i in range(1, n + 1)]


limpos = [
    {"id": "2026-12-28-meses-de-casamento", "fundo": "branco", "slides": artes("casamento", 5)},
    {"id": "2026-12-30-um-da-a-ideia", "fundo": "preto", "slides": artes("fundadores", 4) + [
        {"tipo": "numero", "numero": "23", "titulo": "fotógrafos e videomakers já entraram *com a gente*.",
         "texto": "De 18 cidades e 10 estados, até 22 de dezembro.",
         "cta": ["Manda FUNDADOR no direct", "Leva 1 minuto e não tem cobrança na inscrição."]}]},
    {"id": "2027-01-03-so-uma-fotinho", "fundo": "ouro", "slides": artes("fotinho", 1) + [
        {"tipo": "conta", "titulo": "E se saiu por *R$ 300*?",
         "linhas": [["Valor do job", "R$ 300"], ["Horas do recibo", "8h20"]],
         "total": ["POR HORA", "R$ 36"],
         "destaque": "Antes de gasolina, equipamento, programa e imposto.", "fonte": "Exemplo ilustrativo."},
        {"tipo": "linhas", "titulo": "Faz a conta do *teu último job*",
         "itens": [["Soma todas as horas", "Da primeira mensagem até o link entregue."],
                   ["Divide o valor pelas horas", "É quanto tu ganhou por hora, antes dos custos."],
                   ["Olha pro número", "Por esse valor, tu aceitaria o mesmo job amanhã?"]],
         "destaque": "Manda pra quem já ouviu essa frase."}]},
    {"id": "2027-01-04-mei-2027", "fundo": "ouro", "slides": [
        {"tipo": "capa", "titulo": "Passou de R$ 81 mil em 2026? *Dá pra seguir MEI.*", "numero": "29/01",
         "texto": "é o último dia pra pedir, dependendo de quanto tu faturou. O teto novo é de R$ 110 mil por ano.",
         "fonte": "Fontes: Lei Complementar 238/2026 e Ministério do Empreendedorismo (gov.br/memp)."},
        {"tipo": "barras", "titulo": "O limite, *ano a ano*",
         "barras": [["2026", 81, "R$ 81 mil"], ["2027", 110, "R$ 110 mil"], ["2028", 140, "R$ 140 mil"]],
         "texto": "Na média, 2027 permite uns R$ 9.166 por mês. Em 2026 eram R$ 6.750.",
         "fonte": "Fonte: Lei Complementar 238/2026 (planalto.gov.br). O aumento depende da previsão no orçamento da União (art. 3º)."},
        {"tipo": "linhas", "titulo": "Quanto tu faturou *em 2026*?",
         "itens": [["Até R$ 97.200", "Segue MEI em 2027. É automático."],
                   ["De R$ 97.200 a R$ 110 mil", "Dá pra seguir, mas tem que pedir até 29/01, no Portal do Simples Nacional."],
                   ["Mais de R$ 110 mil", "Passou do teto novo. Fala com um contador."]],
         "destaque": "Passar do limite ainda pode gerar imposto sobre 2026.",
         "fonte": "Fonte: gov.br/memp, 17/12/2026. Vale pra quem cumpre as outras regras do MEI. Abriu em 2026? O limite é proporcional aos meses."},
        {"tipo": "linhas", "titulo": "Fotógrafo e filmador *podem ser MEI*",
         "itens": [["Fotógrafo(a) independente", "CNAE 7420-0/01"],
                   ["Filmador(a) independente", "Filmagem de festas e eventos, CNAE 7420-0/04"],
                   ["Quanto custa por mês", "Em 2026, R$ 86,05 (INSS e ISS). Muda todo ano com o salário mínimo."]],
         "texto": "Faz os dois? Dá pra ter uma ocupação principal e outras secundárias.",
         "fonte": "Fontes: ccmei.com.br e consultoriarr.com.br, sobre a Resolução CGSN 140/2018."},
        {"tipo": "linhas", "titulo": "Marca *na agenda*",
         "itens": [["Hoje", "Soma o que tu faturou em 2026, com ou sem nota, inclusive sinal e Pix."],
                   ["20 de janeiro", "Vence o DAS de dezembro, mesmo se tu não faturou no mês."],
                   ["29 de janeiro", "Último dia pra pedir pra seguir no MEI, se for o teu caso."]],
         "destaque": "Manda pra um fotógrafo que vive perto do limite.",
         "fonte": "Fonte: gov.br/memp. Conteúdo informativo. Não substitui um contador."}]},
    {"id": "2027-01-10-duas-respostas", "fundo": "creme", "slides": artes("respostas", 5)},
    {"id": "2027-01-11-foto-sem-credito", "fundo": "preto", "slides": artes("credito", 5)},
    {"id": "2027-01-17-primeiro-que-responde", "fundo": "ouro", "slides": artes("primeiro", 1) + [
        {"tipo": "bolha", "titulo": "Deixa isto *salvo*",
         "bolha": "Oi! Tô em um trabalho agora. Me diz a data, a cidade e o tipo de evento que hoje até as **[hora]** eu te respondo com valor.",
         "texto": "Responder rápido não é dar preço na hora. É mostrar que tu viu.",
         "destaque": "Só troca a hora antes de mandar."},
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

F_MEI = ["https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp238.htm",
         "https://www.gov.br/memp/pt-br/assuntos/noticias/meis-e-pequenos-negocios-devem-ficar-atentos-aos-prazos-de-janeiro",
         "https://www.parana.pr.gov.br/aen/Noticia/Fazenda-orienta-que-opcao-ao-Simei-para-2027-devera-ser-solicitada-entre-4-e-29-de",
         "https://www.ccmei.com.br/cnae-mei/fotografo/"]

posts = [
    {"id": "2026-12-23-so-filmo", "data": "2026-12-23", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador", "funcao": "Gente",
     "titulo": "“Eu só filmo. Tem lugar pra mim?” 19 dos 23 fundadores trabalham com vídeo",
     "legenda": leg("“Eu só filmo. Tem lugar pra mim?” Tem: 19 dos 23 fundadores trabalham com vídeo. 🎥\n" + CTA_TOPO,
                    "O que cada um marcou na inscrição, até 22/12, sem nomes:\n• 13 fazem foto e vídeo\n• 6 só filmam\n• 4 só fotografam\n"
                    "São fundadores de 10 estados, e 19 deles são de fora das capitais.",
                    "No Showframe, o cliente procura pela cidade do evento, pelo estilo e pelo tipo de evento, e encontra portfólio, serviços, preços e avaliações num perfil só.",
                    CTA_FIM),
     "hashtags": "#videomaker #filmmaker #fotografo #videodecasamento #showframe"},
    {"id": "2026-12-25-214-fotos", "data": "2026-12-25", "formato": "reel", "tema": "claro", "pilar": "História", "funcao": "Dor ou história",
     "titulo": "Ele tirou 214 fotos neste Natal. Não aparece em nenhuma.",
     "legenda": leg("Ele tirou 214 fotos neste Natal. Não aparece em nenhuma. 📸",
                    "A avó, o tio, a criança: todo mundo aparece. Menos o fotógrafo, que tava atrás da câmera.",
                    "Ainda dá tempo: pega a câmera da mão dele e tira uma com ele dentro.",
                    "Marca aqui o fotógrafo da tua família, aquele que nunca aparece."),
     "hashtags": "#fotografo #videomaker #natal #vidadefotografo #showframe"},
    {"id": "2026-12-28-meses-de-casamento", "data": "2026-12-28", "formato": "carrossel", "tema": "claro", "pilar": "Momento", "funcao": "Dica com fonte",
     "titulo": "4 em cada 10 casamentos acontecem em 4 meses. E o resto do ano?",
     "legenda": leg("4 em cada 10 casamentos no Brasil acontecem entre setembro e dezembro. E o resto do ano? 📅",
                    "Em 2025, dezembro teve 103,7 mil casamentos. Fevereiro teve 63 mil.",
                    "No carrossel tem ideia do que vender de janeiro a abril e uma conta de 10 minutos pra achar os teus meses fracos.",
                    "Qual é o mês mais vazio da tua agenda?",
                    "Fonte: IBGE, Estatísticas do Registro Civil 2025.", PS),
     "hashtags": "#fotografo #videomaker #fotografodecasamento #planejamento2027 #showframe",
     "fontes": ["https://www.tnh1.com.br/noticia/nid/dezembro-e-o-mes-preferido-do-brasileiro-para-se-casar-veja-o-ranking/"]},
    {"id": "2026-12-30-um-da-a-ideia", "data": "2026-12-30", "formato": "carrossel", "tema": "escuro", "pilar": "Fundador", "funcao": "Gente",
     "titulo": "Um dá a ideia. O outro faz funcionar.",
     "legenda": leg("Um dá a ideia. O outro faz funcionar. 🤝\n" + CTA_TOPO,
                    "O Guilherme pensa, o Artur executa. A Showframe nasceu de um problema que os dois viram dos dois lados: fotógrafo bom sem cliente, e cliente bom sem achar fotógrafo.",
                    "Manda FUNDADOR no direct que um de nós dois te responde. A inscrição leva 1 minuto, não pede cartão e nada é cobrado agora."),
     "hashtags": "#fotografo #videomaker #filmmaker #empreendedorismo #showframe"},
    {"id": "2027-01-03-so-uma-fotinho", "data": "2027-01-03", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo", "funcao": "Dor ou história",
     "titulo": "“É só uma fotinho, rapidinho”: 8h20 de trabalho",
     "legenda": leg("“É só uma fotinho, rapidinho.” 🧾",
                    "A foto leva uma hora. O resto ninguém vê: responder, separar equipamento, ir e voltar, escolher, editar, fazer backup.",
                    "No exemplo, deu 8h20. Se o job saiu por R$ 300, foram R$ 36 por hora, antes de gasolina, equipamento e imposto.",
                    "O que mais entra no teu recibo e o cliente nem imagina?",
                    "Manda pra quem já ouviu essa frase.", PS),
     "hashtags": "#fotografo #videomaker #vidadefotografo #precificacao #showframe"},
    {"id": "2027-01-04-mei-2027", "data": "2027-01-04", "formato": "carrossel", "tema": "claro", "pilar": "Momento", "funcao": "Dica com fonte",
     "titulo": "Passou de R$ 81 mil em 2026? Dá pra seguir MEI.",
     "legenda": leg("Passou de R$ 81 mil em 2026? Talvez tu não precise sair do MEI. 📌",
                    "O teto subiu de R$ 81 mil para R$ 110 mil por ano. Pra quem passou do limite em 2026:\n• até R$ 97.200: segue MEI, automático\n"
                    "• de R$ 97.200 a R$ 110 mil: dá pra pedir até 29/01, no Portal do Simples Nacional\n• mais de R$ 110 mil: fala com um contador",
                    "Fotógrafo e filmador podem ser MEI. Quem abriu em 2026 tem limite proporcional aos meses.",
                    "Manda pra um fotógrafo que vive perto do limite.",
                    "Fontes: Lei Complementar 238/2026 e Ministério do Empreendedorismo (17/12/2026). Conteúdo informativo, não substitui um contador.", PS),
     "hashtags": "#fotografo #videomaker #mei2027 #fotografiaprofissional #showframe",
     "fontes": F_MEI},
    {"id": "2027-01-10-duas-respostas", "data": "2027-01-10", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo", "funcao": "Dor ou história",
     "titulo": "Mesmo cliente, mesmo preço. Qual dos dois você contrataria?",
     "legenda": leg("Mesmo cliente, mesmo preço, duas respostas. Qual dos dois você contrataria? 💬\n" + CTA_TOPO,
                    "A resposta B diz o que vem junto, dá prazo, oferece duas datas e termina com pergunta. O texto pra copiar tá na última tela.",
                    "Exemplo ilustrativo. Na Showframe, serviços e preços ficam no teu perfil, então o cliente chega sabendo quanto custa."),
     "hashtags": "#fotografo #videomaker #atendimentoaocliente #precificacao #showframe"},
    {"id": "2027-01-11-foto-sem-credito", "data": "2027-01-11", "formato": "carrossel", "tema": "escuro", "pilar": "Dor do fotógrafo", "funcao": "Dica com fonte",
     "titulo": "Usaram tua foto sem crédito? O que a lei diz e a mensagem pronta",
     "legenda": leg("“Foto: reprodução” não é o teu nome. 📷",
                    "A Lei 9.610/98 diz que quem usa tua foto precisa indicar o autor. O STJ já manteve a condenação de uma agência que usou a foto de um fotógrafo nas redes sem autorização.",
                    "Na última tela tem uma mensagem pronta, educada e firme, pra tu mandar.",
                    "Já aconteceu contigo? Conta aqui.",
                    "Conteúdo informativo. Cada caso é um caso: pra processo, procura um advogado.", PS),
     "hashtags": "#fotografo #videomaker #direitoautoral #fotografiaprofissional #showframe",
     "fontes": ["https://www.tjdft.jus.br/institucional/imprensa/campanhas-e-produtos/direito-facil/edicao-semanal/violacao-de-direito-autoral-fotografia",
                "https://www.conjur.com.br/2024-jan-12/uso-irregular-de-fotografia-gera-dano-moral-e-material-decide-stj/"]},
    {"id": "2027-01-13-comissao", "data": "2027-01-13", "formato": "reel", "tema": "escuro", "pilar": "Fundador", "funcao": "Gente",
     "titulo": "“Vocês ficam com parte do meu trabalho?” (Reel com o Gui)",
     "legenda": leg("“Vocês ficam com parte do meu trabalho?” Não. 0% de comissão.\n" + CTA_TOPO,
                    "O valor do job é combinado e pago direto entre tu e o cliente. A Showframe cobra assinatura, que só começa no lançamento, no início de 2027.",
                    f"Fundador paga {PRECO}. Não tem cobrança na inscrição.",
                    "Ficou com outra dúvida? Manda no direct que a gente responde em vídeo."),
     "hashtags": "#fotografo #videomaker #filmmaker #fotografodecasamento #showframe"},
    {"id": "2027-01-17-primeiro-que-responde", "data": "2027-01-17", "formato": "carrossel", "tema": "claro", "pilar": "Dor do fotógrafo", "funcao": "Dor ou história",
     "titulo": "66% dos casais fecham com o primeiro que responde",
     "legenda": leg("66% dos casais fecham com o primeiro fornecedor que responde. ⏱️",
                    "A pesquisa é da Austrália, mas a cena é conhecida: o pedido chega no meio de um job e tu só vê de noite.",
                    "Deixa isto salvo nas respostas rápidas:\n“Oi! Tô em um trabalho agora. Me diz a data, a cidade e o tipo de evento que hoje até as [hora] eu te respondo com valor.”",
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

for nome, dado in (("limpos.json", limpos), ("carrosseis.json", carrosseis), ("posts.json", posts)):
    (AQUI / nome).write_text(json.dumps(dado, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(limpos), "carrosséis limpos ·", len(carrosseis), "do motor antigo ·", len(posts), "posts")

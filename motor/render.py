#!/usr/bin/env python3
"""Motor de artes do Showframe (Instagram 1080x1350).

Uso:
  python3 render.py posts.json pasta_saida [--fonts pasta_fontes] [--only ID]

posts.json: lista de posts. Cada post:
  {"id": "2026-11-30", "tema": "escuro"|"claro", "slides": [ {...}, ... ]}
Tipos de slide:
  capa       {kicker, titulo, sub, num?}     (num: número grande vazado acima do título)
  conversa   {kicker?, titulo?, bolhas:[{lado: in|out|sistema, texto, nome?, hora?, riscado?}], texto?, nota?}
             (balões de conversa grandes; serve de capa e de cena da série do João)
  ponto      {num, titulo, texto}
  frase      {texto, assinatura?}
  lista      {titulo, itens:[{rotulo, texto}], nota?}
  tela       {num?, titulo, texto, tela: busca|chat|proposta|agenda|servicos|perfil|calculadora, dados?}
             (dados: para proposta {tipo, valor, linhas:[[rotulo, valor]]}; para calculadora
              {linhas:[[rotulo, valor]], total})
  fundador   {chamada?, preco?, cta?}        (sempre dourado; preco troca a linha 01,
                                             padrão PRECO_PADRAO abaixo; cta = [texto, apoio],
                                             padrão ["showframe.com.br", "link na bio"])
Em titulo e texto, *palavra* vira destaque em Instrument Serif itálico.
Gera <pasta_saida>/<id>/01.jpg, 02.jpg ...

Fontes: rode setup_fonts.sh antes (baixa do npm para ./fonts).
"""
import argparse, html, json, os, re, sys
from pathlib import Path

ACC = {"escuro": "#E8B94A", "claro": "#A87A1E", "ouro": "#080705"}

# Linha de preço do slide de fundador. Preço do manual (seção 2). Se o preço mudar,
# passe "preco" no slide de fundador da spec ou troque aqui depois da confirmação do Artur.
PRECO_PADRAO = "R$ 34,90/mês nos 6 primeiros meses, depois R$ 74,90"

def esc(s):
    return html.escape(str(s or ""))

def rich(s):
    s = esc(s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    s = re.sub(r"R\$ (?=\d)", "R$&nbsp;", s)
    return s.replace("\n", "<br>")

def fonts_css(fdir):
    f = Path(fdir).resolve()
    def pick(nome):  # aceita qualquer versão baixada pelo setup.sh (5.3.0, 5.3.1, ...)
        ds = sorted(d for d in f.glob(f"fontsource-{nome}-*") if d.is_dir())
        if not ds:
            raise SystemExit(f"fonte {nome} não encontrada em {f}: rode motor/setup.sh")
        return ds[-1] / "files"
    b = pick("bricolage-grotesque")
    m = pick("manrope")
    i = pick("instrument-serif")
    out = []
    for w in (500, 600, 700, 800):
        out.append(f"@font-face{{font-family:'Bricolage';font-weight:{w};src:url('file://{b}/bricolage-grotesque-latin-{w}-normal.woff2')}}")
    for w in (400, 500, 600, 700, 800):
        out.append(f"@font-face{{font-family:'Manrope';font-weight:{w};src:url('file://{m}/manrope-latin-{w}-normal.woff2')}}")
    out.append(f"@font-face{{font-family:'Instrument';font-style:italic;src:url('file://{i}/instrument-serif-latin-400-italic.woff2')}}")
    return "\n".join(out)

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;overflow:hidden}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Manrope,sans-serif;-webkit-font-smoothing:antialiased}
.escuro{background:#080705;color:#F4EFE6;--acc:#E8B94A;--mut:#A39A8A;--line:rgba(232,185,74,.28);--card:#14110C;--bub:#1F1B15}
.claro{background:#F7F3EC;color:#14110C;--acc:#A87A1E;--mut:#6B6255;--line:rgba(168,122,30,.30);--card:#EFE8DC;--bub:#FFFFFF}
.ouro{background:#E8B94A;color:#080705;--acc:#080705;--mut:rgba(8,7,5,.72);--line:rgba(8,7,5,.25);--card:rgba(8,7,5,.08)}
.escuro .glow{position:absolute;inset:0;background:radial-gradient(900px 700px at 85% 8%,rgba(232,185,74,.10),transparent 60%)}
.claro .glow{position:absolute;inset:0;background:radial-gradient(900px 700px at 85% 8%,rgba(232,185,74,.18),transparent 60%)}
.ouro .glow{position:absolute;inset:0;background:radial-gradient(900px 800px at 15% 0%,rgba(255,255,255,.28),transparent 60%)}
.c{position:absolute;width:58px;height:58px;border-color:var(--acc);border-style:solid;border-width:0;opacity:.9}
.c.tl{top:46px;left:46px;border-top-width:4px;border-left-width:4px}
.c.tr{top:46px;right:46px;border-top-width:4px;border-right-width:4px}
.c.bl{bottom:46px;left:46px;border-bottom-width:4px;border-left-width:4px}
.c.br{bottom:46px;right:46px;border-bottom-width:4px;border-right-width:4px}
.hd{position:absolute;top:80px;left:120px;right:120px;display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:21px;letter-spacing:.34em;text-transform:uppercase}
.hd .pg{letter-spacing:.12em;color:var(--mut);font-weight:700}
.ft{position:absolute;bottom:80px;left:120px;right:120px;display:flex;justify-content:space-between;align-items:center;font-size:24px;font-weight:700;color:var(--mut)}
.ft .go{color:var(--acc);font-weight:800}
.body{position:absolute;top:190px;left:120px;right:120px;bottom:190px;display:flex;flex-direction:column}
em{font-family:Instrument,serif;font-style:italic;font-weight:400;color:var(--acc);letter-spacing:0}
.kicker{align-self:flex-start;border:2px solid var(--acc);color:var(--acc);border-radius:999px;padding:12px 26px;font-weight:800;font-size:24px;letter-spacing:.16em;text-transform:uppercase}
.ttl{font-family:Bricolage,sans-serif;font-weight:800;letter-spacing:-.025em;line-height:.98}
.capa .ttl{font-size:112px;margin-top:auto}
.capa .ttl em{font-size:1.08em}
.capa .sub{font-size:38px;line-height:1.35;color:var(--mut);margin-top:40px;font-weight:600;max-width:820px}
.capa .rule{height:4px;width:120px;background:var(--acc);margin-top:48px}
.capa .cnum{font-family:Bricolage;font-weight:800;font-size:250px;line-height:.85;color:transparent;-webkit-text-stroke:3px var(--acc);letter-spacing:-.04em;margin-top:56px;white-space:nowrap}
.capa .cnum+.ttl{font-size:92px}
.conversa .chat{display:flex;flex-direction:column;gap:22px;margin:auto 0}
.conversa .chat.grande .bub{font-size:58px;padding:36px 44px;border-radius:52px}
.conversa .chat.grande .bub .who{font-size:30px}.conversa .chat.grande .bub .hr{font-size:26px}
.conversa .chat.grande .sys{font-size:30px}
.conversa .kicker+.chat{margin-top:auto}
.bub{max-width:84%;padding:28px 34px;border-radius:42px;font-size:40px;line-height:1.3;font-weight:600}
.bub.in{align-self:flex-start;background:var(--bub);border-bottom-left-radius:10px}
.claro .bub.in{box-shadow:0 8px 24px rgba(40,30,10,.10)}
.escuro .bub.in{border:2px solid rgba(244,239,230,.08)}
.bub.out{align-self:flex-end;background:#E8B94A;color:#080705;border-bottom-right-radius:10px}
.bub .who{font-size:25px;font-weight:800;color:var(--acc);margin-bottom:8px;letter-spacing:.02em}
.bub .hr{font-size:22px;font-weight:700;opacity:.55;margin-top:10px;text-align:right}
.bub.risc{opacity:.8}.bub.risc .t{text-decoration:line-through;text-decoration-thickness:4px}
.risc-l{align-self:flex-end;font-size:23px;font-weight:800;color:var(--mut);letter-spacing:.1em;text-transform:uppercase;margin-top:-6px}
.sys{align-self:center;border:2px solid var(--line);border-radius:999px;padding:12px 28px;font-size:25px;font-weight:800;color:var(--acc);letter-spacing:.03em}
.conversa .ttl{font-size:84px;margin-top:44px}
.conversa .txt{font-size:36px;line-height:1.4;font-weight:500;margin-top:24px;opacity:.92;max-width:860px}
.conversa .cnota{font-size:24px;color:var(--mut);font-weight:700;margin-top:20px;letter-spacing:.03em}
.ponto .num{font-family:Bricolage;font-weight:800;font-size:230px;line-height:.8;color:transparent;-webkit-text-stroke:3px var(--acc);letter-spacing:-.04em}
.ponto .ttl{font-size:76px;margin-top:auto}
.ponto .txt{font-size:39px;line-height:1.42;font-weight:500;margin-top:36px;color:inherit;opacity:.92;max-width:840px}
.frase .q{font-family:Bricolage;font-weight:800;font-size:200px;line-height:.6;color:var(--acc)}
.frase .ttl{font-family:Instrument,serif;font-style:italic;font-weight:400;font-size:104px;line-height:1.04;letter-spacing:-.01em;margin-top:auto}
.frase .ttl em{font-family:Bricolage;font-style:normal;font-weight:800;font-size:.86em;letter-spacing:-.02em}
.frase .ass{font-size:30px;font-weight:700;color:var(--mut);margin-top:44px;letter-spacing:.04em}
.lista .ttl{font-size:72px}
.lista .rows{margin-top:auto;display:flex;flex-direction:column}
.lista .row{display:flex;gap:36px;align-items:baseline;padding:26px 0;border-top:2px solid var(--line)}
.lista .row:last-child{border-bottom:2px solid var(--line)}
.lista .rot{font-family:Bricolage;font-weight:800;font-size:40px;color:var(--acc);min-width:250px;letter-spacing:-.01em}
.lista .t{font-size:34px;line-height:1.35;font-weight:600}
.lista .nota{font-size:26px;color:var(--mut);margin-top:30px;font-weight:600}
.tela .top{display:flex;flex-direction:column;max-width:840px}
.tela .step{font-family:Bricolage;font-weight:800;font-size:30px;color:var(--acc);letter-spacing:.06em}
.tela .ttl{font-size:68px;margin-top:14px}
.tela .txt{font-size:34px;line-height:1.4;font-weight:500;margin-top:24px;opacity:.92}
.tela .ilu{font-size:22px;color:var(--mut);font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin-top:22px}
.phone{position:absolute;right:110px;top:600px;width:560px;height:1060px;transform:scale(1.16);transform-origin:top right;border-radius:72px;background:#050403;padding:16px;box-shadow:0 40px 90px rgba(0,0,0,.45),0 0 0 2px rgba(232,185,74,.35)}
.claro .phone{box-shadow:0 40px 90px rgba(40,30,10,.25),0 0 0 2px rgba(168,122,30,.45)}
.scr{width:100%;height:100%;border-radius:58px;background:#0E0C09;color:#F4EFE6;overflow:hidden;padding:34px 30px;font-family:Manrope;position:relative}
.sb{display:flex;justify-content:space-between;font-size:20px;font-weight:700;color:#A39A8A;margin-bottom:26px;padding:0 8px}
.island{position:absolute;top:22px;left:50%;transform:translateX(-50%);width:150px;height:40px;border-radius:20px;background:#050403}
.app-h{font-family:Bricolage;font-weight:800;font-size:38px;margin:8px 4px 22px}
.inp{background:#1A1712;border:1.5px solid rgba(232,185,74,.35);border-radius:22px;padding:20px 22px;font-size:23px;font-weight:600;color:#F4EFE6}
.chips{display:flex;gap:10px;margin:18px 0 22px;flex-wrap:wrap}
.chip{border:1.5px solid rgba(244,239,230,.18);border-radius:999px;padding:9px 18px;font-size:19px;font-weight:700;color:#CFC6B6}
.chip.on{background:#E8B94A;color:#080705;border-color:#E8B94A}
.card{background:#1A1712;border-radius:26px;padding:22px;margin-bottom:16px}
.pr{display:flex;gap:16px;align-items:center}
.av{width:72px;height:72px;border-radius:50%;background:linear-gradient(135deg,#E8B94A,#8A6418);display:flex;align-items:center;justify-content:center;font-family:Bricolage;font-weight:800;font-size:26px;color:#080705;flex:none}
.nm{font-family:Bricolage;font-weight:800;font-size:27px;display:flex;align-items:center;gap:10px}
.badge{background:#E8B94A;color:#080705;border-radius:999px;font-family:Manrope;font-size:15px;font-weight:800;padding:4px 12px;letter-spacing:.04em}
.meta{font-size:19px;color:#A39A8A;font-weight:600;margin-top:4px}
.thumbs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:18px 0}
.th{height:120px;border-radius:14px}
.t1{background:linear-gradient(160deg,#3a2f1c,#1b1610 60%,#5a4522)}
.t2{background:linear-gradient(200deg,#2b2a2f,#121114 55%,#4b3f2d)}
.t3{background:linear-gradient(140deg,#4d3a20,#16120c 50%,#2f2a24)}
.btn{background:#E8B94A;color:#080705;border-radius:18px;text-align:center;padding:16px;font-weight:800;font-size:21px}
.btn.gh{background:transparent;color:#F4EFE6;border:1.5px solid rgba(244,239,230,.25)}
.sk{height:22px;border-radius:11px;background:#221E17;margin:10px 0}
.msgs{display:flex;flex-direction:column;gap:16px;margin-top:10px}
.bb{max-width:82%;padding:18px 20px;border-radius:24px;font-size:22px;line-height:1.38;font-weight:600}
.bb.in{background:#221E17;align-self:flex-start;border-bottom-left-radius:8px}
.bb.out{background:#E8B94A;color:#080705;align-self:flex-end;border-bottom-right-radius:8px}
.hm{font-size:16px;color:#7E7566;font-weight:700;margin-top:6px}
.chdr{display:flex;align-items:center;gap:14px;padding-bottom:18px;border-bottom:1.5px solid #221E17;margin-bottom:12px}
.chdr .av{width:56px;height:56px;font-size:20px}
.kv{display:flex;justify-content:space-between;padding:15px 0;border-bottom:1.5px solid #2A251D;font-size:22px}
.kv span:first-child{color:#A39A8A;font-weight:600}.kv span:last-child{font-weight:800}
.big{font-family:Bricolage;font-weight:800;font-size:46px;color:#E8B94A;margin:6px 0 4px}
.row2{display:flex;gap:10px;margin-top:16px}.row2 .btn{flex:1;font-size:19px;padding:14px 8px}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:8px;text-align:center;margin-top:10px}
.cal .d{font-size:17px;color:#7E7566;font-weight:800;padding:6px 0}
.cal .n{font-size:21px;font-weight:700;padding:13px 0;border-radius:14px;background:#17140F}
.cal .n.x{background:transparent}
.cal .n.on{background:#E8B94A;color:#080705;font-weight:800}
.ev{display:flex;gap:14px;align-items:center;margin-top:18px;background:#1A1712;border-radius:20px;padding:18px;border-left:6px solid #E8B94A}
.ev b{font-family:Bricolage;font-size:24px}.ev div div{font-size:18px;color:#A39A8A;font-weight:600;margin-top:2px}
.pk{display:flex;justify-content:space-between;align-items:center}
.pk .pn{font-family:Bricolage;font-weight:800;font-size:25px}
.pk .pp{font-weight:800;font-size:22px;color:#E8B94A}
.pk .pd{font-size:18px;color:#A39A8A;font-weight:600;margin-top:6px;line-height:1.35}
.tag{display:inline-block;margin-top:10px;background:rgba(232,185,74,.14);color:#E8B94A;border-radius:999px;padding:5px 12px;font-size:15px;font-weight:800}
.cover{height:150px;border-radius:24px;background:linear-gradient(135deg,#3a2f1c,#0E0C09 70%);margin:-6px -6px 0}
.tabs{display:flex;gap:22px;font-size:20px;font-weight:800;color:#7E7566;margin:20px 4px 14px}.tabs .on{color:#F4EFE6;border-bottom:3px solid #E8B94A;padding-bottom:6px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.grid3 .th{height:150px;border-radius:10px}
.fundador .ttl{font-size:118px;margin-top:22px}
.fundador .lead{font-size:34px;line-height:1.38;font-weight:700;max-width:860px}
.fundador ul{list-style:none;margin-top:auto;display:flex;flex-direction:column;gap:0}
.fundador li{font-size:34px;font-weight:700;padding:22px 0;border-top:2.5px solid rgba(8,7,5,.22);display:flex;gap:22px;align-items:baseline}
.fundador li b{font-family:Bricolage;font-weight:800;font-size:34px;min-width:44px}
.fundador .cta{margin-top:40px;background:#080705;color:#E8B94A;border-radius:999px;padding:30px 44px;font-family:Bricolage;font-weight:800;font-size:40px;display:flex;justify-content:space-between;align-items:center}
.fundador .cta span{color:#F4EFE6;font-family:Manrope;font-size:28px;font-weight:700}
"""

FIT_JS = """
document.fonts.ready.then(()=>{
  const body=document.querySelector('.body');
  const t=document.querySelector('[data-fit]');
  if(t&&body){let fs=parseFloat(getComputedStyle(t).fontSize),i=0;
    while(body.scrollHeight>body.clientHeight+1&&i<60){fs-=2;t.style.fontSize=fs+'px';i++;}}
  document.body.setAttribute('data-ready','1');
});
"""

def phone(kind, dados=None):
    dados = dados or {}
    sb = '<div class="island"></div><div class="sb"><span>9:41</span><span>●●● 5G</span></div>'
    exemplo = ('<div class="pr"><div class="av">AS</div><div><div class="nm">Alisson Silva <span class="badge">FUNDADOR</span></div>'
            '<div class="meta">Foto e vídeo · Belo Horizonte, MG</div></div></div>')
    if kind == "busca":
        inner = (f'{sb}<div class="app-h">Buscar</div><div class="inp">🔍  Casamento em Belo Horizonte</div>'
                 '<div class="chips"><span class="chip on">Casamento</span><span class="chip">Ensaio</span><span class="chip">Vídeo</span><span class="chip">Evento</span></div>'
                 f'<div class="card">{exemplo}<div class="thumbs"><div class="th t1"></div><div class="th t2"></div><div class="th t3"></div></div>'
                 '<div class="btn">Pedir orçamento</div></div>'
                 '<div class="card"><div class="pr"><div class="av" style="background:#2A251D"></div><div style="flex:1"><div class="sk" style="width:70%"></div><div class="sk" style="width:45%"></div></div></div></div>'
                 '<div class="card"><div class="pr"><div class="av" style="background:#2A251D"></div><div style="flex:1"><div class="sk" style="width:60%"></div><div class="sk" style="width:50%"></div></div></div></div>')
    elif kind == "chat":
        inner = (f'{sb}<div class="chdr"><div class="av">AS</div><div><div class="nm" style="font-size:25px">Alisson Silva <span class="badge">FUNDADOR</span></div><div class="meta">Pedido de orçamento</div></div></div>'
                 '<div class="msgs"><div class="bb in">Oi, Alisson! Vi teu portfólio. Casamento dia 12/06/2027 em BH, umas 8 horas. Você tem a data livre?<div class="hm">19:02</div></div>'
                 '<div class="bb out">Oi! Tenho sim 😊 Me conta como você imagina o dia que eu já te mando a proposta.<div class="hm" style="color:rgba(8,7,5,.6)">19:04</div></div>'
                 '<div class="bb in">Cerimônia às 16h e festa no mesmo lugar. Queria foto e vídeo.<div class="hm">19:06</div></div></div>'
                 '<div class="inp" style="position:absolute;left:30px;right:30px;bottom:40px;font-size:21px;color:#7E7566">Escreva uma mensagem…</div>')
    elif kind == "proposta" and dados:
        kv = "".join(f'<div class="kv"{" style=\'border:0\'" if i == len(dados["linhas"]) - 1 else ""}><span>{esc(a)}</span><span>{esc(b)}</span></div>'
                     for i, (a, b) in enumerate(dados["linhas"]))
        inner = (f'{sb}<div class="app-h">Proposta</div><div class="card"><div class="meta" style="font-weight:800;letter-spacing:.08em">{esc(dados["tipo"])}</div>'
                 f'<div class="big">{esc(dados["valor"])}</div>{kv}'
                 '<div class="row2"><div class="btn">Aceitar</div><div class="btn gh">Negociar</div><div class="btn gh">Recusar</div></div></div>'
                 '<div class="meta" style="padding:6px 10px;line-height:1.4">O pagamento é combinado entre vocês. A proposta registra o valor e o sinal.</div>')
    elif kind == "calculadora":
        kv = "".join(f'<div class="kv"><span>{esc(a)}</span><span>{esc(b)}</span></div>' for a, b in dados["linhas"])
        inner = (f'{sb}<div class="app-h">Calculadora de preço</div><div class="card">'
                 f'<div class="meta" style="font-weight:800;letter-spacing:.08em">PREÇO SUGERIDO</div><div class="big">{esc(dados["total"])}</div>{kv}'
                 '<div class="btn" style="margin-top:16px">Usar na proposta</div></div>')
    elif kind == "proposta":
        inner = (f'{sb}<div class="app-h">Proposta</div><div class="card"><div class="meta" style="font-weight:800;letter-spacing:.08em">CASAMENTO · FOTO E VÍDEO</div>'
                 '<div class="big">R$ 4.800</div>'
                 '<div class="kv"><span>Data</span><span>12/06/2027</span></div><div class="kv"><span>Duração</span><span>8 horas</span></div>'
                 '<div class="kv"><span>Local</span><span>Belo Horizonte, MG</span></div><div class="kv" style="border:0"><span>Sinal</span><span>30% · R$ 1.440</span></div>'
                 '<div class="row2"><div class="btn">Aceitar</div><div class="btn gh">Negociar</div><div class="btn gh">Recusar</div></div></div>'
                 '<div class="meta" style="padding:6px 10px;line-height:1.4">O pagamento é combinado entre vocês. A proposta registra o valor e o sinal.</div>')
    elif kind == "agenda":
        days = "".join(f'<div class="d">{d}</div>' for d in "DSTQQSS")
        cells = '<div class="n x"></div><div class="n x"></div>'  # junho/2027 começa numa terça
        for n in range(1, 31):
            cells += f'<div class="n{" on" if n == 12 else ""}">{n}</div>'
        inner = (f'{sb}<div class="app-h">Agenda</div><div class="meta" style="font-size:22px;font-weight:800;color:#F4EFE6;margin:0 4px">Junho de 2027</div>'
                 f'<div class="cal">{days}{cells}</div>'
                 '<div class="ev"><div><b>Sáb, 12 · Casamento</b><div>Reservado ao aceitar a proposta</div></div></div>')
    elif kind == "servicos":
        def pk(n, p, d, tag=""):
            t = f'<span class="tag">{tag}</span>' if tag else ""
            return f'<div class="card"><div class="pk"><span class="pn">{n}</span><span class="pp">{p}</span></div><div class="pd">{d}</div>{t}</div>'
        inner = (f'{sb}<div class="card" style="background:transparent;padding:4px 4px 0">{exemplo}</div>'
                 '<div class="tabs"><span>Portfólio</span><span class="on">Serviços</span><span>Avaliações</span></div>'
                 + pk("Essencial", "R$ 2.400", "Cerimônia e retratos · 4 h · 300 fotos editadas")
                 + pk("Dia inteiro", "R$ 3.900", "Do making of à festa · 8 h · 600 fotos · prévia em 7 dias", "MAIS ESCOLHIDO")
                 + pk("Completo", "R$ 5.800", "Dia inteiro + vídeo de 5 min + segundo fotógrafo"))
    else:  # perfil
        inner = (f'{sb}<div class="cover"></div><div class="card" style="background:transparent;padding:14px 4px 0;margin-top:-40px">{exemplo}</div>'
                 '<div class="tabs"><span class="on">Portfólio</span><span>Serviços</span><span>Avaliações</span></div>'
                 '<div class="grid3">' + "".join(f'<div class="th t{(k % 3) + 1}"></div>' for k in range(9)) + '</div>'
                 '<div class="btn" style="margin-top:18px">Pedir orçamento</div>')
    return f'<div class="phone"><div class="scr">{inner}</div></div>'

def slide_html(sl, tema, idx, total, fcss):
    tipo = sl["tipo"]
    cls = "ouro" if tipo == "fundador" else tema
    pg = f"{idx:02d}/{total:02d}"
    go = '<span class="go">arrasta →</span>' if idx == 1 and total > 1 else ""
    if tipo == "capa":
        k = f'<div class="kicker">{esc(sl.get("kicker"))}</div>' if sl.get("kicker") else ""
        n = f'<div class="cnum">{esc(sl["num"])}</div>' if sl.get("num") else ""
        body = f'{k}{n}<div class="ttl" data-fit>{rich(sl["titulo"])}</div><div class="sub">{rich(sl.get("sub"))}</div><div class="rule"></div>'
    elif tipo == "conversa":
        k = f'<div class="kicker">{esc(sl.get("kicker"))}</div>' if sl.get("kicker") else ""
        bs = ""
        for b in sl["bolhas"]:
            if b["lado"] == "sistema":
                bs += f'<div class="sys">{rich(b["texto"])}</div>'
                continue
            who = f'<div class="who">{esc(b["nome"])}</div>' if b.get("nome") else ""
            hr = f'<div class="hr">{esc(b["hora"])}</div>' if b.get("hora") else ""
            bs += f'<div class="bub {b["lado"]}{" risc" if b.get("riscado") else ""}">{who}<div class="t">{rich(b["texto"])}</div>{hr}</div>'
            if b.get("riscado"):
                bs += '<div class="risc-l">apagou antes de enviar</div>'
        t = f'<div class="ttl" data-fit>{rich(sl["titulo"])}</div>' if sl.get("titulo") else ""
        x = f'<div class="txt">{rich(sl["texto"])}</div>' if sl.get("texto") else ""
        nt = f'<div class="cnota">{rich(sl["nota"])}</div>' if sl.get("nota") else ""
        g = " grande" if sl.get("grande") else ""
        body = f'{k}<div class="chat{g}">{bs}</div>{t}{x}{nt}'
    elif tipo == "ponto":
        body = (f'<div class="num">{esc(sl.get("num"))}</div><div class="ttl" data-fit>{rich(sl["titulo"])}</div>'
                f'<div class="txt">{rich(sl.get("texto"))}</div>')
    elif tipo == "frase":
        a = f'<div class="ass">{esc(sl.get("assinatura"))}</div>' if sl.get("assinatura") else ""
        body = f'<div class="q">“</div><div class="ttl" data-fit>{rich(sl["texto"])}</div>{a}'
    elif tipo == "lista":
        rows = "".join(f'<div class="row"><div class="rot">{esc(r["rotulo"])}</div><div class="t">{rich(r["texto"])}</div></div>' for r in sl["itens"])
        n = f'<div class="nota">{rich(sl["nota"])}</div>' if sl.get("nota") else ""
        body = f'<div class="ttl" data-fit>{rich(sl["titulo"])}</div><div class="rows">{rows}</div>{n}'
    elif tipo == "tela":
        st = f'<div class="step">{esc(sl["num"])}</div>' if sl.get("num") else ""
        body = (f'<div class="top">{st}<div class="ttl">{rich(sl["titulo"])}</div><div class="txt">{rich(sl.get("texto"))}</div>'
                '<div class="ilu">Tela ilustrativa · perfil fictício</div></div>')
        body += "</div>" + phone(sl.get("tela", "perfil"), sl.get("dados")) + "<div>"
    elif tipo == "fundador":
        cta = sl.get("cta") or ["showframe.com.br", "link na bio"]
        lead = f'<div class="lead">{rich(sl.get("chamada"))}</div>' if sl.get("chamada") else ""
        body = (f'{lead}<div class="ttl">Seja um dos<br>50 fundadores</div><ul>'
                f'<li><b>01</b><span>{rich(sl.get("preco") or PRECO_PADRAO)}</span></li>'
                '<li><b>02</b>Selo dourado de fundador, para sempre</li>'
                '<li><b>03</b>Seus posts na frente nos 6 primeiros meses</li>'
                '<li><b>04</b>Sem cobrança na inscrição</li></ul>'
                f'<div class="cta">{esc(cta[0])} <span>{esc(cta[1])}</span></div>')
    else:
        raise ValueError(f"tipo desconhecido: {tipo}")
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{fcss}{CSS}</style></head>
<body><div class="s {tipo} {cls}"><div class="glow"></div>
<div class="c tl"></div><div class="c tr"></div><div class="c bl"></div><div class="c br"></div>
<div class="hd"><span>Showframe</span><span class="pg">{pg}</span></div>
<div class="body">{body}</div>
<div class="ft"><span>@showwframe</span>{go}</div></div>
<script>{FIT_JS}</script></body></html>"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("posts"); ap.add_argument("out")
    ap.add_argument("--fonts", default=str(Path(__file__).resolve().parent.parent / "fonts"))
    ap.add_argument("--only")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    posts = json.load(open(a.posts, encoding="utf-8"))
    fcss = fonts_css(a.fonts)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=exe, args=["--allow-file-access-from-files"])
        pg = br.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for post in posts:
            if a.only and post["id"] != a.only:
                continue
            d = out / post["id"]; d.mkdir(parents=True, exist_ok=True)
            tot = len(post["slides"])
            for i, sl in enumerate(post["slides"], 1):
                h = d / f"{i:02d}.html"
                h.write_text(slide_html(sl, post["tema"], i, tot, fcss), encoding="utf-8")
                pg.goto(h.resolve().as_uri())
                pg.wait_for_selector("body[data-ready='1']", timeout=15000)
                pg.screenshot(path=str(d / f"{i:02d}.jpg"), type="jpeg", quality=92)
                h.unlink()
            print("ok", post["id"], tot)
        br.close()

if __name__ == "__main__":
    main()

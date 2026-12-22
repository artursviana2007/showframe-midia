#!/usr/bin/env python3
"""Motor "limpo" do Showframe: carrosséis de dica, dado e dor (Instagram 1080x1350).

É o estilo dos posts de 22/12/2026 em diante: fundo chapado, título grande, uma fonte citada
e NENHUMA tela do app. O render.py continua valendo para prova real e para o slide de fundador.

Uso:
  python3 limpo.py posts.json pasta_saida [--fonts pasta_fontes] [--only ID]

posts.json: lista de posts. Cada post:
  {"id": "2027-01-04-mei-2027", "fundo": "ouro"|"branco"|"preto"|"creme", "slides": [ {...}, ... ]}
Campos comuns de um slide: tipo, titulo, fonte? (linha pequena com a fonte), fundo? (troca só naquele slide),
  destaque? (frase forte no pé do slide), cta? [texto, apoio] (bloco de chamada), sem_seta? (tira o "arrasta").
Tipos:
  capa     {titulo, numero?, texto?}
  barras   {titulo, barras:[[rotulo, valor, texto_do_valor], ...], texto?}
  linhas   {titulo, itens:[[rotulo, texto], ...], texto?}
  texto    {titulo, paragrafos:[...]}
  bolha    {titulo, bolha, texto?}
  numero   {numero, titulo, texto?}
  conta    {titulo, linhas:[[rotulo, valor], ...], total:[rotulo, valor], texto?}   (visual de recibo)
  colunas  {titulo, colunas:[[rotulo, valor, cor?], ...], texto?}   (cor: "alta", "baixa" ou nada)
  imagem   {arquivo, seta?}   (usa uma arte pronta 1080x1350; seta=true só acrescenta o "arrasta")
Em titulo, texto e destaque, *palavra* vira destaque em Instrument Serif itálico; em texto, **palavra** vira negrito.
Gera <pasta_saida>/<id>/01.jpg, 02.jpg ...
"""
import argparse, html, json, os, re, shutil
from pathlib import Path

FUNDOS = {
    "ouro":   dict(num="#120D07", bg="#E8B84A", ink="#120D07", acc="#7A2E12", mut="rgba(18,13,7,.74)", bloco="#120D07", blocot="#E8B84A", bolha="#FEFDF8"),
    "branco": dict(num="#E8B84A", bg="#FEFDF8", ink="#17140D", acc="#94690F", mut="rgba(23,20,13,.72)", bloco="#17140D", blocot="#E8B84A", bolha="#EFE7D8"),
    "creme":  dict(num="#17140D", bg="#F4EEE2", ink="#17140D", acc="#94690F", mut="rgba(23,20,13,.70)", bloco="#17140D", blocot="#E8B84A", bolha="#FFFFFF"),
    "preto":  dict(num="#E8B84A", bg="#0C0C0C", ink="#F5F0E6", acc="#E8B84A", mut="rgba(245,240,230,.78)", bloco="#E8B84A", blocot="#120D07", bolha="#FEFDF8"),
}


def esc(s):
    return html.escape(str(s or ""))


def rich(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    s = re.sub(r"R\$ (?=\d)", "R$&nbsp;", s)
    return s.replace("\n", "<br>")


def fonts_css(fdir):
    f = Path(fdir).resolve()

    def pick(nome):
        ds = sorted(d for d in f.glob(f"fontsource-{nome}-*") if d.is_dir())
        if not ds:
            raise SystemExit(f"fonte {nome} não encontrada em {f}: rode motor/setup.sh")
        return ds[-1] / "files"

    b, m, i, p = (pick(n) for n in ("bricolage-grotesque", "manrope", "instrument-serif", "ibm-plex-mono"))
    out = [f"@font-face{{font-family:'Bricolage';font-weight:{w};src:url('file://{b}/bricolage-grotesque-latin-{w}-normal.woff2')}}" for w in (700, 800)]
    out += [f"@font-face{{font-family:'Manrope';font-weight:{w};src:url('file://{m}/manrope-latin-{w}-normal.woff2')}}" for w in (500, 600, 700, 800)]
    out += [f"@font-face{{font-family:'Plex';font-weight:{w};src:url('file://{p}/ibm-plex-mono-latin-{w}-normal.woff2')}}" for w in (500, 700)]
    out.append(f"@font-face{{font-family:'Instrument';font-style:italic;src:url('file://{i}/instrument-serif-latin-400-italic.woff2')}}")
    return "\n".join(out)


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;overflow:hidden}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;background:var(--bg);color:var(--ink);font-family:Manrope,sans-serif;-webkit-font-smoothing:antialiased}
.b{position:absolute;inset:88px 72px 56px;display:flex;flex-direction:column}
.m{flex:1;min-height:0;display:flex;flex-direction:column}
h1{font-family:Bricolage,sans-serif;font-weight:800;font-size:100px;line-height:1.08;letter-spacing:-.022em}
em{font-family:Instrument,serif;font-style:italic;font-weight:400;color:var(--acc);letter-spacing:-.005em;font-size:1.1em;line-height:.9}
.capa h1{font-size:118px;line-height:1.04}
.x{font-size:43px;line-height:1.42;font-weight:500;margin-top:44px}
.x b{font-weight:800}
.x em{font-size:1.12em}
.n{font-family:Bricolage;font-weight:800;font-size:236px;line-height:.86;letter-spacing:-.045em;margin:66px 0 6px;white-space:nowrap;color:var(--num)}
.numero .n{font-size:420px;margin:14px 0 40px}
.numero h1{font-size:86px;line-height:1.06}
.numero .x{font-size:40px;margin-top:30px;color:var(--mut)}
.bars{margin-top:78px;display:flex;flex-direction:column;gap:42px}
.bars .r{font-size:42px;font-weight:800;margin-bottom:14px}
.bars .l{display:flex;align-items:center;gap:28px}
.bars i{display:block;height:100px;background:var(--ink);border-radius:10px;flex:none}
.bars .v{font-family:Bricolage;font-weight:800;font-size:66px;letter-spacing:-.02em;white-space:nowrap}
.cols{flex:1;min-height:0;margin-top:40px;display:flex;gap:12px;align-items:stretch}
.cols div{flex:1;display:flex;flex-direction:column;justify-content:flex-end;text-align:center;font-weight:800;font-size:25px}
.cols i{display:block;margin:12px 0 10px;border-radius:10px;background:#CFC4B0;flex:none}
.cols .alta i{background:#E8B84A}.cols .baixa i{background:#B3291B}
.cols span{font-size:27px;font-weight:700}
.colunas .x{margin-top:26px}
.rows{margin-top:56px}
.rows div{border-top:3px solid var(--ink);padding:27px 0 30px}
.rows b{display:block;font-family:Bricolage;font-weight:800;font-size:50px;line-height:1.12;letter-spacing:-.012em}
.rows span{display:block;font-size:37px;line-height:1.36;font-weight:500;color:var(--mut);margin-top:9px}
.rows+.x{margin-top:6px}
.bol{margin-top:62px;background:var(--bolha);color:#17140D;border-radius:46px;border-bottom-left-radius:12px;padding:46px 50px;font-size:45px;line-height:1.42;font-weight:500}
.bol b{font-weight:800}
.rec{margin:58px auto 0;width:850px;background:#FEFDF8;color:#17140D;padding:46px 56px 62px;transform:rotate(-1.6deg);box-shadow:0 26px 60px rgba(70,45,0,.28);clip-path:polygon(0 0,100% 0,100% calc(100% - 22px),97.5% 100%,95% calc(100% - 22px),92.5% 100%,90% calc(100% - 22px),87.5% 100%,85% calc(100% - 22px),82.5% 100%,80% calc(100% - 22px),77.5% 100%,75% calc(100% - 22px),72.5% 100%,70% calc(100% - 22px),67.5% 100%,65% calc(100% - 22px),62.5% 100%,60% calc(100% - 22px),57.5% 100%,55% calc(100% - 22px),52.5% 100%,50% calc(100% - 22px),47.5% 100%,45% calc(100% - 22px),42.5% 100%,40% calc(100% - 22px),37.5% 100%,35% calc(100% - 22px),32.5% 100%,30% calc(100% - 22px),27.5% 100%,25% calc(100% - 22px),22.5% 100%,20% calc(100% - 22px),17.5% 100%,15% calc(100% - 22px),12.5% 100%,10% calc(100% - 22px),7.5% 100%,5% calc(100% - 22px),2.5% 100%,0 calc(100% - 22px))}
.rec p{display:flex;justify-content:space-between;gap:20px;font-family:Plex,monospace;font-weight:700;font-size:42px;line-height:1.9}
.conta .rec{margin:auto}
.rec .t{border-top:5px dashed #17140D;margin-top:20px;padding-top:22px;align-items:flex-end;font-size:44px;line-height:1.1}
.rec .t span:last-child{font-family:Bricolage;font-weight:800;font-size:124px;line-height:.92;letter-spacing:-.03em}
.dq{font-size:45px;line-height:1.34;font-weight:800;margin-top:auto;padding-top:26px}
.preto .dq{color:var(--acc)}
.cta{margin-top:auto;background:var(--bloco);color:var(--blocot);border-radius:32px;padding:38px 46px}
.cta b{display:block;font-family:Bricolage;font-weight:800;font-size:58px;line-height:1.08;letter-spacing:-.018em}
.cta span{display:block;font-size:31px;font-weight:700;margin-top:10px;opacity:.92}
.f{font-size:26px;line-height:1.34;font-weight:500;color:var(--mut);margin-top:30px}
.r0{display:flex;justify-content:space-between;align-items:center;margin-top:26px;font-size:27px;font-weight:600;color:var(--mut)}
.r0 b{color:var(--ink);font-weight:800}
.img{position:absolute;inset:0;width:1080px;height:1350px}
.sobre{position:absolute;right:72px;bottom:46px;font-size:27px;font-weight:800;color:#120D07}
"""

FIT_JS = """
document.fonts.ready.then(()=>{
  const m=document.querySelector('.m'),h=document.querySelector('h1');
  if(m&&h){let fs=parseFloat(getComputedStyle(h).fontSize),i=0;
    while(m.scrollHeight>m.clientHeight+1&&i<40){fs-=2;h.style.fontSize=fs+'px';i++}}
  document.body.setAttribute('data-sobra',m?String(m.scrollHeight-m.clientHeight):'0');
  document.body.setAttribute('data-ready','1');
});
"""


def slide_html(sl, fundo, idx, total, fcss):
    c = FUNDOS[sl.get("fundo") or fundo]
    vs = ";".join(f"--{k}:{v}" for k, v in c.items())
    t = sl["tipo"]
    h1 = f'<h1>{rich(sl["titulo"])}</h1>' if sl.get("titulo") else ""
    x = f'<div class="x">{rich(sl["texto"])}</div>' if sl.get("texto") else ""
    if t == "capa":
        n = f'<div class="n">{esc(sl["numero"])}</div>' if sl.get("numero") else ""
        m = h1 + n + x
    elif t == "numero":
        m = f'<div class="n">{esc(sl["numero"])}</div>' + h1 + x
    elif t == "barras":
        topo = max(v for _, v, _ in sl["barras"])
        m = h1 + '<div class="bars">' + "".join(
            f'<div><div class="r">{esc(r)}</div><div class="l"><i style="width:{round(600 * v / topo)}px"></i><span class="v">{rich(tx)}</span></div></div>'
            for r, v, tx in sl["barras"]) + "</div>" + x
    elif t == "colunas":
        topo = max(c[1] for c in sl["colunas"])
        m = h1 + '<div class="cols">' + "".join(
            f'<div class="{esc(c[2]) if len(c) > 2 else ""}">{str(c[1]).replace(".", ",")}<i style="height:{round(620 * c[1] / topo)}px"></i><span>{esc(c[0])}</span></div>'
            for c in sl["colunas"]) + "</div>" + x
    elif t == "linhas":
        m = h1 + '<div class="rows">' + "".join(f"<div><b>{rich(a)}</b><span>{rich(b)}</span></div>" for a, b in sl["itens"]) + "</div>" + x
    elif t == "texto":
        m = h1 + "".join(f'<div class="x">{rich(p)}</div>' for p in sl["paragrafos"])
    elif t == "bolha":
        m = h1 + f'<div class="bol">{rich(sl["bolha"])}</div>' + x
    elif t == "conta":
        m = h1 + '<div class="rec">' + "".join(f"<p><span>{rich(a)}</span><span>{rich(b)}</span></p>" for a, b in sl["linhas"])
        m += f'<p class="t"><span>{rich(sl["total"][0])}</span><span>{rich(sl["total"][1])}</span></p></div>' + x
    else:
        raise ValueError(f"tipo desconhecido: {t}")
    if sl.get("destaque"):
        m += f'<div class="dq">{rich(sl["destaque"])}</div>'
    if sl.get("cta"):
        m += f'<div class="cta"><b>{esc(sl["cta"][0])}</b><span>{esc(sl["cta"][1])}</span></div>'
    f = f'<div class="f">{rich(sl["fonte"])}</div>' if sl.get("fonte") else ""
    go = "<b>arrasta →</b>" if idx < total and not sl.get("sem_seta") else ""
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{fcss}{CSS}</style></head><body>'
            f'<div class="s {t} {sl.get("fundo") or fundo}" style="{vs}"><div class="b"><div class="m">{m}</div>{f}<div class="r0"><span>@showwframe</span>{go}</div></div></div>'
            f"<script>{FIT_JS}</script></body></html>")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("posts"); ap.add_argument("out")
    ap.add_argument("--fonts", default=str(Path(__file__).resolve().parent.parent / "fonts"))
    ap.add_argument("--only")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    posts = json.load(open(a.posts, encoding="utf-8"))
    base = Path(a.posts).resolve().parent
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
                alvo = d / f"{i:02d}.jpg"
                if sl["tipo"] == "imagem" and not sl.get("seta"):
                    shutil.copy2(base / sl["arquivo"], alvo)
                    continue
                h = d / f"{i:02d}.html"
                if sl["tipo"] == "imagem":
                    h.write_text(f'<!doctype html><meta charset="utf-8"><style>{fcss}{CSS}</style><div class="s"><img class="img" src="{(base / sl["arquivo"]).as_uri()}">'
                                 f'<b class="sobre">arrasta →</b></div><script>{FIT_JS}</script>', encoding="utf-8")
                else:
                    h.write_text(slide_html(sl, post["fundo"], i, tot, fcss), encoding="utf-8")
                pg.goto(h.resolve().as_uri())
                pg.wait_for_selector("body[data-ready='1']", timeout=15000)
                sobra = int(pg.get_attribute("body", "data-sobra") or 0)
                if sobra > 1:
                    print(f"  ATENÇÃO {post['id']} slide {i}: texto passa {sobra}px do espaço")
                pg.screenshot(path=str(alvo), type="jpeg", quality=92)
                h.unlink()
            print("ok", post["id"], tot)
        br.close()


if __name__ == "__main__":
    main()

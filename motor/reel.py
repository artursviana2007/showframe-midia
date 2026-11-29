#!/usr/bin/env python3
"""Motor de Reels do Showframe (1080x1920, 30 fps, H.264 + AAC).

Uso:
  python3 reel.py reel.json pasta_saida [--fonts pasta] [--frames t1,t2,...]  (só desenha quadros de teste)

reel.json: {"id": "...", "tema": "escuro"|"claro", "seed": 3,
            "capa": {"kicker": "...", "titulo": "..."},
            "cenas": [ {"tipo": ..., "dur": segundos, ...}, ... ]}
Tipos de cena:
  gancho   {pre?, titulo}             título entra palavra por palavra
  texto    {titulo, texto?}
  ponto    {num, titulo, texto}
  frase    {texto}
  tela     {num?, titulo, texto?, tela: busca|chat|proposta|agenda|servicos|perfil}
  fundador {chamada?}                 cartão dourado final
Saída: <saida>/<id>/reel.mp4 e capa.jpg (1080x1920, título dentro da área 4:5 do grid).
"""
import argparse, json, os, re, subprocess, sys, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from render import fonts_css, rich, esc, phone, CSS as BASE_CSS
import musica

FPS = 30
W, H = 1080, 1920

RCSS = """
body{width:1080px;height:1920px;overflow:hidden}
.r{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Manrope,sans-serif}
.r .c.tl{top:70px;left:60px}.r .c.tr{top:70px;right:60px}.r .c.bl{bottom:70px;left:60px}.r .c.br{bottom:70px;right:60px}
.r .hd{top:150px;left:110px;right:110px}
.wrap{position:absolute;left:110px;right:150px;top:300px;bottom:470px;display:flex;flex-direction:column;justify-content:center}
.drift{animation:drift 8s linear both}
@keyframes drift{from{transform:scale(1)}to{transform:scale(1.035)}}
@keyframes up{from{opacity:0;transform:translateY(46px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes pop{0%{opacity:0;transform:scale(.82)}70%{opacity:1;transform:scale(1.04)}100%{opacity:1;transform:scale(1)}}
@keyframes phoneUp{from{transform:translateY(1100px) scale(1.32)}to{transform:translateY(0) scale(1.32)}}
@keyframes pulse{0%,100%{box-shadow:0 0 0 0 rgba(232,185,74,0)}50%{box-shadow:0 0 0 16px rgba(232,185,74,.38)}}
@keyframes bar{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.a-up{animation:up .55s cubic-bezier(.2,.8,.2,1) both}
.a-fade{animation:fade .6s ease both}
.a-pop{animation:pop .5s cubic-bezier(.2,.8,.2,1) both}
.w{display:inline-block;margin-right:.22em}
.g-pre{font-size:46px;font-weight:700;color:var(--mut);margin-bottom:30px}
.g-t{font-family:Bricolage;font-weight:800;font-size:128px;line-height:1.0;letter-spacing:-.03em}
.g-t em{font-size:1.06em}
.x-t{font-family:Bricolage;font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-.025em}
.x-s{font-size:44px;line-height:1.4;font-weight:600;color:var(--mut);margin-top:36px}
.p-n{font-family:Bricolage;font-weight:800;font-size:300px;line-height:.8;color:transparent;-webkit-text-stroke:4px var(--acc);letter-spacing:-.04em;margin-bottom:50px}
.p-t{font-family:Bricolage;font-weight:800;font-size:92px;line-height:1.0;letter-spacing:-.025em}
.p-x{font-size:46px;line-height:1.42;font-weight:500;margin-top:40px;opacity:.92}
.bar{height:6px;width:160px;background:var(--acc);margin-top:50px;transform-origin:left}
.f-q{font-family:Bricolage;font-weight:800;font-size:240px;line-height:.55;color:var(--acc)}
.f-t{font-family:Instrument,serif;font-style:italic;font-size:118px;line-height:1.04;margin-top:30px}
.f-t em{font-family:Bricolage;font-style:normal;font-weight:800;font-size:.84em}
.t-top{position:absolute;left:110px;right:150px;top:290px}
.t-n{font-family:Bricolage;font-weight:800;font-size:38px;color:var(--acc);letter-spacing:.06em}
.t-t{font-family:Bricolage;font-weight:800;font-size:84px;line-height:1.0;letter-spacing:-.025em;margin-top:14px}
.t-x{font-size:40px;line-height:1.38;font-weight:600;color:var(--mut);margin-top:22px}
.t-i{font-size:24px;color:var(--mut);font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin-top:18px}
.r .phone{left:50%;right:auto;margin-left:-280px;top:760px;transform-origin:top center;animation:phoneUp .8s cubic-bezier(.2,.85,.25,1) both}
.r .bb,.r .card,.r .ev{animation:up .5s cubic-bezier(.2,.8,.2,1) both}
.r .cal .n.on{animation:pop .5s cubic-bezier(.2,.8,.2,1) both,pulse 1.2s ease-in-out 2}
.r .row2 .btn:first-child{animation:pulse 1.1s ease-in-out 3}
.fz .lead{font-size:44px;line-height:1.36;font-weight:700}
.fz .ttl{font-family:Bricolage;font-weight:800;font-size:132px;line-height:.98;letter-spacing:-.03em;margin-top:30px}
.fz ul{list-style:none;margin-top:50px}
.fz li{font-size:42px;font-weight:700;padding:26px 0;border-top:3px solid rgba(8,7,5,.22);display:flex;gap:26px;align-items:baseline}
.fz li b{font-family:Bricolage;font-weight:800;min-width:56px}
.fz .cta{margin-top:46px;background:#080705;color:#E8B94A;border-radius:999px;padding:34px 48px;font-family:Bricolage;font-weight:800;font-size:46px;display:flex;justify-content:space-between;align-items:center}
.fz .cta span{color:#F4EFE6;font-family:Manrope;font-size:32px;font-weight:700}
.cv .kicker{font-size:30px;padding:14px 30px}
.cv .g-t{font-size:136px;margin-top:40px}
"""

SET_T = """
window.setT=function(t){document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000;});};
document.fonts.ready.then(()=>{window.setT(0);document.body.setAttribute('data-ready','1');});
"""

def words(txt, start, step):
    """Quebra o título em palavras com entrada escalonada; *trecho* vira destaque."""
    out, i = [], 0
    for m in re.finditer(r"\*(.+?)\*([^\s*]*)|(\S+)", txt):
        if m.group(1):
            inner = esc(m.group(1)).replace("R$ ", "R$&nbsp;")
            out.append(f'<span class="w a-up" style="animation-delay:{start + i * step:.2f}s"><em>{inner}</em>{esc(m.group(2))}</span>')
        else:
            out.append(f'<span class="w a-up" style="animation-delay:{start + i * step:.2f}s">{esc(m.group(3))}</span>')
        i += 1
    return "".join(out)

def d(x):
    return f'style="animation-delay:{x:.2f}s"'

def scene_html(c, tema, fcss):
    tipo = c["tipo"]
    cls = "ouro" if tipo == "fundador" else tema
    inner, extra = "", ""
    if tipo == "gancho":
        pre = f'<div class="g-pre a-fade" {d(0.05)}>{rich(c.get("pre"))}</div>' if c.get("pre") else ""
        inner = f'<div class="wrap drift">{pre}<div class="g-t">{words(c["titulo"], 0.25 if pre else 0.05, 0.16)}</div></div>'
    elif tipo == "texto":
        sub = f'<div class="x-s a-up" {d(0.45)}>{rich(c.get("texto"))}</div>' if c.get("texto") else ""
        inner = f'<div class="wrap drift"><div class="x-t a-up" {d(0.05)}>{rich(c["titulo"])}</div>{sub}<div class="bar" style="animation:bar .6s ease .3s both"></div></div>'
    elif tipo == "ponto":
        inner = (f'<div class="wrap drift"><div class="p-n a-pop" {d(0.0)}>{esc(c.get("num"))}</div>'
                 f'<div class="p-t a-up" {d(0.2)}>{rich(c["titulo"])}</div>'
                 f'<div class="p-x a-up" {d(0.55)}>{rich(c.get("texto"))}</div></div>')
    elif tipo == "frase":
        inner = (f'<div class="wrap drift"><div class="f-q a-fade" {d(0.0)}>“</div>'
                 f'<div class="f-t a-up" {d(0.15)}>{rich(c["texto"])}</div></div>')
    elif tipo == "tela":
        n = f'<div class="t-n a-fade" {d(0.0)}>{esc(c["num"])}</div>' if c.get("num") else ""
        x = f'<div class="t-x a-up" {d(0.25)}>{rich(c.get("texto"))}</div>' if c.get("texto") else ""
        inner = (f'<div class="t-top">{n}<div class="t-t a-up" {d(0.08)}>{rich(c["titulo"])}</div>{x}'
                 f'<div class="t-i a-fade" {d(0.5)}>Tela ilustrativa · perfil fictício</div></div>{phone(c.get("tela", "perfil"))}')
        # entradas escalonadas dentro da tela
        extra = """<script>
        document.querySelectorAll('.scr .bb,.scr .card,.scr .ev').forEach((e,i)=>{e.style.animationDelay=(0.75+i*0.55)+'s';});
        const on=document.querySelector('.scr .cal .n.on'); if(on){on.style.animationDelay='1.0s, 1.4s';}
        const b=document.querySelector('.scr .row2 .btn'); if(b){b.style.animationDelay='1.6s';}
        </script>"""
    elif tipo == "fundador":
        lead = f'<div class="lead a-up" {d(0.05)}>{rich(c.get("chamada"))}</div>' if c.get("chamada") else ""
        items = ["R$&nbsp;35/mês nos 6 primeiros meses, depois R$&nbsp;69,90", "Selo dourado de fundador, para sempre",
                 "Seus posts na frente nos 6 primeiros meses", "Inscrição grátis, sem cobrança agora"]
        lis = "".join(f'<li class="a-up" {d(0.55 + k * 0.18)}><b>0{k + 1}</b><span>{t}</span></li>' for k, t in enumerate(items))
        inner = (f'<div class="wrap fz" style="justify-content:flex-start;top:290px">{lead}'
                 f'<div class="ttl a-up" {d(0.25)}>Seja um dos<br>50 fundadores</div><ul>{lis}</ul>'
                 f'<div class="cta a-pop" {d(1.45)}>showframe.com.br <span>link na bio</span></div></div>')
    elif tipo == "capa":
        k = f'<div class="kicker">{esc(c.get("kicker"))}</div>' if c.get("kicker") else ""
        inner = (f'<div class="wrap cv" style="top:420px;bottom:420px">{k}<div class="g-t">{rich(c["titulo"])}</div>'
                 f'<div class="x-s" style="font-size:40px">▶ Reel · @showwframe</div></div>')
    else:
        raise ValueError(tipo)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{fcss}{BASE_CSS}{RCSS}</style></head>
<body><div class="s r {cls}" style="height:1920px"><div class="glow"></div>
<div class="c tl"></div><div class="c tr"></div><div class="c bl"></div><div class="c br"></div>
<div class="hd"><span>Showframe</span><span class="pg"></span></div>
{inner}</div>{extra}<script>{SET_T}</script></body></html>"""

def open_page(pg, html_path):
    pg.goto(html_path.resolve().as_uri())
    pg.wait_for_selector("body[data-ready='1']", timeout=20000)

def encode_scene(pg, html_path, dur, out_mp4):
    open_page(pg, html_path)
    n = int(round(dur * FPS))
    tmp = out_mp4.with_name(out_mp4.stem + ".tmp.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-g", "60", "-movflags", "+faststart", str(tmp)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        pg.evaluate(f"window.setT({i / FPS:.4f})")
        p.stdin.write(pg.screenshot(type="jpeg", quality=92))
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError("ffmpeg falhou em " + str(out_mp4))
    tmp.rename(out_mp4)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("out")
    ap.add_argument("--fonts", default=str(Path(__file__).resolve().parent.parent / "fonts"))
    ap.add_argument("--frames", help="só desenha quadros de teste: cena:tempo,cena:tempo")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    spec = json.load(open(a.spec, encoding="utf-8"))
    fcss = fonts_css(a.fonts)
    od = Path(a.out) / spec["id"]; od.mkdir(parents=True, exist_ok=True)
    work = od / "_work"; work.mkdir(exist_ok=True)
    exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=exe, args=["--allow-file-access-from-files"])
        pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        htmls = []
        for i, c in enumerate(spec["cenas"]):
            h = work / f"c{i:02d}.html"; h.write_text(scene_html(c, spec["tema"], fcss), encoding="utf-8"); htmls.append(h)
        if a.frames:
            for item in a.frames.split(","):
                ci, t = item.split(":"); ci = int(ci)
                open_page(pg, htmls[ci]); pg.evaluate(f"window.setT({float(t)})")
                pg.screenshot(path=str(od / f"quadro_c{ci}_{t}.jpg"), type="jpeg", quality=88)
            br.close(); return
        # capa
        hc = work / "capa.html"
        hc.write_text(scene_html(dict(spec["capa"], tipo="capa"), spec["tema"], fcss), encoding="utf-8")
        open_page(pg, hc); pg.screenshot(path=str(od / "capa.jpg"), type="jpeg", quality=92)
        # cenas
        parts, cuts, t = [], [], 0.0
        for i, c in enumerate(spec["cenas"]):
            mp4 = work / f"c{i:02d}.mp4"
            encode_scene(pg, htmls[i], c["dur"], mp4)
            parts.append(mp4); cuts.append(t); t += c["dur"]
        br.close()
    lst = work / "lista.txt"
    lst.write_text("".join(f"file '{x.name}'\n" for x in parts))
    video = work / "video.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(video)], check=True)
    wav = work / "audio.wav"
    musica.gerar(str(wav), t, cuts, seed=spec.get("seed", 1))
    tmp = od / "reel.tmp.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-i", str(wav), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.rename(od / "reel.mp4")
    shutil.rmtree(work)
    print("ok", spec["id"], f"{t:.1f}s", (od / "reel.mp4").stat().st_size // 1024, "KB")

if __name__ == "__main__":
    main()

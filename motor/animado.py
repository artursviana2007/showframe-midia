#!/usr/bin/env python3
"""Carrossel de fotos animadas do Showframe: cada tela é um vídeo mudo curto, 1080x1350, que parece foto viva.

Uso:
  python3 animado.py animados.json pasta_saida [--only ID] [--teste]
  --teste: só gera quadros para conferir (rápido, sem vídeo)

animados.json: lista de posts
  {"id": "2027-01-03-tema",
   "clipes": {"nome": {"arquivo": "/home/claude/clipes/x.mp4", "ini": 0.2, "dur": 1.0, "crop": "1080:900:0:200", "tam": [936, 780], "lento": 5}},
   "css": "regras extras (opcional)",
   "slides": [{"fundo": "preto|dourado|creme|branco", "dur": 5, "html": "..."}]}
  arquivo: caminho a partir da raiz do repositório, ou absoluto. crop: largura:altura:x:y no vídeo original.
  lento: 1 = velocidade normal; 2 a 6 = câmera lenta suave. O clipe emenda sozinho no fim (sem vai e volta).

Classes prontas no html (posicione com style="left;top"): .a (absoluto) .h (título) .i (itálico de destaque) .t (texto) .m (recibo)
Atributos que dão movimento:
  <div class="foto" data-clipe="nome" data-rot="-2">legenda</div>   foto revelada que se mexe (balanço leve incluído)
  data-entra="0.4"            aparece nesse segundo (data-de="esq" vem da esquerda)
  data-num="23" data-de-num="0" data-ini="0" data-conta="1.3"     número que conta; data-fmt="hora" mostra minutos como 8h20
  data-pulsa="1.2"            dá um pulso nesse segundo
  data-gira="3000" data-de-giro="0" data-ini data-conta     gira tantos graus (ponteiro de relógio)
  data-altura="600" data-ini  barra que cresce
  data-revela="0.2,3.2"       vai aparecendo de cima para baixo (recibo saindo da impressora)

Saída: <pasta_saida>/<id>/01.mp4 e 01.jpg (o .jpg é a tela parada, usada no painel), 02..., e folha.jpg para conferir.
Regras: a tela 1 precisa estar completa no primeiro quadro (é a capa na grade); texto parado e legível; no máximo 8 telas.
"""
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "motor"))
from render import fonts_css
from playwright.sync_api import sync_playwright
FPS = 30
FUNDO = {"preto": ("#120E07", "#F7F3EC", "#E8B94A"), "dourado": ("#E8B84A", "#120E07", "#7A2E12"),
         "creme": ("#F7F3EC", "#120E07", "#9A6C14"), "branco": ("#FEFDF8", "#120E07", "#9A6C14")}
CSS = """
@font-face{font-family:Mono;font-weight:600;src:url(MONO)}
*{box-sizing:border-box;margin:0}.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Manrope}
.a,.foto{position:absolute}.h{font-family:Bricolage;font-weight:800;letter-spacing:-.035em;line-height:.98}
.i{font-family:Instrument;font-style:italic;font-weight:400;letter-spacing:-.01em}.t{font-size:42px;font-weight:600;line-height:1.36}
.m{font-family:Mono;font-weight:600;font-size:34px}
.foto{background:#FFFDF8;padding:22px 22px 16px;box-shadow:0 26px 60px rgba(0,0,0,.34);font-family:Instrument;font-style:italic;font-size:42px;line-height:1.15;color:#2a241b;text-align:center}
.foto img{display:block;margin-bottom:12px}
.sig{position:absolute;bottom:52px;font-size:28px;font-weight:700}"""
JS = """
const F={};let D=5;
window.load=async(L,d)=>{D=d;for(const [k,fs] of Object.entries(L)){F[k]=[];for(const f of fs){const m=new Image();m.src=f;await m.decode();F[k].push(m.src)}}}
const cl=x=>Math.max(0,Math.min(1,x)),ez=x=>1-Math.pow(1-cl(x),3),N=(e,k,d)=>e.dataset[k]===undefined?d:+e.dataset[k];
window.go=async t=>{const w=2*Math.PI*t/D,P=[];
document.querySelectorAll('.foto').forEach((e,i)=>{const f=F[e.dataset.clipe],im=e.querySelector('img');
 if(f){const s=f[Math.round(t*30)%f.length];if(im.src!==s){im.src=s;P.push(im.decode())}}
 e.style.transform=`translateY(${7*Math.sin(w+i*2)}px) rotate(${N(e,'rot',0)+.9*Math.sin(w+i*1.6)}deg)`});
document.querySelectorAll('[data-entra]').forEach(e=>{const p=ez((t-N(e,'entra',0))/.45);e.style.opacity=p;e.style.transform=e.dataset.de==='esq'?`translateX(${(1-p)*-30}px)`:`translateY(${(1-p)*22}px)`});
document.querySelectorAll('[data-num]').forEach(e=>{const a=N(e,'deNum',0),b=+e.dataset.num,v=Math.round(a+(b-a)*ez((t-N(e,'ini',0))/N(e,'conta',1.3)));
 e.textContent=e.dataset.fmt==='hora'?Math.floor(v/60)+'h'+String(v%60).padStart(2,'0'):v.toLocaleString('pt-BR')});
document.querySelectorAll('[data-gira]').forEach(e=>{const a=N(e,'deGiro',0),x=cl((t-N(e,'ini',0))/N(e,'conta',4)),q=x*x*(3-2*x);e.style.transform=`rotate(${a+(+e.dataset.gira)*q}deg)`});
document.querySelectorAll('[data-pulsa]').forEach(e=>{const p=(t-N(e,'pulsa',0))/.4;e.style.transform=`scale(${p>0&&p<1?1+.12*Math.sin(Math.PI*p):1})`});
document.querySelectorAll('[data-altura]').forEach(e=>{e.style.height=Math.max(8,e.dataset.altura*ez((t-N(e,'ini',0))/.8))+'px'});
document.querySelectorAll('[data-revela]').forEach(e=>{const [a,b]=e.dataset.revela.split(',').map(Number),p=cl((t-a)/(b-a)),h=e.offsetHeight,y=p>=1?h+200:Math.round(p*h/44)*44;e.style.clipPath=`inset(-200px -200px ${h-y}px -200px)`});
const s=document.getElementById('seta');if(s)s.style.transform=`translateX(${6*Math.sin(w*3)}px)`;await Promise.all(P)}"""

def sh(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)

def quadros(c, dur, pasta):
    """Quadros do clipe, com câmera lenta e emenda por fusão para o vídeo repetir sem salto."""
    arq = Path(c["arquivo"]); arq = arq if arq.is_absolute() else RAIZ / arq
    k = float(c.get("lento", 1)); n = round(dur * FPS); mix = 12
    larg, alt = c["tam"]; pasta.mkdir(parents=True)
    vf = f"crop={c['crop']}," if c.get("crop") else ""
    vf += f"scale={larg*2 if larg < 540 else larg}:-2:flags=lanczos,eq=brightness=0.03:contrast=1.06:saturation=1.1,fps=30"
    if k > 1: vf += f",minterpolate=fps={min(180, round(30*k))}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,setpts=PTS*{k},fps=30"
    sh("-ss", c.get("ini", 0), "-t", c["dur"], "-i", arq, "-vf", vf, "-q:v", 2, pasta / "r%04d.jpg")
    r = sorted(pasta.glob("r*.jpg")); util = min(len(r) - mix, n)
    if util < 45: raise SystemExit(f"Clipe curto demais: {len(r)} quadros. Aumente dur ou lento.")
    import cv2
    out = []
    for i in range(util):  # a fusão fica no fim: o primeiro quadro é a capa e precisa estar limpo
        f = pasta / f"q{i:04d}.jpg"; j = i - (util - mix)
        if j >= 0:
            p = (j + 1) / (mix + 1)
            cv2.imwrite(str(f), cv2.addWeighted(cv2.imread(str(r[mix + i])), 1 - p, cv2.imread(str(r[j])), p, 0), [1, 93])
        else: shutil.copy2(r[mix + i], f)
        out.append(f.as_uri())
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("posts"); ap.add_argument("saida"); ap.add_argument("--only"); ap.add_argument("--teste", action="store_true")
    a = ap.parse_args()
    mono = next((RAIZ / "fonts").glob("fontsource-ibm-plex-mono-*/files/ibm-plex-mono-latin-600-normal.woff2"))
    css = fonts_css(str(RAIZ / "fonts")) + CSS.replace("MONO", mono.as_uri())
    with sync_playwright() as p:
        try: b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        except Exception: b = p.chromium.launch()
        g = b.new_page(viewport={"width": 1080, "height": 1350})
        for post in json.load(open(a.posts, encoding="utf-8")):
            if a.only and post["id"] != a.only: continue
            sl = post["slides"]; out = Path(a.saida) / post["id"]; out.mkdir(parents=True, exist_ok=True)
            if not 2 <= len(sl) <= 8: raise SystemExit("Use de 2 a 8 telas")
            if any(x in sl[0]["html"] for x in ("data-entra", "data-revela")): print("AVISO: a tela 1 tem elemento que entra depois; a capa fica incompleta na grade")
            with tempfile.TemporaryDirectory() as tmp:
                tmp = Path(tmp); folha = []
                for i, s in enumerate(sl, 1):
                    dur = float(s.get("dur", 5)); bg, fg, ac = FUNDO[s.get("fundo", "preto")]
                    if not 3 <= dur <= 10: raise SystemExit("dur entre 3 e 10 segundos")
                    L = {}; h = s["html"].replace("{ac}", ac)
                    for nome, c in post.get("clipes", {}).items():
                        if f'data-clipe="{nome}"' in h:
                            L[nome] = quadros(c, dur, tmp / f"{i}-{nome}")
                            pos = h.index(f'data-clipe="{nome}"'); fim = h.index(">", pos) + 1
                            h = h[:fim] + f'<img width="{c["tam"][0]}" height="{c["tam"][1]}" style="object-fit:cover">' + h[fim:]
                    sig = f'<div class="sig" style="left:72px;opacity:.7">@showwframe</div>' + ("" if i == len(sl) else '<div class="sig" id="seta" style="right:72px">arrasta →</div>')
                    pg = tmp / f"p{i}.html"; pg.write_text(f'<!doctype html><meta charset=utf-8><style>{css}{post.get("css","")}</style><div class="s" style="background:{bg};color:{fg}">{h}{sig}</div><script>{JS}</script>', encoding="utf-8")
                    g.goto(pg.as_uri()); g.evaluate("([L,d])=>load(L,d)", [L, dur]); g.evaluate("document.fonts.ready"); g.wait_for_timeout(200)
                    fora = g.evaluate("go(%f).then(()=>[...document.querySelectorAll('.s *')].filter(e=>e.children.length==0&&e.textContent.trim()).filter(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return q.right>1052||q.left<28||q.bottom>1335}).map(e=>e.textContent.slice(0,40)))" % (dur - .4))
                    if fora: print(f"AVISO tela {i}: texto perto da borda ou cortado:", fora)
                    for j, t in enumerate((0, dur * .35, dur - .4)):
                        g.evaluate(f"go({t})"); q = tmp / f"f{i}-{j}.jpg"; g.screenshot(path=str(q), type="jpeg", quality=92); folha.append(q)
                    shutil.copy2(tmp / f"f{i}-{0 if i == 1 else 2}.jpg", out / f"{i:02d}.jpg")
                    if a.teste: continue
                    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
                        "-vf", "scale=in_range=pc:in_color_matrix=bt601:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-profile:v", "high", "-crf", "18", "-preset", "veryfast",
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(out / f"{i:02d}.mp4")], stdin=subprocess.PIPE)
                    for f in range(round(dur * FPS)):
                        g.evaluate(f"go({f/FPS})"); ff.stdin.write(g.screenshot(type="jpeg", quality=93))
                    ff.stdin.close()
                    if ff.wait(): raise SystemExit(f"ffmpeg falhou na tela {i}")
                subprocess.run(["montage", *map(str, folha), "-tile", "3x", "-geometry", "360x+4+4", str(Path(a.saida) / f"folha-{post['id']}.jpg")], check=True)
            print(post["id"], len(sl), "telas")
        b.close()

if __name__ == "__main__": main()

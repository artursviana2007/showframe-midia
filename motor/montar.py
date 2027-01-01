#!/usr/bin/env python3
"""Junta artes e Reels renderizados com as legendas e prepara as três saídas:

  1. <repo>/m/<id>-<token>/...   mídia pública (GitHub Pages) que o Windsor.ai baixa
  2. <painel>/m/<id>/...         cópia para o painel de aprovação (artifact)
  3. <saida_json>                documentos `posts/<id>` para gravar no banco do painel

Uso:
  python3 montar.py posts.json pasta_render pasta_repo pasta_painel saida.json --semana 2026-W49 [--base URL] [--only ID]
  --semana auto: cada post recebe a semana ISO da própria data (bom para montar várias semanas de uma vez)

posts.json: lista com id, data, formato (reel|carrossel|carrossel_animado), tema, pilar, titulo, legenda, hashtags, coringa?
  Opcionais: funcao, meta, fontes (lista de links), nota_agente, horario, colaboradores (até 3 @ autorizados)
carrossel_animado (motor/animado.py): vídeos NN.mp4 em arquivos/urls e a tela parada NN.jpg em paradas
pasta_render: contém carrosseis/<id>/NN.jpg e reels/<id>/{reel.mp4,capa.jpg}
"""
import argparse, json, secrets, shutil, datetime as dt
from pathlib import Path

DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("posts"); ap.add_argument("render"); ap.add_argument("repo"); ap.add_argument("painel"); ap.add_argument("saida")
    ap.add_argument("--semana", required=True)
    ap.add_argument("--base", default="https://artursviana2007.github.io/showframe-midia")
    ap.add_argument("--horario", default="20:40")
    ap.add_argument("--only")
    a = ap.parse_args()
    posts = json.load(open(a.posts, encoding="utf-8"))
    render, repo, painel = Path(a.render), Path(a.repo), Path(a.painel)
    docs = []
    for p in posts:
        pid = p["id"]
        if a.only and pid != a.only:
            continue
        tok = secrets.token_hex(4)
        pub = repo / "m" / f"{pid}-{tok}"; pub.mkdir(parents=True, exist_ok=True)
        loc = painel / "m" / pid; loc.mkdir(parents=True, exist_ok=True)
        if p["formato"] == "reel":
            src = render / "reels" / pid
            files = ["reel.mp4", "capa.jpg"]
        else:
            src = render / "carrosseis" / pid
            files = sorted(f.name for f in src.glob("*.jpg"))
        for f in files:
            shutil.copy2(src / f, pub / f); shutil.copy2(src / f, loc / f)
        doc = {k: p.get(k) for k in ("id", "data", "formato", "tema", "pilar", "titulo", "legenda", "hashtags")}
        doc["coringa"] = bool(p.get("coringa"))
        for k in ("funcao", "meta", "fontes", "nota_agente", "colaboradores", "substitui"):
            if p.get(k):
                doc[k] = p[k]
        doc["semana"] = None if doc["coringa"] else a.semana
        doc["horario"] = None if doc["coringa"] else p.get("horario", a.horario)
        if p.get("data"):
            d = dt.date.fromisoformat(p["data"])
            if a.semana == "auto" and not doc["coringa"]:
                iso = d.isocalendar()
                doc["semana"] = f"{iso[0]}-W{iso[1]:02d}"
            doc["dia_label"] = f"{DIAS[d.weekday()]}, {d.day:02d}/{d.month:02d}"
        if p["formato"] == "reel":
            doc["arquivos"] = [f"m/{pid}/reel.mp4"]; doc["capa"] = f"m/{pid}/capa.jpg"
            doc["urls"] = [f"{a.base}/m/{pid}-{tok}/reel.mp4"]; doc["capa_url"] = f"{a.base}/m/{pid}-{tok}/capa.jpg"
        elif p["formato"] == "carrossel_animado":
            vid = sorted(f.name for f in src.glob("*.mp4"))
            if len(vid) != len(files) or not 2 <= len(vid) <= 10: raise SystemExit(f"{pid}: {len(vid)} vídeos para {len(files)} telas paradas")
            for f in vid: shutil.copy2(src / f, pub / f); shutil.copy2(src / f, loc / f)
            doc["arquivos"] = [f"m/{pid}/{f}" for f in vid]; doc["paradas"] = [f"m/{pid}/{f}" for f in files]
            doc["urls"] = [f"{a.base}/m/{pid}-{tok}/{f}" for f in vid]
        else:
            doc["arquivos"] = [f"m/{pid}/{f}" for f in files]
            doc["urls"] = [f"{a.base}/m/{pid}-{tok}/{f}" for f in files]
        doc["pasta_publica"] = f"m/{pid}-{tok}"
        doc["status"] = "rascunho"
        doc["criado_em"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        docs.append(doc)
    json.dump(docs, open(a.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(docs), "posts montados")

if __name__ == "__main__":
    main()

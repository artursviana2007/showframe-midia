# Motor de artes do Showframe

- `setup.sh` — baixa as fontes e prepara o Playwright.
- `render.py posts.json saida` — carrosséis 1080×1350 (JPEG).
- `reel.py reel.json saida` — Reels 1080×1920, 30 fps, com trilha própria (`musica.py`).
- `montar.py` — junta mídia + legendas, copia para `m/<id>-<token>/` (público) e para o painel, e gera os documentos do banco.

Formatos de entrada: veja o topo de cada arquivo.

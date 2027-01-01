# Motor de artes do Showframe

- `setup.sh` — baixa as fontes e prepara o Playwright.
- `limpo.py posts.json saida` — carrosséis de dica, dado e dor (estilo de 22/12/2026: fundo chapado, fonte citada, sem tela do app).
- `render.py posts.json saida` — carrosséis com moldura, telas do app (perfil de exemplo: Alisson Silva) e slide de fundador.
- `animado.py animados.json saida` — carrossel de fotos animadas: cada tela é um vídeo mudo de 3 a 10 s com cara de foto viva (fundo, foto revelada, números que contam). `--teste` gera só quadros para conferir. Clipes reais, quando houver, ficam na pasta "Fotos vivas" do Drive; nunca com a imagem do Artur. Modelo: `specs/2026-W53-a-2027-W02/animados.json`.
- `reel.py reel.json saida` — Reels 1080×1920, 30 fps, com trilha própria (`musica.py`).
- `montar.py` — junta mídia + legendas, copia para `m/<id>-<token>/` (público) e para o painel, e gera os documentos do banco.

Formatos de entrada: veja o topo de cada arquivo.

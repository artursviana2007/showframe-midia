#!/usr/bin/env bash
# Prepara o motor de artes numa sessão nova: fontes (npm) + Playwright.
set -e
cd "$(dirname "$0")/.."
mkdir -p fonts && cd fonts
for p in @fontsource/bricolage-grotesque @fontsource/manrope @fontsource/instrument-serif @fontsource/ibm-plex-mono; do npm pack "$p" --silent >/dev/null; done
for f in *.tgz; do d="${f%.tgz}"; [ -d "$d" ] || { tar xzf "$f" && mv package "$d"; }; done
ls -d fontsource-*-5.3.0 >/dev/null 2>&1 || { echo "Versão das fontes mudou: ajuste os nomes em render.py"; ls; }
python3 -c "import playwright" 2>/dev/null || pip install --break-system-packages -q playwright
[ -x /usr/bin/google-chrome ] || python3 -m playwright install chromium
echo "motor pronto"

# Fotos animadas (motor/animado.py)
python3 -c "import cv2" 2>/dev/null || pip install --break-system-packages opencv-python-headless >/dev/null
command -v montage >/dev/null || { apt-get update -q >/dev/null 2>&1; apt-get install -y -q imagemagick >/dev/null 2>&1; } || echo "Sem ImageMagick: a folha de conferência não sai"

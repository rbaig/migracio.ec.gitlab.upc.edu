#!/usr/bin/env bash
# Versió PDF de les diapositives (README.md, «Versió PDF»): un .pdf al costat de cada .html, amb el
# mode d'impressió de revealjs (?print-pdf) i Chrome o Chromium sense interfície. Una pàgina per
# diapositiva, amb les aparicions progressives ja fetes, en el tema clar i sense les notes de l'orador.
# Les fórmules (MathJax) es carreguen de la xarxa: cal connexió.
#
# Ús, des d'aquest directori i després de `quarto render`:
#   ./pdf.sh            # tots els .html (no tema.html)
#   ./pdf.sh D1.html    # només aquests
set -euo pipefail

navegador=""
for b in google-chrome google-chrome-stable chromium chromium-browser; do
  if command -v "$b" >/dev/null 2>&1; then navegador="$b"; break; fi
done
if [ -z "$navegador" ]; then
  echo "pdf.sh: cal Chrome o Chromium" >&2
  exit 1
fi

if [ $# -eq 0 ]; then
  set -- $(ls *.html | grep -v '^tema\.html$')
fi

for html in "$@"; do
  pdf="${html%.html}.pdf"
  ruta="$(cd "$(dirname "$html")" && pwd)/$(basename "$html")"
  # --virtual-time-budget: el temps (virtual) perquè MathJax compongui les fórmules abans d'imprimir.
  "$navegador" --headless=new --disable-gpu --no-pdf-header-footer \
    --run-all-compositor-stages-before-draw --virtual-time-budget=20000 \
    --print-to-pdf="$pdf" "file://$ruta?print-pdf" 2>/dev/null
  echo "$pdf"
done

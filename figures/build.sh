#!/bin/sh
# Rebuilds every figures/*.tex into a PNG next to it (300 dpi, white background).
# Needs pdflatex (TeX Live / MacTeX) or tectonic (fetched via nix if neither is installed), and pdftoppm (poppler).
#   sh figures/build.sh            all figures
#   sh figures/build.sh name.tex   one figure
set -e
cd "$(dirname "$0")"
TEC="tectonic"; command -v tectonic >/dev/null || TEC='nix --extra-experimental-features nix-command --extra-experimental-features flakes run nixpkgs#tectonic --'
for f in ${@:-*.tex}; do
  b=${f%.tex}
  if command -v pdflatex >/dev/null; then pdflatex -interaction=nonstopmode "$f" >/dev/null 2>&1 && rm -f "$b.aux" "$b.log"
  else $TEC "$f" >/dev/null 2>&1; fi || { echo "failed: $f"; exit 1; }
  pdftoppm -png -r 300 -singlefile "$b.pdf" "$b" && rm -f "$b.pdf"
  echo "built $b.png"
done

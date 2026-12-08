#!/bin/sh
# Rebuilds every figures/*.tex into a PNG next to it (300 dpi, white background).
# Needs tectonic (a single-binary LaTeX; here via nix) and pdftoppm.
#   sh figures/build.sh            all figures
#   sh figures/build.sh name.tex   one figure
set -e
cd "$(dirname "$0")"
TEC="tectonic"; command -v tectonic >/dev/null || TEC='nix --extra-experimental-features nix-command --extra-experimental-features flakes run nixpkgs#tectonic --'
for f in ${@:-*.tex}; do
  b=${f%.tex}
  $TEC "$f" >/dev/null 2>&1 || { echo "failed: $f"; exit 1; }
  pdftoppm -png -r 300 -singlefile "$b.pdf" "$b" && rm -f "$b.pdf"
  echo "built $b.png"
done

#!/usr/bin/env bash
# Build the print-ready book:  markdown -> HTML (pandoc + MathJax SVG) -> PDF (WeasyPrint)
# Usage (from anywhere):  bash class8-maths/book/build.sh
# Outputs: book/book.html and book/Freebirds_Maths_Class8.pdf
set -euo pipefail
cd "$(dirname "$0")"

# ---- 1. tools (installed once, kept in book/tools) ----
# pandoc: system pandoc if present, else the pip wheel
if ! command -v pandoc >/dev/null 2>&1; then
  python -c "import pypandoc" 2>/dev/null || pip install --user pypandoc_binary
fi
# MathJax (TeX -> SVG), needs node + npm
if [ ! -d tools/node/node_modules/mathjax-full ]; then
  mkdir -p tools/node
  (cd tools/node && { [ -f package.json ] || npm init -y >/dev/null; } && npm install --silent mathjax-full@3)
fi
# WeasyPrint: on Linux/macOS use pip/apt; on Windows use the official self-contained build
WEASY=""
if command -v weasyprint >/dev/null 2>&1 && weasyprint --version >/dev/null 2>&1; then
  WEASY="weasyprint"
elif [ -x tools/weasyprint_dl/onedir/weasyprint/weasyprint.exe ]; then
  WEASY="tools/weasyprint_dl/onedir/weasyprint/weasyprint.exe"
else
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*)
      mkdir -p tools/weasyprint_dl
      curl -sL -o tools/weasyprint_dl/wp.zip \
        https://github.com/Kozea/WeasyPrint/releases/download/v70.0/weasyprint-windows-onedir.zip
      (cd tools/weasyprint_dl && unzip -q -o wp.zip && rm wp.zip)
      WEASY="tools/weasyprint_dl/onedir/weasyprint/weasyprint.exe" ;;
    *)
      pip install --user weasyprint || sudo apt-get install -y weasyprint
      WEASY="weasyprint" ;;
  esac
fi
echo "WeasyPrint: $("$WEASY" --version)"

# ---- 2. covers and icons ----
python assets/make_covers.py

# ---- 3. markdown -> HTML (cards, chapter openers, TOC, maths as SVG) ----
python scripts/build_book.py

# ---- 4. HTML -> PDF ----
mkdir -p build
"$WEASY" --presentational-hints book.html build/Freebirds_Maths_Class8.pdf
if cp build/Freebirds_Maths_Class8.pdf Freebirds_Maths_Class8.pdf 2>/dev/null; then
  echo "Built: $(pwd)/Freebirds_Maths_Class8.pdf"
else
  echo "WARNING: Freebirds_Maths_Class8.pdf is open in another program, so it was not replaced."
  echo "         Close it and run:  cp build/Freebirds_Maths_Class8.pdf Freebirds_Maths_Class8.pdf"
  exit 1
fi

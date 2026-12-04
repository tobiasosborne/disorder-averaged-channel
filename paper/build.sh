#!/bin/sh
# Build paper.pdf with LuaLaTeX through latexmk. Run from anywhere.
# The slug carries the build date and the status counts,
# both written to build-info.tex by tools/dag.py emit.
set -e
cd "$(dirname "$0")"
python3 ../tools/dag.py check
python3 ../tools/dag.py emit
latexmk -lualatex -interaction=nonstopmode -halt-on-error paper.tex

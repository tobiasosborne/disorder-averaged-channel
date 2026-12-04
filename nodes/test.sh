#!/bin/sh
# Compile-test node files in the paper's class (LuaLaTeX).
# Usage: nodes/test.sh <prefix>      e.g. nodes/test.sh w   -> compiles every nodes/w-*.tex
# Output: paper/build-test/test-<prefix>.pdf and a short report of errors and warnings.
set -e
cd "$(dirname "$0")/../paper"
p="$1"; [ -n "$p" ] || { echo "usage: nodes/test.sh <prefix>"; exit 2; }
mkdir -p build-test
t="build-test/test-$p.tex"
{
  printf '%s\n' '\documentclass{proofsheet}'
  for f in ../nodes/"$p"-*.tex; do
    id=$(basename "$f" .tex)
    st=$(sed -n 's/^\\nodehead{[^}]*}{.*}{\([a-z]*\)}{.*$/\1/p' "$f" | head -1)
    [ -n "$st" ] || st=draft
    printf '%s\n' "\\routelemma{$id}{$st}{}{}"
  done
  printf '%s\n' '\loadnodemacros{../nodes/macros}' '\begin{document}'
  printf '%s\n' "\\division{Test}{Node files with prefix $p}"
  for f in ../nodes/"$p"-*.tex; do printf '%s\n' "\\input{$f}"; done
  printf '%s\n' '\end{document}'
} > "$t"
ok=1
for pass in 1 2; do
  lualatex -interaction=nonstopmode -halt-on-error -output-directory=build-test "$t" > "build-test/test-$p.stdout" 2>&1 || ok=0
  [ $ok = 1 ] || break
done
log="build-test/test-$p.log"
if [ $ok = 1 ]; then echo "COMPILED: paper/build-test/test-$p.pdf ($(sed -n 's/^Output written on .*(\([0-9]* pages*\).*/\1/p' "$log"))"
else echo "FAILED. First error:"; grep -n -m1 -A12 '^!' "$log" || tail -30 "build-test/test-$p.stdout"; fi
echo "--- undefined references/commands:"; grep -c 'Undefined control sequence\|undefined' "$log" || true
echo "--- overfull hboxes wider than 5pt:"; grep 'Overfull \\hbox' "$log" | awk -F'[(p]' '{ if ($2+0 > 5) print }' | head -20
echo "--- missing characters:"; grep 'Missing character' "$log" | sort | uniq -c | head -10
[ $ok = 1 ]

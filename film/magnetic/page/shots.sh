#!/bin/bash
# screenshots of named states of the page, for looking at:  page/shots.sh <outdir>
cd "$(dirname "$0")"; out=${1:?outdir}; mkdir -p "$out"
n=0
for st in "preset=hall&t=240&hold&scene=hall&cstyle=chart&k=60" "preset=hall&style=wind&t=240&hold&scene=hallm&k=60" \
          "preset=orbit&t=60&hold&scene=orbit&k=20" "preset=orbit&style=wind&t=120&hold&scene=orbit&cstyle=chart&k=40" \
          "preset=coast&t=200&hold&scene=coast&k=50" "preset=coast&style=wind&t=300&hold&scene=coast&cstyle=chart&k=70" "preset=hall&sign&t=240&hold&scene=hall&k=100"; do
  n=$((n+1)); sed "s|<script type=\"application/json\" id=\"meta\">|<script>window.__state=\"$(printf %s "$st" | sed 's/&/\\\&/g')\"</script>&|" index.html > "$out/state$n.html"
  python3 ~/.claude/skills/design/scripts/perceive.py page "$out/state$n.html" --out "$out/s$n" --widths 1280 --wait 6000 --full 2>&1 | grep -i "script error\|could not"; rm "$out/state$n.html"; done
python3 ~/.claude/skills/design/scripts/perceive.py page index.html --out "$out/narrow" --widths 390 --wait 3000 --full 2>&1 | grep -i "script error\|overflow"

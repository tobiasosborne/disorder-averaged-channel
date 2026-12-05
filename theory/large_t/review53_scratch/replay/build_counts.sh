#!/bin/bash
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
g++ -std=c++17 -O3 count.cpp -o "$work/count"
export work
seq 0 11 | xargs -P 2 -I @ sh -c '"$work/count" "$1" > "$work/shard.$1"' sh @
python3 - "$work" <<'PY'
import sys
from pathlib import Path
from collections import Counter
t=Counter()
for file in sorted(Path(sys.argv[1]).glob('shard.*')):
    for line in file.read_text().splitlines():
        n,a,b,c,count=map(int,line.split());t[n,a,b,c]+=count
assert all(sum(v for key,v in t.items() if key[0]==n)==4**n for n in range(20))
with open('recount.txt','w') as f:
    for key,v in sorted(t.items()):print(*key,v,file=f)
PY

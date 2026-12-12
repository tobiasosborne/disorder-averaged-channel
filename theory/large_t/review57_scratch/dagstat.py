#!/usr/bin/env python3
"""Print status (and optionally the one-line statement) of node ids in dag.md. Usage: dagstat.py [-v] id ..."""
import re, sys
rows = {}
for line in open('dag.md', encoding='utf8'):
    if not line.startswith('| ') or line.startswith('| **') or line.startswith('| id') or line.startswith('|---'):
        continue
    cells = re.split(r'(?<!\\)\|', line.strip())
    cells = [c.strip() for c in cells[1:-1]]
    if len(cells) >= 5:
        rows[cells[0]] = cells
v = '-v' in sys.argv
for a in sys.argv[1:]:
    if a == '-v': continue
    hits = [k for k in rows if (k == a or (a.endswith('*') and k.startswith(a[:-1])))]
    if not hits: print(a, 'NOT FOUND')
    for k in hits:
        c = rows[k]
        print(f"{k}: status={c[4]} deps=[{c[3]}]")
        if v: print('   ', c[2][:900])

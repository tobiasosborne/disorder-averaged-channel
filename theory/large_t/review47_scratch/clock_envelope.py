"""Exact clock integral upper bounds from z-finite-time(b), ft-enclosure(a)."""
from fractions import Fraction as Q
from math import ceil, factorial
from pathlib import Path
import re

root = Path(__file__).resolve().parents[3]
text = (root/'nodes/ft-enclosure.tex').read_text()
table = text.split('\\begin{tabular}', 1)[1].split('\\end{center}', 1)[0]
rows = [(Q(1), Q('2.28e-15')), (Q(2), Q('6.92711118e-9')),
        (Q(3), Q('0.00002956604256144'))]
rows += [(Q(t), Q(u)) for t,u in re.findall(r'\$([0-9.]+)\$\s*&\s*\$([0-9.]+)\$', table)]
assert len(rows) == 17
values = [u for _, u in rows] + [Q('.999944565749')]
increments = [b-a for a,b in zip(values, values[1:])]
assert all(d >= 0 for d in increments)
for rate, expected in ((Q(1), 2323478), (Q(1,10), 515253234), (Q(3,10), None)):
    upper = values[0]
    for (time, _), delta in zip(rows, increments):
        reciprocal = 1/sum((rate*time)**j/factorial(j) for j in range(71))
        upper += delta*reciprocal
    rounded = ceil(upper*10**9)
    if expected is not None:
        assert rounded == expected
    print(rate, rounded, 'billionths')
assert Q(162122,10**6)**10 > Q(2323478,10**9)**3

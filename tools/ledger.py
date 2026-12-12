#!/usr/bin/env python3
"""Assemble paper/LEDGER.md from the parts paper/ledger/{A,B,C1,C,D,E,F,G,H,I,J,K,L,M}.md and the owner's
corrections paper/ledger/corrections.md.

  tools/ledger.py          write paper/LEDGER.md and print the counts

The parts are written by agents under consolidation/LEDGER_BRIEF.md and are not edited here.
A correction adds a row directly below the row it corrects; the original row is kept.
"""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
LED = ROOT / "paper/ledger"
PARTS = [  # (file, title, first heading taken, heading at which to stop)
    ("A", "Part A: title page, abstract, introduction, open problems (paper.tex, open.tex)", None, "## Not supported"),
    ("B", "Part B: the Results division (paper.tex)", None, "## Not supported"),
    ("C1", "Part C1: how the results fit together, division introductions, dictionary passages", None, "## Not supported"),
    ("C", "Part C: sources, audit note, related work (sources.tex, audit-note.tex, related.tex)", "## Sources", "## Not supported"),
    ("D", "Part D: the summary as it stood on 4 December 2026 (summary/summary.tex)", None, "## Not supported"),
    # third campaign, written on 5 December 2026 against the prose as it stands
    ("E", "Part E: results of the third campaign, first four headlines (results3.tex)", None, "## Not supported"),
    ("F", "Part F: results of the third campaign, the other six headlines (results3.tex)", None, "## Not supported"),
    ("G", "Part G: sentences of paper.tex added or changed since the first edition", None, "## Not supported"),
    ("H", "Part H: open.tex, sources.tex, audit-note.tex, related.tex: sentences added or changed since the first edition", None, "## Not supported"),
    ("I", "Part I: the summary as it stands (summary/summary.tex); supersedes part D", None, "## Not supported"),
    # fourth campaign, written on 5 December 2026 against the prose as it stands
    ("J", "Part J: the fourth campaign, the first nine headlines (campaign4.tex)", None, "## Not supported"),
    ("K", "Part K: the fourth campaign, the next six headlines (campaign4.tex)", None, "## Not supported"),
    ("L", "Part L: the fourth campaign, the last headlines (campaign4.tex); sentences of paper.tex, open.tex, sources.tex and summary.tex added on 5 December 2026", None, "## Not supported"),
    # fifth campaign (magnetic field), 12 December 2026
    ("M", "Part M: the opening of the division on the magnetic field (paper.tex), added on 12 December 2026", None, "## Not supported"),
]
NCOL = 7

def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]

def repair(line):
    """Escape pipes inside code spans and inline maths when a row has too many cells."""
    if len(cells(line)) == NCOL:
        return line
    fix = lambda m: m.group(0).replace("\\|", "\0").replace("|", "\\|").replace("\0", "\\|")
    line2 = re.sub(r"`[^`]*`", fix, line)
    if len(cells(line2)) != NCOL:
        line2 = re.sub(r"\$[^$]*\$", fix, line2)
    if len(cells(line2)) != NCOL:
        # a quoted row of another table
        line2 = re.sub(r'"[^"]*"', fix, line2)
    if len(cells(line2)) != NCOL:
        # a separator has a space on both sides; a bare pipe touching a symbol is mathematics
        inner = line2.strip()[1:-1]
        inner = re.sub(r"(?<!\\)\|(?=\S)|(?<=[^\s\\])\|", lambda m: "\\|", inner)
        line2 = "|" + inner + "|"
    return line2

def read_corrections():
    out, cur = [], None
    for l in (LED / "corrections.md").read_text().splitlines():
        m = re.match(r"## (\w+) \| (.*)$", l)
        if m:
            cur = {"part": m.group(1), "key": m.group(2).strip(), "used": False}
            out.append(cur)
        elif cur is not None:
            m = re.match(r"(present|support|status): (.*)$", l)
            if m:
                cur[m.group(1)] = m.group(2).strip()
    return out

def main():
    corr = read_corrections()
    body, counts, bad = [], {}, []
    for name, title, start, stop in PARTS:
        f = LED / f"{name}.md"
        if not f.exists():
            print(f"missing part {name}", file=sys.stderr)
            continue
        lines = f.read_text().splitlines()
        i0 = next((i for i, l in enumerate(lines) if l.startswith(start)), None) if start else \
             next(i for i, l in enumerate(lines) if l.startswith("## "))
        i1 = next((i for i, l in enumerate(lines) if l.startswith(stop)), len(lines))
        body.append(f"# {title}\n")
        for l in lines[i0:i1]:
            if not l.startswith("|"):
                body.append(l)
                continue
            l = repair(l)
            c = cells(l)
            body.append(l)
            if len(c) != NCOL:
                bad.append((name, l[:80]))
                continue
            if c[0] == "where" or set(c[0]) <= set("-: "):
                continue
            v = c[5].split("(")[0].strip().rstrip(",")
            # a key "A :: B" needs A in the first cell and B in the second (for parts whose first
            # cell is shared by several rows)
            def match(k):
                if " :: " in k["key"]:
                    a, b = k["key"].split(" :: ", 1)
                    return a in c[0] and b in c[1]
                return k["key"] in c[0]
            hit = [k for k in corr if k["part"] == name and match(k)]
            if hit:
                k = hit[0]
                k["used"] = True
                v = "corrected"
                esc = lambda t: t.replace("|", "\\|")
                body.append(f"| ↳ now | {esc(k['present'])} | {esc(k['support'])} | owner | {esc(k['status'])} | "
                            f"corrected | sentence changed by the owner after the row above was written; "
                            f"not re-read by an agent |")
            counts.setdefault(name, {}).setdefault(v, 0)
            counts[name][v] += 1
        body.append("")
    unused = [f"{k['part']} | {k['key']}" for k in corr if not k["used"]]
    tot = {}
    for d in counts.values():
        for v, n in d.items():
            tot[v] = tot.get(v, 0) + n
    head = (ROOT / "paper/ledger/HEAD.md").read_text()
    tab = ["| part | rows | " + " | ".join(sorted(tot)) + " |", "|---|---|" + "---|" * len(tot)]
    for name in counts:
        tab.append(f"| {name} | {sum(counts[name].values())} | " + " | ".join(str(counts[name].get(v, 0)) for v in sorted(tot)) + " |")
    tab.append(f"| all | {sum(tot.values())} | " + " | ".join(str(tot[v]) for v in sorted(tot)) + " |")
    (ROOT / "paper/LEDGER.md").write_text(head.rstrip() + "\n\n## Counts\n\n" + "\n".join(tab) + "\n\n" + "\n".join(body) + "\n")
    print("\n".join(tab))
    if unused:
        print("corrections that matched no row:", unused)
    if bad:
        print(f"{len(bad)} rows with a cell count other than {NCOL}:")
        for b in bad[:12]:
            print("  ", b)
    return 1 if unused else 0

if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""The result graph: assemble, check, emit.

  tools/dag.py assemble   one-off: build dag.md from consolidation/NODEMAP.md and consolidation/dagrows/*.md
  tools/dag.py check      validate dag.md against nodes/ and reviews/
  tools/dag.py emit       write nodes/order.tex, paper/route.tex, paper/route-figure.tex,
                          paper/build-info.tex, consolidation/dag.json, consolidation/dag.dot

After `assemble`, dag.md is the single source of truth and is edited by hand.
"""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUSES = ["accepted", "checked", "draft", "conjecture", "open", "numerics", "input"]
GROUPS = [
    ("A", "Exact expansions of the averaged channel"),
    ("B", "Localisation certificates at strong disorder"),
    ("C", "The plateau: size and shape"),
    ("D", "Approach to the plateau in time"),
    ("E", "The logarithmic time law at strong disorder"),
    ("F", "Fixed disorder: the spatial rate and its dependence on time"),
    ("K", "The chain and strips at fixed disorder"),
    ("H", "The channel in diamond norm"),
    ("L", "Every dimension: the hypercubic lattice and graphs of bounded degree"),
    ("M", "The square lattice in a magnetic field"),
    ("G", "Numerical evidence and the benchmark"),
    ("O", "Other models"),
    ("I", "Inputs from the literature"),
]
GROUPNAME = dict(GROUPS)


def cells(line):
    parts = [c.strip() for c in line.strip().strip("|").split("|")]
    return parts


def read_nodemap():
    rows = {}
    order = []
    for line in (ROOT / "consolidation/NODEMAP.md").read_text().splitlines():
        if not line.startswith("| ") or line.startswith("| id") or line.startswith("|---"):
            continue
        c = cells(line)
        if len(c) < 5:
            continue
        rows[c[0]] = dict(id=c[0], group=c[1], kind=c[2], status=c[3])
        order.append(c[0])
    return rows, order


def read_dagrows():
    out = {}
    for f in sorted((ROOT / "consolidation/dagrows").glob("*.md")):
        for line in f.read_text().splitlines():
            if not line.startswith("|") or re.match(r"\|\s*-", line) or re.match(r"\|\s*id\s*\|", line):
                continue
            # split on unescaped pipes
            c = re.split(r"(?<!\\)\|", line.strip())[1:-1]
            if len(c) < 6:
                print(f"WARNING {f.name}: row with {len(c)} cells: {line[:80]}")
                continue
            if len(c) > 6:  # bare pipes inside the statement (absolute values): escape them
                c = [c[0], "\\|".join(c[1:len(c) - 4])] + c[-4:]
            c = [x.strip() for x in c]
            ident = c[0].strip("` ")
            out[ident] = dict(statement=c[1], deps=c[2], source=c[3], referee=c[4], checks=c[5])
    return out


def clean_deps(s):
    s = s.replace("`", "")
    ids = [x.strip() for x in re.split(r"[,;]", s) if x.strip()]
    return [x for x in ids if x not in ("-", "—", "") and not x.startswith(("none", "dictionary"))]


def assemble():
    nm, order = read_nodemap()
    dr = read_dagrows()
    missing = [i for i in order if i not in dr]
    extra = [i for i in dr if i not in nm]
    if missing:
        print("no dagrow for:", ", ".join(missing))
    if extra:
        print("dagrow without NODEMAP row:", ", ".join(extra))
    L = ["# Result graph", "",
         "One row per result; one file `nodes/<id>.tex` per row. Statuses: `accepted` (the proof in the source report",
         "was judged correct by a referee model different from the author model, stated repairs applied), `checked`",
         "(accepted, and an identity or constant in it was reproduced by exact or closed-form computation), `draft`",
         "(derived, not refereed or refereed only in part), `conjecture`, `open` (an estimate named as missing),",
         "`numerics` (sampled evidence, never a proof), `input` (literature). Nothing is proved unless its row says",
         "`accepted` or `checked`. The referee read the source report; the",
         "node file is a transcription of it (see `reviews/<id>.md`).", "",
         "Edit this file by hand, then run `tools/dag.py check` and `tools/dag.py emit`.", "",
         "| id | kind | statement (one line) | depends on | status | source | referee | checks |",
         "|---|---|---|---|---|---|---|---|"]
    for g, name in GROUPS:
        ids = [i for i in order if nm[i]["group"] == g]
        if not ids:
            continue
        # inside a group: in the order in which the sources were written (first session, then reports 1 to 11,
        # then the experiment and the literature), keeping the order of NODEMAP within one source
        chron = ["x", "e", "s", "f", "h", "l", "c", "g", "k", "w", "b", "t",
                 "o", "a", "p", "y", "r", "m", "u", "v", "ch", "q", "d", "j", "qc", "i", "cu", "z", "n", "in"]  # campaign 3 (REPORT12 to 27); two-letter prefixes: ch = 27, qc = 26, cu = 25
        ids.sort(key=lambda i: chron.index(i.split("-")[0]) if i.split("-")[0] in chron else len(chron))
        L.append(f"| **{g}. {name}** | | | | | | | |")
        for i in ids:
            r = dr.get(i, dict(statement="(row not yet written)", deps="", source="", referee="", checks=""))
            deps = ", ".join(clean_deps(r["deps"])) or "—"
            L.append(f"| {i} | {nm[i]['kind']} | {r['statement']} | {deps} | {nm[i]['status']} | "
                     f"{r['source']} | {r['referee']} | {r['checks']} |")
    (ROOT / "dag.md").write_text("\n".join(L) + "\n")
    print(f"dag.md written: {len(order)} rows")


def read_dag():
    nodes = []
    group = None
    for line in (ROOT / "dag.md").read_text().splitlines():
        if not line.startswith("|") or line.startswith("| id") or line.startswith("|---"):
            continue
        c = [x.strip() for x in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        m = re.match(r"\*\*([A-Z])\. (.*)\*\*", c[0])
        if m:
            group = m.group(1)
            continue
        if len(c) != 8:
            raise SystemExit(f"dag.md: row for {c[0]} has {len(c)} cells, expected 8")
        nodes.append(dict(id=c[0], kind=c[1], statement=c[2], deps=clean_deps(c[3]), status=c[4].split()[0],
                          source=c[5], referee=c[6], checks=c[7], group=group))
    return nodes


def nodehead(ident):
    f = ROOT / "nodes" / f"{ident}.tex"
    if not f.exists():
        return None
    s = f.read_text()
    i = s.find("\\nodehead")
    if i < 0:
        return {}
    # parse four brace groups
    args, j = [], i + len("\\nodehead")
    for _ in range(4):
        while s[j] in " \n\t":
            j += 1
        assert s[j] == "{", f"{ident}: bad nodehead"
        depth, k = 0, j
        while True:
            if s[k] == "{" and s[k - 1] != "\\":
                depth += 1
            elif s[k] == "}" and s[k - 1] != "\\":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        args.append(s[j + 1:k])
        j = k + 1
    return dict(id=args[0], title=args[1], status=args[2].strip(), deps=re.findall(r"\\nref\{([^}]*)\}", args[3]),
                body=s)


def toposort(nodes):
    idx = {n["id"]: n for n in nodes}
    state, order, cyc = {}, [], []

    def visit(i, stack):
        if state.get(i) == 2:
            return
        if state.get(i) == 1:
            cyc.append(stack[stack.index(i):] + [i])
            return
        state[i] = 1
        for d in idx[i]["deps"]:
            if d in idx:
                visit(d, stack + [i])
        state[i] = 2
        order.append(i)

    for n in nodes:
        visit(n["id"], [])
    return order, cyc


def weak_ancestors(nodes):
    """For each accepted or checked node: the transitive dependencies that are not proved
    (draft, conjecture, open, numerics), and the inputs from the literature."""
    idx = {n["id"]: n for n in nodes}
    memo = {}

    def anc(i, stack=()):
        if i in memo:
            return memo[i]
        out = set()
        for d in idx[i]["deps"]:
            if d in idx and d not in stack:
                out.add(d)
                out |= anc(d, stack + (i,))
        memo[i] = out
        return out

    res = {}
    for n in nodes:
        if n["status"] in ("accepted", "checked"):
            a = anc(n["id"])
            weak = sorted(x for x in a if idx[x]["status"] in ("draft", "conjecture", "open", "numerics"))
            inputs = sorted(x for x in a if idx[x]["status"] == "input")
            res[n["id"]] = (weak, inputs)
    return res


def check():
    nodes = read_dag()
    ids = [n["id"] for n in nodes]
    bad = 0

    def err(msg):
        nonlocal bad
        bad += 1
        print("ERROR", msg)

    for i in set(ids):
        if ids.count(i) > 1:
            err(f"duplicate id {i}")
    idset = set(ids)
    for n in nodes:
        if n["status"] not in STATUSES:
            err(f"{n['id']}: status {n['status']!r}")
        for d in n["deps"]:
            if d not in idset:
                err(f"{n['id']}: dependency {d!r} is not a node")
        h = nodehead(n["id"])
        if h is None:
            err(f"{n['id']}: nodes/{n['id']}.tex missing")
            continue
        if h.get("id") != n["id"]:
            err(f"{n['id']}: nodehead id is {h.get('id')!r}")
        if h.get("status") != n["status"]:
            err(f"{n['id']}: status in node file {h.get('status')!r}, in dag.md {n['status']!r}")
        if set(h.get("deps", [])) != set(n["deps"]):
            only_node = sorted(set(h.get("deps", [])) - set(n["deps"]))
            only_dag = sorted(set(n["deps"]) - set(h.get("deps", [])))
            err(f"{n['id']}: dependencies differ; only in node file {only_node}, only in dag.md {only_dag}")
        body = h.get("body", "")
        for m in re.findall(r"\\nref\{([^}]*)\}", body):
            if m not in idset:
                err(f"{n['id']}: \\nref to unknown node {m!r}")
        has_proof = "\\begin{proof}" in body
        if n["status"] in ("accepted", "checked") and not has_proof and n["kind"] not in ("input",):
            print(f"note   {n['id']}: {n['status']} but no proof environment")
        if n["status"] in ("numerics", "conjecture", "open", "input") and has_proof:
            print(f"note   {n['id']}: {n['status']} but has a proof environment")
        if not (ROOT / "reviews" / f"{n['id']}.md").exists():
            err(f"{n['id']}: reviews/{n['id']}.md missing")
        # a proved node must not rest on an unproved one without saying so
        if n["status"] in ("accepted", "checked"):
            st = {x["id"]: x["status"] for x in nodes}
            weak = [d for d in n["deps"] if st.get(d) in ("draft", "conjecture", "open", "numerics")]
            if weak:
                print(f"note   {n['id']}: {n['status']} but depends on unproved {weak}")
    for f in sorted((ROOT / "nodes").glob("*.tex")):
        if f.stem not in idset and f.stem not in ("macros", "main", "order"):
            err(f"nodes/{f.name} has no row in dag.md")
    order, cyc = toposort(nodes)
    for c in cyc:
        err("cycle: " + " -> ".join(c))
    counts = {s: sum(1 for n in nodes if n["status"] == s) for s in STATUSES}
    print(f"{len(nodes)} nodes:", ", ".join(f"{v} {k}" for k, v in counts.items() if v))
    print("check:", "FAILED" if bad else "passed", f"({bad} errors)")
    return bad == 0


def tex_escape(s):
    return (s.replace("\\", r"\textbackslash{}").replace("&", r"\&").replace("%", r"\%").replace("#", r"\#")
            .replace("_", r"\_").replace("$", r"\$").replace("{", r"\{").replace("}", r"\}")
            .replace("^", r"\^{}").replace("~", r"\~{}"))


def layout(group_nodes, idx):
    """Layered layout inside one group: layer = longest path over in-group dependencies."""
    ids = [n["id"] for n in group_nodes]
    inset = set(ids)
    layer = {}

    def lay(i, seen=()):
        if i in layer:
            return layer[i]
        ds = [d for d in idx[i]["deps"] if d in inset and d not in seen]
        layer[i] = 1 + max((lay(d, seen + (i,)) for d in ds), default=-1)
        return layer[i]

    for i in ids:
        lay(i)
    nl = max(layer.values()) + 1 if layer else 0
    cols = [[i for i in ids if layer[i] == L] for L in range(nl)]
    pos = {}
    for L, col in enumerate(cols):
        if L > 0:  # order by mean position of in-group predecessors
            def key(i):
                ps = [pos[d][1] for d in idx[i]["deps"] if d in pos]
                return (sum(ps) / len(ps)) if ps else 1e9
            col.sort(key=key)
        for r, i in enumerate(col):
            pos[i] = (L, r - (len(col) - 1) / 2.0)
    return pos, cols


def emit():
    nodes = read_dag()
    idx = {n["id"]: n for n in nodes}
    heads = {n["id"]: (nodehead(n["id"]) or {}) for n in nodes}
    # order.tex for the standalone nodes/main.tex
    L = ["% generated by tools/dag.py emit from dag.md; do not edit"]
    for g, name in GROUPS:
        gs = [n for n in nodes if n["group"] == g]
        if gs:
            L.append(f"% --- {g}. {name}")
            L += [f"\\nodefile{{{n['id']}}}" for n in gs]
    (ROOT / "nodes/order.tex").write_text("\n".join(L) + "\n")
    # route.tex
    L = ["% generated by tools/dag.py emit from dag.md; do not edit",
         "% \\routelemma{id}{status}{}{short name}"]
    for g, name in GROUPS:
        gs = [n for n in nodes if n["group"] == g]
        if gs:
            L.append(f"% {g}. {name}")
        for n in gs:
            title = heads[n["id"]].get("title", n["id"])
            L.append(f"\\routelemma{{{n['id']}}}{{{n['status']}}}{{}}{{{title}}}")
    for g, name in GROUPS:
        gs = [n["id"] for n in nodes if n["group"] == g]
        L.append(f"\\expandafter\\def\\csname ps@group@{g}\\endcsname{{{','.join(gs)}}}")
    wa = weak_ancestors(nodes)
    for i, (weak, inputs) in wa.items():
        if weak:
            L.append(f"\\expandafter\\def\\csname ps@rests@{i}\\endcsname{{{','.join(weak)}}}")
    (ROOT / "paper/route.tex").write_text("\n".join(L) + "\n")
    C = ["# Closure of the refereed results", "",
         "Generated by `tools/dag.py emit`. For each result with status `accepted` or `checked`: the results it",
         "depends on, directly or through other results, that are not proved (`draft`, `conjecture`, `open`,",
         "`numerics`), and the literature inputs it uses. A refereed result with an entry in the second column is",
         "proved only relative to those results. Dependencies are the `\\nref` citations inside statements and",
         "proofs; citations in remarks do not count.", "",
         "| result | status | unproved results it rests on | literature inputs |", "|---|---|---|---|"]
    for n in nodes:
        if n["id"] in wa:
            weak, inputs = wa[n["id"]]
            C.append(f"| {n['id']} | {n['status']} | {', '.join(weak) or '—'} | {', '.join(inputs) or '—'} |")
    nweak = sum(1 for w, _ in wa.values() if w)
    C += ["", f"{len(wa)} refereed results; {nweak} rest on at least one unproved result; "
              f"{len(wa) - nweak} rest only on refereed results and literature inputs."]
    (ROOT / "consolidation/CLOSURE.md").write_text("\n".join(C) + "\n")
    info_closure = (f"\\expandafter\\def\\csname ps@count@conditional\\endcsname{{{nweak}}}\n"
                    f"\\expandafter\\def\\csname ps@count@unconditional\\endcsname{{{len(wa) - nweak}}}\n")
    # route-figure.tex: one macro per group, \routefigure{A} draws the group's graph
    mark = dict(accepted="\\markring", checked="\\markdisc", draft="\\markdraft", conjecture="\\markopen",
                open="\\markopen", numerics="\\marknum", input="\\markinput")
    F = ["% generated by tools/dag.py emit from dag.md; do not edit",
         "% \\routefigure{<group letter>}: the results of one group in the order of print, with the dependencies",
         "% inside the group as arcs (from a result to a result that uses it). Dependencies on other groups",
         "% are listed under the figure by the caller."]
    for g, name in GROUPS:
        gs = [n for n in nodes if n["group"] == g]
        if not gs:
            continue
        # arc diagram: one row per result in the order of print, marks in a column, number and
        # title to the right, dependencies inside the group as arcs on the left
        row = {n["id"]: r for r, n in enumerate(gs)}
        dy, x0 = 3.55, 29.0
        # a figure longer than a page is cut into pieces: the first shares its page with the
        # heading of the division, the others fill a page each
        FIRST, FULL = 30, 50
        cuts, r0 = [], 0
        while r0 < len(gs):
            r1 = min(len(gs), r0 + (FIRST if not cuts else FULL))
            cuts.append((r0, r1))
            r0 = r1
        piece = {}
        for k, (a0, a1) in enumerate(cuts):
            for n in gs[a0:a1]:
                piece[n["id"]] = k
        T = [f"\\expandafter\\def\\csname ps@routefig@{g}\\endcsname{{%"]
        for k, (a0, a1) in enumerate(cuts):
            T += ["\\ps@routepiece{%" if k == 0 else "\\ps@routenext{%",
                  "\\begin{tikzpicture}[x=1mm,y=1mm,>={Stealth[length=1.3mm,width=0.9mm]}]",
                  f"\\path[use as bounding box] (0,{dy * 0.6:.2f}) rectangle (150,{-(a1 - a0 - 1) * dy - dy * 0.6:.2f});"]
            for n in gs[a0:a1]:
                y = -(row[n["id"]] - a0) * dy
                title = heads[n["id"]].get("title", n["id"])
                if len(title) > 74:
                    title = title[:72].rsplit(" ", 1)[0].rstrip(",;:") + "\\,\\dots"
                T.append(f"\\node[inner sep=0.9pt] ({n['id']}) at ({x0:.2f},{y:.2f}) {{{mark[n['status']]}}};"
                         f"\\node[anchor=west,inner sep=0pt] at ({x0 + 2.6:.2f},{y:.2f}) "
                         f"{{\\routefiglabel{{{n['id']}}}{{{title}}}}};")
            for n in gs[a0:a1]:
                for d in n["deps"]:
                    if d not in row:
                        continue
                    y1 = -(row[n["id"]] - a0) * dy
                    if piece[d] == k:
                        y0 = -(row[d] - a0) * dy
                        w = min(2.2 + 1.15 * abs(row[d] - row[n["id"]]), 27.0)
                        T.append(f"\\draw[->,rule,line width=0.3pt] ({x0 - 1.3:.2f},{y0:.2f}) .. controls "
                                 f"({x0 - 1.3 - w:.2f},{y0:.2f}) and ({x0 - 1.3 - w:.2f},{y1:.2f}) .. "
                                 f"({x0 - 1.3:.2f},{y1:.2f});")
                    else:
                        # the result used is on another piece: a dashed stub from that side
                        sgn = 1.0 if piece[d] < k else -1.0
                        T.append(f"\\draw[->,rule,line width=0.3pt,densely dashed] "
                                 f"({x0 - 5.3:.2f},{y1 + sgn * dy * 0.42:.2f}) .. controls "
                                 f"({x0 - 5.3:.2f},{y1:.2f}) .. ({x0 - 1.3:.2f},{y1:.2f});")
            T.append("\\end{tikzpicture}}%")
        T.append("}")
        F += T
        ext = sorted({d for n in gs for d in n["deps"] if d in idx and idx[d]["group"] != g})
        F.append(f"\\expandafter\\def\\csname ps@routeext@{g}\\endcsname{{{','.join(ext)}}}")
    (ROOT / "paper/route-figure.tex").write_text("\n".join(F) + "\n")
    # group-level graph (counts of cross-group dependencies)
    cross = {}
    for n in nodes:
        for d in n["deps"]:
            if d in idx and idx[d]["group"] != n["group"]:
                cross[(idx[d]["group"], n["group"])] = cross.get((idx[d]["group"], n["group"]), 0) + 1
    # build-info
    counts = {s: sum(1 for n in nodes if n["status"] == s) for s in STATUSES}
    proved = counts["accepted"] + counts["checked"]
    today = datetime.date.today().strftime("%-d %b %Y")
    info = (f"\\def\\ps@built{{{today}}}"
            f"\\def\\ps@counts{{{len(nodes)} results: {proved} refereed, {counts['draft']} drafts, "
            f"{counts['conjecture'] + counts['open']} open, {counts['numerics']} numerical, "
            f"{counts['input']} inputs}}\n")
    for s in STATUSES:
        info += f"\\expandafter\\def\\csname ps@count@{s}\\endcsname{{{counts[s]}}}\n"
    info += f"\\expandafter\\def\\csname ps@count@all\\endcsname{{{len(nodes)}}}\n"
    info += f"\\expandafter\\def\\csname ps@count@proved\\endcsname{{{proved}}}\n"
    (ROOT / "paper/build-info.tex").write_text(info + info_closure)
    # json and dot
    (ROOT / "consolidation/dag.json").write_text(json.dumps(
        dict(nodes=[{k: n[k] for k in ("id", "group", "kind", "status", "deps", "statement", "source", "referee", "checks")}
                    for n in nodes], cross_group={f"{a}->{b}": v for (a, b), v in sorted(cross.items())}),
        indent=1, ensure_ascii=False))
    shape = dict(accepted="ellipse", checked="doublecircle", draft="ellipse", conjecture="diamond", open="diamond",
                 numerics="box", input="box")
    D = ["digraph results {", " rankdir=LR; node [fontsize=9];"]
    for g, name in GROUPS:
        gs = [n for n in nodes if n["group"] == g]
        if gs:
            D.append(f' subgraph cluster_{g} {{ label="{g}. {name}";')
            D += [f'  "{n["id"]}" [shape={shape[n["status"]]}'
                  + (', style=dashed' if n["status"] in ("draft", "conjecture", "open") else '') + '];' for n in gs]
            D.append(" }")
    for n in nodes:
        D += [f' "{d}" -> "{n["id"]}";' for d in n["deps"] if d in idx]
    D.append("}")
    (ROOT / "consolidation/dag.dot").write_text("\n".join(D) + "\n")
    print("emitted: nodes/order.tex, paper/route.tex, paper/route-figure.tex, paper/build-info.tex, "
          "consolidation/dag.json, consolidation/dag.dot")
    print("cross-group dependencies:", ", ".join(f"{a}->{b}:{v}" for (a, b), v in sorted(cross.items())))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "assemble":
        assemble()
    elif cmd == "check":
        sys.exit(0 if check() else 1)
    elif cmd == "emit":
        emit()
    else:
        print(__doc__)
        sys.exit(2)

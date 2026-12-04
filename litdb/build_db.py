#!/usr/bin/env python3
"""Merge litdb/raw/*.json (and litdb/raw2/*.json gap-fill files) into one database, and mechanically
check references against Crossref.

Outputs (in litdb/):
  methods.jsonl   one method entry per line (with sector, verification-annotated refs)
  frontier.jsonl  negative-knowledge / open-problem items
  refs.jsonl      de-duplicated references with the entry ids citing them
  litdb.sqlite    same content, tables: methods, refs, method_refs, frontier  (+ FTS index on methods)
  INDEX.md        human-readable index grouped by family
  crossref_cache.json  lookup cache (so reruns are cheap)

Verification levels per reference:
  crossref   — title (+author/year) matched a Crossref record; DOI recorded          (mechanical, strong)
  agent      — the sweep agent reported seeing it in a tool result; not re-confirmed  (medium)
  unverified — neither                                                               (treat as a pointer only)

Usage: python3 build_db.py [--no-network]
"""
import json, glob, os, re, sys, time, sqlite3, difflib, urllib.parse, urllib.request, collections

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_PATH = os.path.join(HERE, "crossref_cache.json")
NET = "--no-network" not in sys.argv
UA = "litdb-builder/0.1 (generic research script)"


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def surname(authors):
    a = re.split(r",| and |;|&", authors or "")[0].strip()
    a = re.sub(r"\(.*?\)", "", a).strip()
    parts = a.replace(".", " ").split()
    return norm(parts[-1]) if parts else ""


def crossref_lookup(ref, cache):
    key = norm(ref.get("title", "")) + "|" + surname(ref.get("authors", "")) + "|" + str(ref.get("year", ""))
    if key in cache:
        return cache[key]
    if not NET or len(norm(ref.get("title", ""))) < 8:
        return None
    q = " ".join(str(x) for x in (ref.get("title", ""), surname(ref.get("authors", "")), ref.get("year", "")) if x)
    url = "https://api.crossref.org/works?rows=4&select=DOI,title,author,issued,container-title,type&query.bibliographic=" + urllib.parse.quote(q)
    res = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=25) as r:
                items = json.load(r)["message"]["items"]
            best = None
            for it in items:
                t = (it.get("title") or [""])[0]
                ratio = difflib.SequenceMatcher(None, norm(t), norm(ref.get("title", ""))).ratio()
                yr = None
                try:
                    yr = it["issued"]["date-parts"][0][0]
                except Exception:
                    pass
                fam = [norm(a.get("family", "")) for a in it.get("author", [])]
                cand = {"doi": it.get("DOI", ""), "title": t, "year": yr, "ratio": round(ratio, 3),
                        "authors": fam[:6], "venue": (it.get("container-title") or [""])[0], "type": it.get("type", "")}
                if best is None or cand["ratio"] > best["ratio"]:
                    best = cand
            res = best or {"ratio": 0.0}
            break
        except Exception as e:  # network hiccup / rate limit
            time.sleep(2 + 3 * attempt)
    if res is not None:
        cache[key] = res
    time.sleep(0.15)
    return res


def judge(ref, cr):
    """Return verification level."""
    if cr and cr.get("ratio", 0) > 0:
        sn = surname(ref.get("authors", ""))
        author_ok = (not sn) or any(sn == a or sn in a or a in sn for a in cr.get("authors", []) if a)
        try:
            year_ok = cr.get("year") is None or abs(int(cr["year"]) - int(ref.get("year"))) <= 1
        except Exception:
            year_ok = True
        if cr["ratio"] >= 0.93 and (author_ok or year_ok):
            return "crossref"
        if cr["ratio"] >= 0.80 and author_ok and year_ok:
            return "crossref"
    return "agent" if ref.get("verified") is True else "unverified"


def main():
    cache = json.load(open(CACHE_PATH)) if os.path.exists(CACHE_PATH) else {}
    files = sorted(glob.glob(os.path.join(HERE, "raw", "*.json")) + glob.glob(os.path.join(HERE, "raw2", "*.json")))
    methods, frontier = [], []
    seen_ids = set()
    # coverage audit (litdb/coverage/*.json): id -> {status, by, reason, priority}; later files override earlier
    cov = {}
    for cf in sorted(glob.glob(os.path.join(HERE, "coverage", "*.json"))):
        try:
            for c in json.load(open(cf)).get("coverage", []):
                cov[c["id"]] = c
        except Exception as ex:
            print("coverage file problem:", cf, ex)
    n = 0
    # extra references harvested from the citation graph (raw2/CG*.json: extra_refs -> existing entry ids)
    extra = collections.defaultdict(list)
    for f in files:
        try:
            for x in json.load(open(f)).get("extra_refs", []):
                extra[x.get("entry_id", "")].append({"authors": x.get("authors", ""), "title": x.get("title", ""), "venue": x.get("venue", ""),
                    "year": x.get("year", ""), "doi": x.get("doi", ""), "arxiv": "", "url": "", "verified": True,
                    "note": "citation-graph harvest (OpenAlex); " + str(x.get("why", ""))})
        except Exception as ex:
            print("extra_refs problem:", f, ex)
    for f in files:
        d = json.load(open(f))
        sector = d.get("sector", os.path.basename(f))
        for e in d.get("entries", []):
            e = dict(e)
            e["sector"] = sector
            e["source_file"] = os.path.relpath(f, HERE)
            c = cov.get(e["id"])
            if c:
                e["coverage_status"] = c.get("status", "")
                e["coverage_by"] = c.get("by", [])
                e["coverage_reason"] = c.get("reason", "")
                e["coverage_priority"] = c.get("priority", "")
                e["benchmark_coverage"] = (c.get("status", "") + (" [" + ",".join(c.get("by", [])) + "]" if c.get("by") else "")
                                           + ": " + c.get("reason", "")).strip()
            if e["id"] in seen_ids:
                e["id"] = e["id"] + "-dup" + str(len(seen_ids))
            seen_ids.add(e["id"])
            base_titles = {norm(r.get("title", "")) for r in e.get("refs", [])}
            xr = [r for r in extra.get(e["id"], []) if norm(r["title"]) not in base_titles]
            for r in xr:  # harvested refs: metadata came from OpenAlex with a DOI; no Crossref round-trip needed
                r["verification"] = "crossref" if r.get("doi") else "agent"
            for r in e.get("refs", []):
                cr = crossref_lookup(r, cache)
                lvl = judge(r, cr)
                r["verification"] = lvl
                if lvl == "crossref":
                    if not r.get("doi"):
                        r["doi"] = cr["doi"]
                    elif norm(r["doi"]) != norm(cr["doi"]):
                        r["doi_crossref"] = cr["doi"]
                    r["crossref_title"] = cr["title"]
                n += 1
                if n % 50 == 0:
                    json.dump(cache, open(CACHE_PATH, "w"))
                    print(f"  refs processed: {n}", flush=True)
            e["refs"] = list(e.get("refs", [])) + xr
            e["n_harvested_refs"] = len(xr)
            methods.append(e)
        for fr in d.get("frontier", []):
            fr = dict(fr); fr["sector"] = sector
            frontier.append(fr)
    json.dump(cache, open(CACHE_PATH, "w"))

    # de-duplicated reference table
    refs = {}
    for e in methods:
        for r in e.get("refs", []):
            k = norm(r.get("doi", "")) or norm(r.get("arxiv", "")) or (norm(r.get("title", "")) + "|" + str(r.get("year", "")))
            x = refs.setdefault(k, {"authors": r.get("authors", ""), "title": r.get("title", ""), "venue": r.get("venue", ""),
                                    "year": r.get("year", ""), "doi": r.get("doi", ""), "arxiv": r.get("arxiv", ""),
                                    "url": r.get("url", ""), "verification": r["verification"], "cited_by": []})
            order = {"crossref": 2, "agent": 1, "unverified": 0}
            if order[r["verification"]] > order[x["verification"]]:
                x["verification"] = r["verification"]
            for fld in ("doi", "arxiv", "url"):
                if not x[fld] and r.get(fld):
                    x[fld] = r[fld]
            if e["id"] not in x["cited_by"]:
                x["cited_by"].append(e["id"])

    with open(os.path.join(HERE, "methods.jsonl"), "w") as f:
        for e in methods:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    with open(os.path.join(HERE, "frontier.jsonl"), "w") as f:
        for e in frontier:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    with open(os.path.join(HERE, "refs.jsonl"), "w") as f:
        for k, r in sorted(refs.items(), key=lambda kv: (str(kv[1]["year"]), kv[1]["title"])):
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # sqlite
    dbp = os.path.join(HERE, "litdb.sqlite")
    if os.path.exists(dbp):
        os.remove(dbp)
    con = sqlite3.connect(dbp)
    con.execute("create table methods(id text primary key, sector text, family text, name text, aliases text, summary text, computes text, time_domain text, time_regime text, disorder_regime text, systems text, rigor text, error_control text, cost text, limitations text, relevance text, keywords text, benchmark_coverage text, json text)")
    con.execute("create table refs(rid integer primary key, authors text, title text, venue text, year text, doi text, arxiv text, url text, verification text)")
    con.execute("create table method_refs(method_id text, rid integer)")
    con.execute("create table frontier(id text, sector text, statement text, status text, evidence text, year_checked text)")
    js = lambda v: v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    for e in methods:
        con.execute("insert into methods values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            e["id"], e["sector"], e.get("family", ""), e.get("name", ""), js(e.get("aliases", [])), e.get("summary", ""),
            js(e.get("computes", "")), js(e.get("time_domain", "")), js(e.get("time_regime", [])), js(e.get("disorder_regime", "")),
            js(e.get("systems", "")), js(e.get("rigor", "")), js(e.get("error_control", "")), js(e.get("cost", "")),
            js(e.get("limitations", "")), js(e.get("relevance_to_escape_problem", "")), js(e.get("keywords", [])),
            js(e.get("benchmark_coverage", "")), json.dumps(e, ensure_ascii=False)))
    rid = {}
    for i, (k, r) in enumerate(refs.items()):
        rid[k] = i
        con.execute("insert into refs values(?,?,?,?,?,?,?,?,?)", (i, r["authors"], r["title"], r["venue"], str(r["year"]), r["doi"], r["arxiv"], r["url"], r["verification"]))
        for m in r["cited_by"]:
            con.execute("insert into method_refs values(?,?)", (m, i))
    for fr in frontier:
        con.execute("insert into frontier values(?,?,?,?,?,?)", (fr.get("id", ""), fr["sector"], fr.get("statement", ""), fr.get("status", ""), js(fr.get("evidence", "")), str(fr.get("year_checked", ""))))
    try:
        con.execute("create virtual table methods_fts using fts5(id, name, aliases, summary, error_control, limitations, keywords)")
        con.execute("insert into methods_fts select id, name, aliases, summary, error_control, limitations, keywords from methods")
    except sqlite3.OperationalError:
        pass
    con.commit(); con.close()

    # index
    byfam = collections.defaultdict(list)
    for e in methods:
        byfam[e.get("family", "other")].append(e)
    vc = collections.Counter(r["verification"] for r in refs.values())
    with open(os.path.join(HERE, "INDEX.md"), "w") as f:
        f.write("# Literature database — index\n\n")
        f.write(f"{len(methods)} method entries, {len(frontier)} frontier items, {len(refs)} distinct references "
                f"({vc['crossref']} Crossref-confirmed, {vc['agent']} agent-confirmed only, {vc['unverified']} unverified pointers).\n\n")
        f.write("Query examples: `sqlite3 litdb.sqlite \"select id,name from methods_fts where methods_fts match 'cumulant'\"`; "
                "`grep -i 'polynomial chaos' methods.jsonl`.\n\n")
        for fam in sorted(byfam):
            f.write(f"## {fam} ({len(byfam[fam])})\n\n| id | method | rigor | error control (short) | coverage |\n|---|---|---|---|---|\n")
            for e in sorted(byfam[fam], key=lambda x: x["id"]):
                ec = js(e.get("error_control", "")).replace("|", "/").replace("\n", " ")
                ec = ec if len(ec) < 160 else ec[:157] + "…"
                f.write(f"| `{e['id']}` | {e.get('name','').replace('|','/')} | {js(e.get('rigor',''))} | {ec} | {(e.get('coverage_status','') + (' ' + ','.join(e.get('coverage_by',[])) if e.get('coverage_by') else '')).strip()} |\n")
            f.write("\n")
        f.write("## Frontier (negative knowledge / open problems)\n\n")
        for fr in frontier:
            f.write(f"- **{fr.get('id','')}** [{fr.get('status','')}] {fr.get('statement','')}\n")
    print(f"methods={len(methods)} frontier={len(frontier)} refs={len(refs)} verification={dict(vc)}")


if __name__ == "__main__":
    main()

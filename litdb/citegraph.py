#!/usr/bin/env python3
"""Systematic citation-graph harvest (OpenAlex): for every Crossref-confirmed reference in the database
with a moderate citation count, list the works citing it; rank candidate works by how many database
references they cite; keep those matching topic keywords and not already in the database.
Output: citegraph/candidates.jsonl (title, year, doi, abstract, n_seed_hits, seeds) + citegraph/stats.json
Polite: ~1 request/s, generic User-Agent, cached on disk."""
import json, os, re, sys, time, urllib.parse, urllib.request, collections
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "citegraph"); os.makedirs(OUT, exist_ok=True)
UA = "litdb-builder/0.1 (generic research script)"
norm = lambda s: re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()

FAILS = [0]; STOP = [False]
def get(url, cache):
    p = os.path.join(OUT, "cache_" + cache + ".json")
    if os.path.exists(p):
        return json.load(open(p))
    if STOP[0]:
        return None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                d = json.load(r)
            json.dump(d, open(p, "w")); time.sleep(1.0); return d
        except Exception as e:
            print("    request failed:", cache, repr(e)[:120], flush=True)
            if "429" in repr(e) or "403" in repr(e):
                FAILS[0] += 1
                if FAILS[0] > 12:
                    print("    budget apparently exhausted; stopping requests", flush=True); STOP[0] = True; return None
            time.sleep(8 + 12 * attempt)
    return None

refs = [json.loads(l) for l in open(os.path.join(HERE, "refs.jsonl"))]
dois = sorted({r["doi"].lower().replace("https://doi.org/", "") for r in refs if r.get("doi") and r["verification"] == "crossref"})
known_doi = {r["doi"].lower().replace("https://doi.org/", "") for r in refs if r.get("doi")}
known_title = {norm(r["title"]) for r in refs if r.get("title")}
print("db dois:", len(dois), flush=True)
# 1. resolve DOIs -> OpenAlex ids + citation counts
meta = {}
for i in range(0, len(dois), 40):
    chunk = [d for d in dois[i:i + 40] if "|" not in d and "," not in d]
    url = "https://api.openalex.org/works?per-page=100&select=id,doi,title,publication_year,cited_by_count&filter=doi:" + urllib.parse.quote("|".join(chunk), safe="|/:.()-_;")
    d = get(url, f"meta_{i:05d}")
    for w in (d or {}).get("results", []):
        meta[w["id"].rsplit("/", 1)[-1]] = w
print("resolved:", len(meta), flush=True)
LO, HI, MINYEAR = 3, 450, 1995
seeds = [w for w in meta.values() if LO <= (w.get("cited_by_count") or 0) <= HI and (w.get("publication_year") or 0) >= MINYEAR]
PRIO = ["g0", "s07", "r3", "s08", "t2", "t3", "g1", "g4", "r1", "r2", "t1", "s03", "s06", "g7", "s01", "s04", "g2", "g5", "s11", "s09", "s02", "s05", "g3", "g6", "s10", "s12"]
doi2pri = {}
for r in refs:
    if r.get("doi"):
        pr = min([PRIO.index(c.split("-")[0]) if c.split("-")[0] in PRIO else 99 for c in r.get("cited_by", [])] or [99])
        doi2pri[r["doi"].lower().replace("https://doi.org/", "")] = pr
def pri(w):
    d = (w.get("doi") or "").lower().replace("https://doi.org/", "")
    return (doi2pri.get(d, 99), -(w.get("publication_year") or 0))
seeds = sorted(seeds, key=pri)[:520]
print("seeds:", len(seeds), flush=True)
# 2. citers of each seed
def abstract(inv):
    if not inv: return ""
    pos = {}
    for w, ps in inv.items():
        for q in ps: pos[q] = w
    return " ".join(pos[k] for k in sorted(pos))[:1800]
cand = {}
for n, s in enumerate(seeds):
    sid = s["id"].rsplit("/", 1)[-1]; cursor = "*"; page = 0
    while cursor and page < 1:
        url = ("https://api.openalex.org/works?per-page=200&select=id,doi,title,publication_year,cited_by_count,abstract_inverted_index,authorships,primary_location"
               f"&filter=cites:{sid}&cursor={urllib.parse.quote(cursor)}")
        d = get(url, f"cit_{sid}_{page}")
        if not d: break
        for w in d.get("results", []):
            wid = w["id"].rsplit("/", 1)[-1]
            c = cand.setdefault(wid, {"id": wid, "title": w.get("title") or "", "year": w.get("publication_year"), "doi": (w.get("doi") or "").lower().replace("https://doi.org/", ""),
                                      "cited_by": w.get("cited_by_count"), "abstract": abstract(w.get("abstract_inverted_index")),
                                      "authors": ", ".join(a["author"]["display_name"] for a in (w.get("authorships") or [])[:6]),
                                      "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name", "") if w.get("primary_location") else "", "seeds": []})
            c["seeds"].append(sid)
        cursor = d.get("meta", {}).get("next_cursor"); page += 1
    if n % 25 == 0: print(f"  seed {n}/{len(seeds)}  candidates {len(cand)}", flush=True)
# 3. filter
A = re.compile(r"disorder|random|stochastic|ensemble|averag|quenched|anderson|locali[sz]|impurit|noise|inhomogen", re.I)
B = re.compile(r"dynamic|time|evolution|propagat|quench|transport|diffusi|relax|spread|wave.?packet|return prob|survival|channel|master equation|kinetic|decoheren|dephas|echo|correlat", re.I)
out = []; n_known = 0
for c in cand.values():
    c["n_seed_hits"] = len(set(c["seeds"])); c["seeds"] = sorted(set(c["seeds"]))[:12]
    if (c["doi"] and c["doi"] in known_doi) or norm(c["title"]) in known_title:
        n_known += 1; continue
    txt = c["title"] + " " + c["abstract"]
    if c["n_seed_hits"] >= 2 and A.search(txt) and B.search(txt) and len(c["title"]) > 8:
        out.append(c)
out.sort(key=lambda c: (-c["n_seed_hits"], -(c["year"] or 0)))
with open(os.path.join(OUT, "candidates.jsonl"), "w") as f:
    for c in out: f.write(json.dumps(c, ensure_ascii=False) + "\n")
hist = collections.Counter(min(c["n_seed_hits"], 10) for c in out)
json.dump({"n_db_dois": len(dois), "n_resolved": len(meta), "n_seeds": len(seeds), "n_citing_works": len(cand), "n_citing_already_in_db": n_known,
           "n_candidates": len(out), "hits_hist": dict(sorted(hist.items()))}, open(os.path.join(OUT, "stats.json"), "w"), indent=1)
print(open(os.path.join(OUT, "stats.json")).read())

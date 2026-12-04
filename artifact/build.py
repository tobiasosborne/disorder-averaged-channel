#!/usr/bin/env python3
"""Assemble atlas.html from template.html + app.js + data.json + methods.py (run extract.py first)."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from methods import M
t = open(os.path.join(H, "template.html")).read()
data = open(os.path.join(H, "data.json")).read()
app = open(os.path.join(H, "app.js")).read()
meth = json.dumps(M, ensure_ascii=False, separators=(",", ":"))
for s in (data, meth, app):
    assert "</script" not in s
out = t.replace("/*__DATA__*/", data).replace("/*__METHODS__*/", meth).replace("/*__APP__*/", app)
open(os.path.join(H, "atlas.html"), "w").write(out)
print(len(out), "bytes")

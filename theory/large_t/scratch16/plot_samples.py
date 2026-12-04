"""Plot the chain-block crossing estimates and their concentration."""
from pathlib import Path
import subprocess
import tempfile
import numpy as np

base = Path(__file__).resolve().parent
panels = [[], []]
for width, color in zip(("2.309", "6.0", "12.0"), ("blue!70!black", "orange!85!black", "violet")):
    with np.load(base / f"run{width}.npz") as data:
        ds, logs, blocks = data["ds"], data["logs"], data["blocks"]
    means = blocks.mean(0)
    crossings = []
    for row in means:
        fs = row[1:] / row[0]
        ids = np.flatnonzero(fs >= 0.5)
        if not len(ids) or ids[0] == 0:
            crossings.append(np.nan)
            continue
        j = ids[0]
        crossings.append(logs[j-1] + (0.5-fs[j-1])*(logs[j]-logs[j-1])/(fs[j]-fs[j-1]))
    s = blocks[:, :, 0]
    for i, ys in enumerate((crossings, s.max(0)/s.sum(0))):
        points = " ".join(f"({d},{y:.8f})" for d, y in zip(ds, ys) if np.isfinite(y))
        panels[i].append(r"\addplot+[thick,mark=*,color=" + color + "] coordinates {" + points + "};")
        if i == 0:
            panels[i].append(r"\addlegendentry{$\sigma/J=" + width + "$}")
header = r"""\documentclass[tikz,border=4pt]{standalone}
\usepackage{pgfplots}
\usepgfplotslibrary{groupplots}
\pgfplotsset{compat=1.18}
\begin{document}
\begin{tikzpicture}
\begin{groupplot}[group style={group size=2 by 1,horizontal sep=1.9cm},width=8.5cm,height=6cm,
xlabel={Distance (sites)},xmin=2,xmax=33,xtick={3,8,16,24,32},ymajorgrids=true,
grid style={gray!20},axis lines=left,legend style={draw=none,font=\small},legend pos=north west]
\nextgroupplot[ylabel={Sampled $\log(JT_{1/2})$},ymin=0,ymax=9]
"""
middle = r"\nextgroupplot[ylabel={Largest chain's plateau share},ymin=0,ymax=1]"
footer = r"\end{groupplot}\end{tikzpicture}\end{document}"
with tempfile.TemporaryDirectory() as work:
    Path(work, "figure.tex").write_text("\n".join([header, *panels[0], middle, *panels[1], footer]))
    subprocess.run(["pdflatex", "-halt-on-error", "-interaction=batchmode", "figure.tex"], cwd=work, check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "160", "-singlefile", "figure.pdf", str(base/"sampled_crossings")], cwd=work, check=True)

"""Generate the signed Abel response figure with PGFPlots."""
from pathlib import Path
from subprocess import run, PIPE
from tempfile import TemporaryDirectory
import numpy as np
root=Path(__file__).resolve().parent
head=r'''\documentclass[tikz,border=4pt]{standalone}
\usepackage{pgfplots}
\usepgfplotslibrary{fillbetween}
\pgfplotsset{compat=1.18}
\definecolor{sea}{HTML}{007669}\definecolor{ocean}{HTML}{4063A1}\definecolor{rust}{HTML}{A24E27}
\begin{document}\sffamily\begin{tikzpicture}\begin{axis}[
width=15cm,height=7.6cm,axis lines*=left,xmin=-2,xmax=22,ymin=0,ymax=1.02,
xtick={0,4,...,20},ytick={0,.25,.5,.75,1},
xlabel={Log observation time, $\ln(JT)$},ylabel={Fraction of axial plateau},
title={Population buildup on a width-three strip at $J/\sigma=1/21$},
legend style={draw=none,legend pos=south east},legend cell align=left]
\addplot[dotted,gray,forget plot] coordinates {(-2,.5)(22,.5)};
'''
with TemporaryDirectory(dir=root) as td:
    dest=Path(td)
    parts=[head]
    for d,color in [(4,'sea'),(8,'ocean'),(12,'rust')]:
        a=np.load(root/f's21_d{d}_w3.npz')
        t,b=a['grid'],a['blocks']
        total=b.sum(axis=0)
        curve=total[3:]/total[0]
        se=(b[:,3:]-b[:,0,None]*curve).std(axis=0,ddof=1)*np.sqrt(len(b))/total[0]
        sel=(t>=-2.1)&(t<=22.1)
        np.savetxt(dest/f'd{d}.dat',np.stack([t,curve,curve-se,curve+se],axis=1)[sel],fmt='%.6f')
        for col,name in [(2,'lo'),(3,'hi')]:
            parts.append(fr'\addplot[name path={name}{d},draw=none,forget plot] table[x index=0,y index={col}] {{d{d}.dat}};')
        parts.append(fr'\addplot[{color}!13,forget plot] fill between[of=lo{d} and hi{d}];')
        parts.append(fr'\addplot[thick,{color}] table[x index=0,y index=1] {{d{d}.dat}};\addlegendentry{{$d={d}$}}')
    parts.append(r'\end{axis}\end{tikzpicture}\end{document}')
    (dest/'plot.tex').write_text('\n'.join(parts))
    result=run(['pdflatex','-interaction=nonstopmode','-halt-on-error','plot.tex'],cwd=dest,stdout=PIPE,timeout=60)
    if result.returncode:
        raise RuntimeError(result.stdout.decode()[-1500:])
    run(['pdftoppm','-singlefile','-r','170','-png','plot.pdf',str(root/'strip_response')],cwd=dest,check=True,timeout=30)

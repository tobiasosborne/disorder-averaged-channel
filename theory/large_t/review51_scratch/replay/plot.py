"""Generate the paired field comparison from raw CSV files using PGFPlots."""
import csv, subprocess, tempfile
from pathlib import Path
src=[]
for tag,rate,offset in [('03','.3',0),('01','.1',7.9)]:
    rows={}
    with open('rate'+tag+'.csv') as f:
        for r in csv.DictReader(f):rows[r['seed']]=r
    with open('patch11-'+rate+'.csv') as f:sm=list(csv.DictReader(f))
    x=[int(r['seed'])-510000 for r in sm]
    interval=[];patch=[]
    for j,r in zip(x,sm):
        row=rows[r['seed']]
        lo,hi=float(row['low']),float(row['high'])
        interval.append('(%d,%.8f) +- (0,%.8f)'%(j,500*(lo+hi),500*(hi-lo)))
        patch.append('(%d,%.8f)'%(j,1000*float(r['open'])))
    common=r'width=7.1cm,height=5.1cm,scale only axis,xlabel={Disorder seed minus 510000},xmin=-0.5,xmax='+str(max(x)+.5)
    ylab=r',ylabel={Escape probability ($\times 10^{-3}$)}' if offset==0 else ''
    src.append(r'\begin{scope}[xshift='+str(offset)+r'cm]\begin{axis}['+common+ylab+r',ymin=0,title={$\lambda/J=0'+rate+r'$},xtick={'+','.join(map(str,x))+r'},grid=major,grid style={gray!18},axis line style={gray},tick align=outside,legend style={draw=none,font=\footnotesize,at={(0.5,-0.25)},anchor=north},legend columns=2]')
    src.append(r'\addplot+[only marks,mark=*,mark size=1pt,color=teal!80!black,error bars/.cd,y dir=both,y explicit,error bar style={line width=1.2pt}] coordinates {'+' '.join(interval)+'};')
    if offset==0:src.append(r'\addlegendentry{All-continuations interval}')
    src.append(r'\addplot+[only marks,mark=triangle*,mark size=2pt,color=orange!80!black] coordinates {'+' '.join(patch)+'};')
    if offset==0:src.append(r'\addlegendentry{Open $B_{11}$}')
    src.append(r'\end{axis}\end{scope}')
tex=r'\documentclass[border=4pt]{standalone}\usepackage{pgfplots}\pgfplotsset{compat=1.18}\begin{document}\begin{tikzpicture}[font=\sffamily\small]'+'\n'.join(src)+r'\end{tikzpicture}\end{document}'
with tempfile.TemporaryDirectory(dir='.') as tmp:
    path=Path(tmp)/'paired.tex';path.write_text(tex)
    subprocess.run(['pdflatex','-halt-on-error','-interaction=batchmode','paired.tex'],cwd=tmp,check=True,stdout=subprocess.DEVNULL)
    subprocess.run(['pdftoppm','-png','-r','150','-singlefile',str(Path(tmp)/'paired.pdf'),'paired'],check=True)

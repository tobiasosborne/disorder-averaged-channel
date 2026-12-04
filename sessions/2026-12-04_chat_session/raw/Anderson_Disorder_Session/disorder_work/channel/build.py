from pathlib import Path
import re, subprocess, os, sys
w=Path(__file__).resolve().parent
out=w.parents[1]/'output'
k='Anderson_Channel_2D_3D'
short='The averaged Anderson density-matrix channel'
main=(w.parent/(k+'.md')).read_text()
assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',main)
main=main.replace('All four formulas apply in infinite volume', 'Theorem F expresses all disorder dependence through the one-site Stieltjes transform in a two-frequency quadrature. Theorem E replaces the quadrature by a sequence with one special-function value per cutoff. Theorem K gives a completely positive truncation, and Theorem C gives a block continued fraction for the Laplace transform. All four initial formulas apply in infinite volume')
if main.startswith('# '): main=main.split('\n',1)[1]
support=(w/'Positive_Channel.md').read_text()+'\n\n'+(w/'Continued_Fraction.md').read_text()
support=(w.parent/'Anderson_Channel_Faddeeva.md').read_text()+'\n\n'+(w.parent/'Anderson_Channel_Single_erfcx.md').read_text()+'\n\n'+support
main=main.rstrip()+'\n\n'+r'\newpage'+'\n\n'+support
main+=r'''

**Finite-system check.** As a check on the off-diagonal signs and the two uses of the same disorder field, take the open four-site square in the order $(0,0),(0,1),(1,0),(1,1)$, with $J=0.73$, $W=0.90$, and $t=0.61$. For input $|0\rangle\langle3|$, ten-node Gaussian quadrature per site gives output matrix element $(1,3)$ equal to $0.239611757594059\,i$ up to rounding. Direct exponentiation of the Hermite generator truncated at total degree nine gives $0.239611757594058\,i$. Across all sixteen matrix elements for this input the largest discrepancy was $9.0\times10^{-15}$. This checks the finite square only; the infinite-lattice claims follow from the estimates above.
'''
main=main.replace('**Finite-system check.**','**Finite-system check.**')
main=main.replace('is the product over coordinates of $i^{x_', 'is the product over coordinates of the factors\n$$\ni^{x_').replace('J_{y_\\nu-v_\\nu}(2Jt)$. At', 'J_{y_\\nu-v_\\nu}(2Jt).\n$$\nAt')
main=main.replace('At distinct nodes it equals $', 'At distinct nodes it equals\n$$\n').replace('\\lambda_h)$. Formula (7)', '\\lambda_h).\n$$\nFormula (7)')
main=re.sub(r'\\(mathbb|mathbf|mathcal|mathfrak|mathsf|mathrm) +([A-Za-z0-9])',r'\\\1{\2}',main)
main=re.sub(r'\\(mathbf|mathbb)([0-9])',r'\\\1{\2}',main)
main=re.sub(r'([_^])(\\(?:mathbb|mathbf|mathcal|mathsf|mathrm)\{[^{}]+\})',r'\1{\2}',main)
main=re.sub(r'〈(\d+)〉(\d+[a-z]?)',r'$\\langle\1\\rangle \2$',main)
(w/(k+'_full.md')).write_text(main)
(w/'header.tex').write_text(r'\newcommand{\shorttitle}{'+short+'}\n'+(w.parent/'typeset'/'preamble.tex').read_text())
env={**os.environ,'TEXMF':'{/usr/share/texmf,/usr/share/texlive/texmf-dist}','TEXFORMATS':f'.:{w.parent}/typeset/texcache:'}
args=['pandoc','-f','markdown+tex_math_single_backslash+raw_tex','--to','latex','--standalone','-V','mainfont=Latin Modern Roman','-V','mathfont=Latin Modern Math','-V','papersize=a4','-V','geometry:top=25mm,bottom=25mm,left=22mm,right=22mm','-V','fontsize=11pt','--metadata','title=The averaged Anderson channel on the square and cubic lattices','--metadata','date=4 December 2026','-H','header.tex','-o',k+'.tex',k+'_full.md']
subprocess.run(args,cwd=w,check=True)
for i in range(2):
    with open(w/(k+'.outlog'),'w') as f:
        proc=subprocess.run(['xelatex','-halt-on-error','-interaction=nonstopmode',k+'.tex'],cwd=w,env=env,stdout=f,stderr=subprocess.STDOUT)
    if proc.returncode:
        print((w/(k+'.outlog')).read_text()[-1600:])
        sys.exit(1)
print(k+' typeset')

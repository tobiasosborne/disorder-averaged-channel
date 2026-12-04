import os,re,sys,subprocess
from pathlib import Path
w=Path(__file__).resolve().parent
root=w.parent
k=sys.argv[1]
src=(root/(k+'.md')).read_text()
assert not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]",src)
title,src=src.split('\n',1)
title=title.lstrip('# ')
if k=='Interacting_Chain':
    title='Local memory in the random-field XXZ chain'
short={'Interacting_Chain':'Local spin memory in the random-field chain','Anderson_Model':'The Gaussian Anderson model in real time'}[k]
# The two manuscripts can each be read independently.
end=(w/'Polynomial_Window.md').read_text()
if (w/'Dressed_Window.md').is_file():
    end+='\n\n'+(w/'Dressed_Window.md').read_text()
    end=end.replace('A derivative of the analysis that retains coherent phase cancellations or treats larger resonant clusters exactly would be needed to decide what happens at longer times.', 'The dressed-observable estimate below gives a longer window.')

if k=='Interacting_Chain':
    end+='\n'+(w/'Variance_Crossover.md').read_text()
    position=src.index('## Sources and scope')
    src=src[:position]+'''## Comparison with previous work

Haldar, Scoquart, Alet and Laflorencie used two- and three-site resonances to explain peaks of the local autocorrelation in the random-field XXZ chain, including the bulk Heisenberg value $5/8$. Here the time-averaged isolated-bond value at $u=0$, $v=1$ is also $5/8$, by Lemma 4. The present expansion gives integrated resonance weights and fluctuation coefficients at specified times, with a chain-size-independent error. Peak positions alone leave these weights undetermined. [Haldar et al., Phys. Rev. B 114, 024208 (2026)](https://doi.org/10.1103/q3r8-6vyt).

Earlier work describes rare-pair corrections to remanent magnetization and independent resonant dimers after a quench. Multiple-resonance approaches model the much longer-time evolution. An exact disorder-averaged influence matrix has also been constructed for disordered Floquet spin chains. The estimates here concern the specified continuous-time Hamiltonian and do not assume the stability of localized eigenstates. [Ros and Müller (2017)](https://doi.org/10.1103/PhysRevLett.118.237202), [Benini et al. (2020 preprint)](https://arxiv.org/abs/2008.12719), [Long et al. (2023)](https://doi.org/10.1103/PhysRevLett.131.106301), [Sonner, Lerose and Abanin (2020 preprint)](https://arxiv.org/abs/2012.00777).

Rigorous quasi-locality and slow-relaxation results control other observables or other sectors, in some cases for substantially longer times. The observable-specific distribution coefficients here address a different question. [De Roeck et al. (2023)](https://arxiv.org/abs/2308.08462), [Elgart and Klein (2026 preprint)](https://arxiv.org/abs/2602.01441).

'''+src[position:]
# Convert display markup and make mathematical alphabets robust with unicode-math.
end=end.replace('# A nearly inverse-disorder time window from a dressed local spin', '## Extending the time window by dressing the local spin')
end=end.replace('Use the dimensionless interacting-chain notation of the local-memory theorem.', 'In this section energies are in hopping units. Write $d_x=h_x/|J|$, $v=V/(2|J|)$ and use $Y$, $p$, $f$ as in Theorem P. In the chain $g=f$, and $I_k$ denotes the integral of $g^k$. For the bounded-degree Anderson graph see the corollary below.')
end=end.replace('including its', 'including its')
if k=='Interacting_Chain':
    end+='\n\n'+(w/'Typical_XXZ.md').read_text()
    end=end.replace('the disorder variance of the instantaneous', 'the disorder variance of the instantaneous')
    end=end.replace(r'Assume the error in (P2) is $o(\varepsilon)$, for example $\tau\le\varepsilon^{-\alpha}$ for a fixed $\alpha<1/2$.',r'Assume $\varepsilon(1+\tau)[1+\log(1/\varepsilon)]\to0$, allowing $\tau\le\varepsilon^{-\alpha}$ for each fixed $\alpha<1$. The dressed-observable proof is uniform on bounded sets of $v$.')
    src=src.replace('the bulk time-averaged isolated-bond value','the bulk time-averaged isolated-bond autocorrelation').replace('the time-averaged isolated-bond value','the time-averaged isolated-bond autocorrelation')
else:
    src=src.replace('Sources and comparisons are in Section 9.', 'Theorem 4 gives the rare-event moments, Theorem 5A gives the typical law, and Theorem 6 resolves the spatial dependence. Section 9 compares these results with the literature. The appendix proves the longer time window for the root return-loss moments.')
end=end.replace(r'\tag{1}',r'\tag{D1}').replace('Average (1) on the far event.', 'Average (D1) on the far event.').replace('in (1) capped','in (D1) capped').replace('term in (1),','term in (D1),').replace('term of (1) squared','term of (D1) squared')
if k=='Anderson_Model' and (w/'Finite_Volume_Anderson.md').is_file():
    add=(w/'Finite_Volume_Anderson.md').read_text()
    i=src.index('## 6. Probability')
    src=src[:i]+add+'\n\n'+src[i:]
    src=src.replace('or the infinite-time return-loss coefficient at fixed disorder','or a thermodynamic infinite-time return-loss coefficient')
    src=src.replace('All estimates on $G$ below have constants independent of volume.','Estimates on general graphs are uniform in volume except for the explicitly fixed-volume Cesàro result.')
src=src.strip()+'\n\n'+r'\newpage'+'\n\n'+end.replace('# A polynomial time window','## Appendix. A polynomial time window',1).replace('## Theorem P.','### Theorem P.').replace('## Resolving an arbitrarily weak interaction','### Resolving an arbitrarily weak interaction')
src=re.sub(r'\\(mathbb|mathbf|mathcal|mathfrak|mathsf|mathrm) +([A-Za-z0-9])',r'\\\1{\2}',src)
src=re.sub(r'\\(mathbf|mathbb)([0-9])',r'\\\1{\2}',src)
src=re.sub(r'([_^])(\\(?:mathbb|mathbf|mathcal|mathsf|mathrm)\{[^{}]+\})',r'\1{\2}',src)
src=re.sub(r'〈(\d+)〉(\d+[a-z]?)',r'$\\langle\1\\rangle \2$',src)
# Reuse HTML-capable math delimiters when source contains wide displays.
(w/(k+'_full.md')).write_text(src)
head=w/(k+'_preamble.tex')
head.write_text(r'\newcommand{\shorttitle}{'+short+'}\n'+(w/'preamble.tex').read_text())
env={**os.environ,'TEXMF':'{/usr/share/texmf,/usr/share/texlive/texmf-dist}','TEXFORMATS':f'.:{w}/texcache:'}
args=['pandoc','-f','markdown+tex_math_single_backslash+raw_tex','--to','latex','--standalone','-V','mainfont=Latin Modern Roman','-V','mathfont=Latin Modern Math','-V','papersize=a4','-V','geometry:top=25mm,bottom=25mm,left=22mm,right=22mm','-V','fontsize=11pt','--metadata','title='+title,'--metadata','date=3 December 2026','-H',head.name,'-o',k+'.tex',k+'_full.md']
subprocess.run(args,cwd=w,check=True)
tex=w/(k+'.tex')
tt=tex.read_text().replace(r'\setlength{\emergencystretch}{3em}',r'\setlength{\emergencystretch}{3em}')
tex.write_text(tt)
for i in range(2):
    with open(w/(k+'.outlog'),'w') as f:
        proc=subprocess.run(['xelatex','-halt-on-error','-interaction=nonstopmode',k+'.tex'],cwd=w,env=env,stdout=f,stderr=subprocess.STDOUT)
    if proc.returncode:
        print((w/(k+'.outlog')).read_text()[-1600:])
        sys.exit(1)
print(k+' typeset')

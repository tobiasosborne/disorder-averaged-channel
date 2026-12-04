"""Replot the recorded 2D reference data. Run with bench/.venv/bin/python."""
from pathlib import Path
import os
import re
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
with TemporaryDirectory(dir=here) as cache:
    os.environ['MPLCONFIGDIR'] = cache
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    fig, (left,right) = plt.subplots(1,2,figsize=(10.5,4.0),layout='constrained')
    def space_numbers(s):
        return np.fromstring(s.replace('\n',' '),sep=' ')
    pattern=r'(\d+) (\d+) \[(.*?)\] then diagonal\nmean \[(.*?)\] se \[(.*?)\]'
    series=re.findall(pattern,(here/'reference.out').read_text(),re.S)
    for (side,n,times,means,errors),color in zip(series,['#8d5508','#00796b','#333c99']):
        t,m,e=map(space_numbers,(times,means,errors))
        left.errorbar(t,m[:-1],e[:-1],fmt='o-',ms=4,color=color,label=f'{side} × {side}')
        left.axhline(m[-1],linestyle=':',color=color,alpha=.7)
    left.set(xscale='log',xlabel='Time  $Jt$',ylabel='Square escape probability',
             title=r'Fixed $R=10$, open squares')
    left.legend(frameon=False,loc='upper left')
    source=(here/'tail.out').read_text()+(here/'extended.out').read_text()
    points=[]
    for line in source.splitlines():
        if line.startswith('m delta sigma samples yhalf buffer ratio se:'):
            m,d,s,n,y,b,v,e=map(float,line.partition(':')[2].split())
            if d==.4 and s==2.309 and b==10:points.append((1/m,v,e))
    x,y,e=np.array(points).T
    right.errorbar(x,y,e,fmt='o',ms=5,color='#333c99',label='Tilted propagation')
    right.axhline(.03940703,color='#00796b',label='Bridge prediction')
    right.axhline(np.exp(-(2+2.309**2)*.4),color='#8d5508',ls='--',label='Without transverse variance')
    right.set(xlabel=r'Inverse distance  $1/(R+1)$',ylabel='Normalized one-sided escape',
              title=r'Growing square, $t^2/(R+1)=0.4$')
    right.legend(frameon=False,loc='upper left')
    for ax in [left,right]:
        ax.spines[['right','top']].set_visible(False)
    fig.savefig(here.parent/'square_checks.png',dpi=180)

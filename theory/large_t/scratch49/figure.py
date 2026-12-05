from common import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import csv
rows=list(csv.DictReader((D/'radial_comparisons.csv').open()))
x=np.concatenate([np.load(D/f'fulltime{i}.npy') for i in range(4)])
ts=np.array([1,2,3,4,5,6,7,8,10,12,16])
fig,axs=plt.subplots(1,3,figsize=(12,3.8),layout='constrained')
for j,(ax,ir,key) in enumerate([(axs[0],1,'estimate'),(axs[1],0,'P1')]):
    ax.errorbar(ts,x.mean(0)[ir],yerr=x.std(0,ddof=1)[ir]/64,color='black',marker='o',ms=3,label='Independent ED ± SE')
    for s,col in [('C','#287ba0'),('F','#be632c')]:
        rr=[v for v in rows if v['scheme']==s and int(v['cap'])==16]
        rr.sort(key=lambda i:float(i['t']))
        ax.plot([float(i['t']) for i in rr],[float(i[key]) for i in rr],'o--',color=col,ms=3,label=f'PEPS {s}, angular cap 16')
    ax.set_xlabel('Time $Jt$');ax.set_ylabel('Escape probability');ax.set_title('$R=10$' if ir==1 else '$R=1$')
    ax.grid(alpha=.22)
axs[0].legend(fontsize=7);ax=axs[2]
import json
a=next(v for v in map(json.loads,(D/'angular_C_16_0.25.jsonl').open()) if v['t']==8 and v['cap']==16)
b=next(v for v in map(json.loads,(D/'stable_F_20_0.25.jsonl').open()) if v['t']==8 and v['cap']==16)
for r,c,lbl in [(a,'#287ba0','C'),(b,'#be632c','F')]:
    for k,sty,name in [('D','-','D'),('chi10','--',r'$\chi$')]:
        u=r[k]+[1]*(19-len(r[k]))
        ax.step(np.arange(len(u)),u,where='post',linestyle=sty,color=c,label=f'{lbl} {name}')
ax.set(xlabel='Diamond shell $r$',ylabel='Maximum bond dimension',title='Measured profiles at $Jt=8$');ax.grid(alpha=.22);ax.legend(fontsize=7)
fig.savefig(D/'radial.png',dpi=180);fig.savefig(D/'radial.pdf')

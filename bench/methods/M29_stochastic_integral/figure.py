"""Hard-cell point values and residuals of exact-endpoint integration."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,pandas as pd
from aggregate import hard
def main():
    df=pd.read_csv('results.csv');df=df[(df.t==64)&(df.dist=='uniform')].set_index(['variant','W','R'])
    ref=pd.read_csv('../../reference/reference.csv')
    ref=ref[ref.t==64].set_index(['W','R'])
    y=np.arange(len(hard))[::-1]
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4.4),gridspec_kw={'width_ratios':[1.45,1]})
    for v,label,m,c in [('leading','Leading','o','#a6611a'),('pairs1','One pair','^','#d8a654'),('pairs2-resolvent','Two pairs','s','#6b4093')]:
        a.scatter([df.loc[(v,w,r),'P_esc'] for w,r in hard],y,label=label,marker=m,color=c,s=46,zorder=3)
    target=np.array([ref.loc[(w,r),'P_esc'] for w,r in hard])
    a.scatter(target,y,marker='|',s=270,c='#181818',linewidth=2,label='Reference',zorder=4)
    for v,label,s,c,dy in [('static-endpoint-MLMC','Multilevel iid','o','#057174',.10),('static-endpoint-fixed-cubature','Fixed cubature','D','#4867a4',-.10)]:
        diff=np.array([df.loc[(v,w,r),'P_esc'] for w,r in hard])-target
        b.scatter(diff,y+dy,marker=s,c=c,s=40,label=label,zorder=3)
    b.axvspan(-.01,.01,color='#ecf3eb');b.axvline(0,color='#737373',lw=.8)
    for ax in [a,b]:
        ax.set_ylim(-.5,len(hard)-.5);ax.set_yticks(y);ax.grid(axis='y',color='#d9d9d9',linewidth=.65);ax.set_axisbelow(True)
        ax.spines[['top','right','left']].set_visible(False);ax.tick_params(axis='y',length=0)
        ax.legend(loc='upper center',bbox_to_anchor=(.5,-.2),ncol=2,frameon=False,fontsize=9)
    a.set_yticklabels([f'W = {w}, R = {r}' for w,r in hard]);b.set_yticklabels([])
    a.set_xlim(-.025,1.04);a.set_xlabel('Escape probability');b.set_xlabel('Estimate minus production reference')
    b.set_xlim(-max(.018,abs(b.get_xlim()[0])),max(.018,b.get_xlim()[1]))
    a.set_title('Finite-time bridge truncations',loc='left',fontsize=12)
    b.set_title('Exact static endpoint',loc='left',fontsize=12)
    fig.subplots_adjust(left=.16,right=.98,bottom=.28,top=.9,wspace=.12)
    fig.savefig('hard-cells.png',dpi=180);plt.close(fig)
if __name__=='__main__':main()

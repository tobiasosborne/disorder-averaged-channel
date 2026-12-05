"""Render REPORT54's finite, sample and field tables from the raw CSVs."""
from collections import defaultdict
import csv
from fractions import Fraction
from decimal import Decimal
from finite import GRID

def table(head, rows):
    print('| '+' | '.join(head)+' |')
    print('| '+' | '.join('---' for _ in head)+' |')
    for row in rows:
        print('| '+' | '.join(row)+' |')
    print()

def fint():
    d=defaultdict(dict)
    for row in csv.DictReader(open('finite.csv')):
        q=row['q_in_pi_over_16']
        conv=lambda k: f"{Decimal(row[k])/100000:.5f}"
        d[Fraction(row['z'])][q]=tuple(map(conv,('low_1e5','high_1e5','width_1e5')))
    for kind in (0,1,2):
        tags=[f'{i}:{j}' for i,j in GRID[kind*5:(kind+1)*5]] if kind<2 else ['ret','C']
        heads=['Jt']+([f'{i}π/16' for i in [1,2,4,8,16]] if kind<2 else ['Return','Collision'])
        print(['**Axis.**','**Diagonal (last column is the imbalance).**',
               '**Return and collision.**'][kind]+'\n')
        rows=[]
        for t,values in d.items():
            vals=['['+','.join(values[q][:2])+']' for q in tags]
            rows.append([f'{float(t):g}']+vals)
        table(heads,rows)
    ts=[Fraction('0.5'),Fraction('1'),Fraction('4.7')]
    tags=[f'{i}:{j}' for i,j in GRID]+['ret','C']
    table(['Quantity', 'Width at 0.5','Width at 1','Width at 4.7'],
          [[q]+[d[t][q][2] for t in ts] for q in tags])

def samples():
    d=[]
    for line in open('stats.out'):
        key,*data=line.split()
        if key.endswith('.csv'):
            d.append({})
        else:
            d[-1][key]=[float(x) for x in data]
    heads=[r'\(q/(\pi/16)\) or observable','1','0.3','0.1','0.03']
    for keys in [['ret']+[f'{i}:{j}' for i,j in GRID]+['C(Abel)','Abel(C)'],
                 [f'pi/{k}-{j}' for k in (128,64,32) for j in (1,2)]]:
        rows=[]
        for q in keys:
            label=q.replace(':',',')
            if ':' in q:
                label=f'({label})'
            vals=[x[q] for x in d]
            rows.append([label]+[f'{a:.3f} ({sa:.3f}) / {b:.3f} ({sb:.3f})'
                                 for a,sa,b,sb,*other in vals])
        table(heads,rows)

def fields():
    g=defaultdict(dict)
    for row in csv.DictReader(open('fields_final.csv')):
        key=(row['seed'],row['rate'],row['L'])
        g[key][row['observable']]=row
    names=['ret','16:16','C','Abel(C)']
    for obs in (names,[f'{i}:{j}' for i,j in GRID if (i,j)!=(16,16)]):
        rows=[]
        for (seed,rate,r), data in g.items():
            vals=[]
            for q in obs:
                row=data[q]
                f=lambda k:row[k]
                vals.append(f'[{f("low")},{f("high")}]')
            rows.append([seed,rate,r]+vals)
        table(['Seed','Rate','Radius']+[x.replace(':',',') for x in obs],rows)

if __name__=='__main__':
    import sys
    {'finite':fint,'samples':samples,'fields':fields}[sys.argv[1]]()

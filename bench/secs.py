import re,sys
m=sys.argv[1]; keys=sys.argv[2].split(','); cap=int(sys.argv[3]) if len(sys.argv)>3 else 2600
t=open(f'methods/{m}/REPORT.md').read()
for s in re.split(r'\n(?=## )',t):
    h=s.split('\n',1)[0]
    if any(re.search(r'##\s*'+k+r'\b',h) for k in keys):
        print(s[:cap]); print('-----')

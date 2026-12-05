"""Cross-check full one-step closure against an independently enumerated explicit list."""
from pathlib import Path
import subprocess,os,sys
s=(Path(__file__).resolve().parent.parent/'scratch30/independent.py').read_text()
scope={}
exec(s[:s.index('keys=sorted')],scope)
P=scope['P'];edges=scope['edges']
full=P|{q for k in P for q,c in edges(k)}
keys=sorted({scope['canon'](k) for k in full})
Path('tiny_full.txt').write_text(''.join(' '.join(map(str,k))+'\n' for k in keys))
def run(binary,path):
    return subprocess.check_output([binary,path,'8','12','2','tiny.weights'],env={**os.environ,'R38_TINY':'1'})
assert run(sys.argv[1],'tiny.txt')==run(sys.argv[2],'tiny_full.txt')
print('PASS',len(keys),'active orbits; implicit closure and explicit list give identical integer output.')

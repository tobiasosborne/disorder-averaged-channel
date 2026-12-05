from analyze import *
ls=Path(sys.argv[1]).read_text().splitlines(); nn=(len(ls)-2)//3;gs=[get(p) for p in list(Path("../scratch14").glob("barrier_*.json"))+list(Path(".").glob("barrier_*.json"))]
for T in (4.4,4.44,4.45,4.5,4.6,4.75,5,6):
 best=1;c=0
 for i in range(nn):
  a=np.array([int(v)/2**48 for v in ls[3*i+1].split()[2:]]);b=np.array([int(v)/2**48 for v in ls[3*i+2].split()[2:]]);wg=[np.sqrt(g(T-i/32)) for t,g in gs if t>=T-i/32];r=2*(c+min(np.linalg.norm(w*a) for w in wg))**2
  if r<best:best=r;idx=i
  c+=min(np.linalg.norm(w*b) for w in wg)/32
 print(T,best,idx)

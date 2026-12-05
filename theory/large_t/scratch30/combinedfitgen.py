from pathlib import Path
s=Path("dynfit.py").read_text().replace("import sys,json,time","import sys,json,time\nfrom analyze import read")
s=s.replace("A=coo_matrix", """for j in range(n):append(G(N*degree,j),0)
cones.append(clarabel.NonnegativeConeT(n))
A=coo_matrix""")
s=s.replace("q[lam]=.700320*float(T)**2+12*.173787","""v,h=read(sys.argv[4]);idx=int(sys.argv[5]);s0=idx/h
weights=v['U'][idx]**2
q[N*degree*n:gsize]=weights+1.e-10
q[lam]=.700320*(s0+float(T))**2+12*.173787""").replace("mean=(lo*lo+lo*hi+hi*hi)/3","lo+=s0;hi+=s0;mean=(lo*lo+lo*hi+hi*hi)/3")
s=s.replace("f'dynamic_","f'dynamic_") # length + cell count makes names distinct
Path("combinedfit.py").write_text(s)

from pathlib import Path
s=Path("../scratch14/barrier_fit.py").read_text()
s=s.replace("rhs=[];cones=[]","rhs=[];cones=[];lam=dim;dim+=1")
s=s.replace("append(G(0,j),-(j==d))","append(G(0,j)+[(lam,j*j)],-(j==d))")
s=s.replace("cones.append(clarabel.ZeroConeT(n))","cones.append(clarabel.ZeroConeT(n));append([(lam,1.)],0);cones.append(clarabel.NonnegativeConeT(1))")
s=s.replace("opts=clarabel.","q[lam]=.700320*float(T)**2+12*.173787\nopts=clarabel.")
s=s.replace("raw[0]=[0]*d+[scale]","mult=max(0,round(scale*sol.x[lam]));raw[0]=[(scale if j==d else 0)-mult*j*j for j in range(n)]")
s=s.replace("f'barrier_","f'current_")
Path("currentfit.py").write_text(s)

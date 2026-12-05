from pathlib import Path
s=Path("currentfit.py").read_text().replace("dim+=1","dim+=N+1")
s=s.replace("if j==0:return slope(k,l,0)","if j==0:return slope(k,l,0)")
s=s.replace("b=slope(k,l,j+1)+times(Y(k,l,j+1),-1)","b=slope(k,l,j+1)+[(lam+1+k,(j+1)**2)]+times(Y(k,l,j+1),-1)")
s=s.replace("append([(lam,1.)],0);cones.append(clarabel.NonnegativeConeT(1))","[append([(i,1.)],0) for i in range(lam,dim)];cones.append(clarabel.NonnegativeConeT(dim-lam))")
s=s.replace("opts=clarabel.", """for k in range(N):
 lo=float(T)*(1-(k+1)/N);hi=float(T)*(1-k/N);mean=(lo*lo+lo*hi+hi*hi)/3
 q[lam+1+k]=float(T)/N*min(2*mean,.700320*mean+12*.173787)
opts=clarabel.""")
s=s.replace("f'current_","f'dynamic_").replace("file.write_text(json.dumps(raw", "file.write_text(json.dumps([raw,[max(0,round(scale*v)) for v in sol.x[lam+1:]]]")
Path("dynfit.py").write_text(s)

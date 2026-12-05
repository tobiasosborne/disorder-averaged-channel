from common import *
import angular,stable
from radial import Net,dist,profiles
import json
def run(prof,levels,dt):
    net=Net(prof,levels,dt);prep=0.
    with (D/f'later_{prof}.jsonl').open('w') as f:
        for i in range(round(16/dt)):
            s=time.process_time();net.step(i%2);prep+=time.process_time()-s
            t=(i+1)*dt
            if t not in [8,10,12,16]:continue
            for chi in (8,16):
                for method in (['angular','stable'] if prof=='C' else ['stable']):
                    solver=stable.shell if method=='stable' else angular.shell
                    s=time.process_time();norm,c0=solver(net,-1,chi);v,c=solver(net,10,chi);a,c1=solver(net,1,chi)
                    dim=[max(len(x) for (p,q),x in net.lam.items() if min(dist(p),dist(q))==r) for r in range(profiles[prof][-1][0])]
                    row=dict(prof=prof,method=method,t=t,cap=chi,D=dim,chi=c0,chi1=c1,chi10=c,P1=a/norm,P10=v/norm,norm=norm*np.exp(2*net.logscale),prep=prep,read=time.process_time()-s)
                    f.write(json.dumps(row)+'\n');f.flush();print(t,method,chi,row['P10'],flush=True)
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]),float(sys.argv[3]))

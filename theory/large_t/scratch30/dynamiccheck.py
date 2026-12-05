from barrier import *
for p in sorted(Path(".").glob("dynamic_*.json")):
 g=Barrier(p);v=g.at(g.T)[0]+budget(g,g.T,g.T)
 print("T",g.T,"upper_units_1e-9",up(2*v*10**9))

from pathlib import Path
s=Path("grow.cpp").read_text()
a=s.index("struct Key"); b=s.index("struct Edge")
s=s[:a]+"""unordered_map<LL,int> invcache;
int invert(int p,int l){LL key=((LL)l<<16)+p;auto f=invcache.find(key);if(f!=invcache.end())return f->second;auto v=lamps[l];for(auto&q:v)q=point(X(p)-X(q),Y(p)-Y(q));sort(v.begin(),v.end());int m=intern(v);invcache[key]=m;invcache[((LL)m<<16)+p]=l;return m;}
struct Key{int p,l;};Key canon(int p,int l){int best=-1;for(int a=0;a<4;a++){int q=reflect(p,a);if(X(q)<0||Y(q)<0)continue;int m=mirror(l,a);m=min(m,invert(q,m));if(best<0||m<best)best=m;}return {point(abs(X(p)),abs(Y(p))),best};}
"""+s[b:]
s=s.replace("auto [p,l]=keys[i];auto v=lamps[l];int parity","auto [p,l0]=keys[i];vector<Edge> e;for(int l:{l0,invert(p,l0)}){auto v=lamps[l];int parity").replace("vector<Edge> e;for(int dp","s*=.5;for(int dp").replace("}nb[i]=e;","}}nb[i]=e;")
s=s.replace("if(reflect(p,a)==p&&mirror(l,a)==l)stab++;return 4/stab;", "if(reflect(p,a)==p){int m=mirror(l,a);stab+=(m==l)+(invert(p,m)==l);}return 8/stab;")
s=s.replace("exp(.91*min","exp(-1.3*s*h+.61*min")
Path("sym.cpp").write_text(s)
v=Path("verify.cpp").read_text().replace('"grow.cpp"','"sym.cpp"').replace("auto [p,l]=keys[i];auto v=lamps[l];int parity","auto [p,l0]=keys[i];for(int l:{l0,invert(p,l0)}){auto v=lamps[l];int parity").replace("int N=keys.size();","}int N=keys.size();").replace("subdivisions*C*o[j]","subdivisions*2*C*o[j]").replace("den=C*o[j]","den=2*C*o[j]")
Path("symverify.cpp").write_text(v)

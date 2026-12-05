"""The entire one-step exterior becomes active. Assemble CSR by two linear passes."""
from pathlib import Path
here=Path(__file__).resolve().parent
s=(here/'large.cpp').read_text()
s=s.replace('#include "../scratch30/grow.cpp"',(here.parent/'scratch30/grow.cpp').read_text().replace('nb.emplace_back();',''))
s=s.replace('struct Entry{LL coeff;int i;};','struct Entry{int i;int code;};')
a=s.index(' vector<vector<Entry>> rows(n)')
b=s.index(' vector<LL> u(n)',a)
s=s[:a]+''' // First build the complete one-step closure without adding further sources.
 auto visit=[&](int i,auto emit){
   auto [p,l]=keys[i];auto v=lamps[l];int s=(X(p)+Y(p)+int(v.size()))%2?1:-1;
   int size=orbit(i);
   for(int dp:{side,-side,1,-1})emit(state(p+dp,l),-s*size,0);
   auto hi=upper_bound(v.begin(),v.end(),p);int m=hi-lower_bound(v.begin(),v.end(),p);
   v.insert(hi,p);emit(state(p,intern(v)),s*size,m+1);
   if(m){v=lamps[l];v.erase(lower_bound(v.begin(),v.end(),p));emit(state(p,intern(v)),s*size,m);}
 };
 for(int i=0;i<n;++i)visit(i,[](int,int,int){});
 n=keys.size();if(n!=8341067 && n!=13681815 && !(getenv("R38_TINY") && n<5000))abort();
 // Fixed six slots per active key; the second pass packs by destination.
 vector<Entry> tmp(6LL*n,{-1,0});int mx=0;
 vector<LL> coeff(1024);
 for(int i=0;i<n;++i){
   int ix=6*i;
   visit(i,[&](int j,int signedSize,int m){
       if(abs(signedSize)>4||m<0||m>100)abort();
       int code=(signedSize+4)*101+m;
       if(!coeff[code])coeff[code]=signedSize*(m?floorroot(I(2309)*2309*C*C*m)/1000:C);
       tmp[ix++]={j,code};mx=max(mx,m);
   });
 }
 int N=keys.size();if(N>54000000||mx>100||subdivisions!=8||degree!=12)abort();
 vector<int> o(N),x(N),bits(N);
 for(int i=0;i<N;i++){o[i]=orbit(i);x[i]=min(X(keys[i].p),11);bits[i]=30+__builtin_ctz(o[i]);}
 ids.clear();ids.rehash(0);lids.clear();keys.clear();keys.shrink_to_fit();lamps.clear();lamps.shrink_to_fit();mirrors.clear();mirrors.shrink_to_fit();
 vector<int> offsets(N+1);
 for(auto e:tmp)if(e.i>=0)++offsets[e.i+1];
 for(int j=0;j<N;++j)offsets[j+1]+=offsets[j];
 vector<Entry> flat(offsets[N]);vector<int> head=offsets;
 for(int i=0;i<n;++i)for(int l=0;l<6;++l){auto e=tmp[6*i+l];if(e.i>=0)flat[head[e.i]++]={i,e.code};}
 tmp.clear();tmp.shrink_to_fit();head.clear();head.shrink_to_fit();
'''+s[b:]
s=s.replace('I(e.coeff)*v[e.i]','I(coeff[e.code])*v[e.i]')
(here/'closure.cpp').write_text(s)

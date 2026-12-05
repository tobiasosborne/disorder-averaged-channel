// Integer certificate generator. Import only combinatorial reflection/graph utilities.
#define main selection_main
// Deterministic subspace selection; all scores and time steps here are diagnostic.
#include <vector>
#include <map>
#include <unordered_map>
#include <array>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <string>
#include <iostream>
using namespace std;
using LL=long long;
constexpr int side=256;
int point(int x,int y){if(abs(x)>=120||abs(y)>=120)abort();return (x+128)*side+y+128;}
int X(int p){return p/side-128;} int Y(int p){return p%side-128;}
int reflect(int p,int a){return point(a&1?-X(p):X(p),a&2?-Y(p):Y(p));}
map<vector<int>,int> lids;
vector<vector<int>> lamps;
vector<array<int,4>> mirrors;
int intern(const vector<int>&l){auto[it,added]=lids.emplace(l,(int)lamps.size());if(added){lamps.push_back(l);mirrors.push_back({-1,-1,-1,-1});}return it->second;}
int mirror(int l,int a){if(!a)return l;int t=mirrors[l][a];if(t<0){auto v=lamps[l];for(auto&p:v)p=reflect(p,a);sort(v.begin(),v.end());t=intern(v);mirrors[l][a]=t;}return t;}
struct Key{int p,l;};Key canon(int p,int l){int best=-1;for(int a=0;a<4;a++){int q=reflect(p,a);if(X(q)<0||Y(q)<0)continue;int m=mirror(l,a);if(best<0||m<best)best=m;}return {point(abs(X(p)),abs(Y(p))),best};}
struct Edge{int dst;double val;};
vector<Key> keys;unordered_map<LL,int> ids;vector<vector<Edge>> nb;vector<int> active;vector<char> on;
int state(int p,int l){Key k=canon(p,l);auto[it,fresh]=ids.emplace(((LL)k.l<<16)+k.p,keys.size());if(fresh){keys.push_back(k);on.push_back(0);}return it->second;}
void expand(int i){if(on[i])return;on[i]=1;active.push_back(i);auto [p,l]=keys[i];auto v=lamps[l];int parity=(X(p)+Y(p)+v.size())%2;double s=parity?-1:1;
 vector<Edge> e;for(int dp:{side,-side,1,-1})e.push_back({state(p+dp,l),-s});
 auto hi=upper_bound(v.begin(),v.end(),p);int m=hi-lower_bound(v.begin(),v.end(),p);v.insert(hi,p);e.push_back({state(p,intern(v)),s*2.309*sqrt(1.+m)});
 if(m){v=lamps[l];v.erase(lower_bound(v.begin(),v.end(),p));e.push_back({state(p,intern(v)),s*2.309*sqrt(double(m))});}nb[i]=e;
}
// orbit weight for each representative
int orbit(int i){auto [p,l]=keys[i];int stab=0;for(int a=0;a<4;a++)if(reflect(p,a)==p&&mirror(l,a)==l)stab++;return 4/stab;}
int main(int argc,char**argv){int budget=stoi(argv[1]);double horizon=stod(argv[2]);int rounds=stoi(argv[3]);string out=argv[4];expand(state(point(0,0),intern({})));
 for(int it=0;it<rounds;it++){int n=keys.size();vector<int> orb(n);for(int i=0;i<n;i++)orb[i]=orbit(i);
 vector<double> u(n),v(n),k(n),total(n),score(n);u[0]=1;int steps=ceil(horizon*16);double h=horizon/steps;
 for(int s=0;s<steps;s++){v=u;for(int j=1;j<=6;j++){fill(k.begin(),k.end(),0);
 for(int i:active){double a=v[i]*orb[i];for(auto e:nb[i])k[e.dst]-=e.val*a;}
 for(int i=0;i<n;i++){k[i]*=h/(j*orb[i]);if(!on[i]){if(j==1)score[i]=max(score[i],abs(k[i])*sqrt(orb[i])*exp(.91*min(11,X(keys[i].p))));k[i]=0;}}
 for(int i:active)u[i]+=k[i];v.swap(k);}}
 vector<int> candidates;for(int i=0;i<n;i++)if(!on[i]&&score[i]>0)candidates.push_back(i);
 int take=min((int)candidates.size(),max(25,(int)(budget*pow(0.73,rounds-it-1)))) ;partial_sort(candidates.begin(),candidates.begin()+take,candidates.end(),[&](int a,int b){return score[a]>score[b];});for(int j=0;j<take;j++)expand(candidates[j]);
 cerr<<it<<" "<<active.size()<<" "<<keys.size()<<"\n";
 }
 ofstream f(out);for(int i:active){auto [p,l]=keys[i];f<<X(p)<<" "<<Y(p);for(int q:lamps[l])f<<" "<<q;f<<"\n";}
return 0;
}

#undef main
#include <sstream>
#include <omp.h>
using I=__int128_t;
constexpr LL S=1LL<<48, C=1LL<<30;
LL floorroot(I a){if(a<0||a>=(I(1)<<120))abort();LL l=0,h=1;while(I(h)*h<=a)h*=2;while(h-l>1){LL m=(l+h)/2;if(I(m)*m<=a)l=m;else h=m;}return l;}
LL ceilroot(I a){LL l=floorroot(a);return l+(I(l)*l!=a);}
struct Entry{int i;int code;};
int main(int argc,char**argv){
 if(argc!=6)return 1;
 int subdivisions=stoi(argv[2]),degree=stoi(argv[3]),steps=stoi(argv[4]);ifstream f(argv[1]);string line;intern({});
 while(getline(f,line)){istringstream row(line);int x,y,q;row>>x>>y;vector<int> l;while(row>>q)l.push_back(q);
 if(!is_sorted(l.begin(),l.end()))abort();int i=state(point(x,y),intern(l));if(on[i])abort();on[i]=1;active.push_back(i);}
 int n=active.size();if(keys[0].p!=point(0,0)||keys[0].l!=0||!n)abort();
 // Rebuild every coefficient by integer arithmetic from the Hermite identity.
 // First build the complete one-step closure without adding further sources.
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
 vector<LL> u(n),v(n),next(n),first(N-n),second(N-n);u[0]=S;
 auto norm12=[&](const vector<LL>&a){array<I,12> sq{};for(int i=0;i<n;i++)sq[x[i]]+=I(a[i])*a[i]*o[i];array<LL,12> r;for(int j=0;j<12;j++)r[j]=ceilroot(sq[j]);return r;};
 auto print=[&](const char*tag,int k,const array<LL,12>&a){cout<<tag<<" "<<k;for(auto val:a)cout<<" "<<val;cout<<"\n";};
 cout<<"GRAPH "<<n<<" "<<N<<" "<<mx<<" "<<S<<" "<<C<<" "<<subdivisions<<" "<<degree<<" "<<steps<<"\n";
 vector<LL> weight(12);ifstream wf(argv[5]);for(auto&v:weight)if(!(wf>>v))abort();
 for(int step=0;step<2*steps;step++){
 if(step==steps){for(int i=0;i<n;i++)u[i]=I(u[i])*weight[x[i]]/S;}
 print("U",step,norm12(u));v=u;array<LL,12> residual{};LL sum_norm=0,final_norm=0;
 for(int k=0;k<=degree;k++){I ss=0;for(int i=0;i<n;i++){if(v[i]>4*S||v[i]<-4*S)abort();ss+=I(v[i])*v[i]*o[i];}if(ss>I(16)*S*S)abort();LL norm=ceilroot(ss);sum_norm+=norm;final_norm=norm;
 array<I,12> b{};array<int,12> counts{};array<array<I,12>,3> bt{};array<array<int,12>,3> ct{};
 #pragma omp parallel for num_threads(3) schedule(static)
 for(int j=0;j<N;j++){auto& b=bt[omp_get_thread_num()];auto& counts=ct[omp_get_thread_num()];I value=0;for(int ii=offsets[j];ii<offsets[j+1];++ii){auto e=flat[ii];value+=I(coeff[e.code])*v[e.i];}
 LL cut=value<0?-LL((-value)>>bits[j]):LL(value>>bits[j]);
 if(j<n){next[j]=(step<steps?cut:-cut)/(LL(k+1)*subdivisions);}
 else {LL den=C*o[j];LL z=cut;
 if(k==0)first[j-n]=z;
 if(k==1)second[j-n]=z;
 if(k==2){I f=first[j-n],d=second[j-n],e=z;
 I A=6*f+3*d+2*e,B=3*(d+e);b[x[j]]+=(5*A*A+15*(d+e)*(d+e)+e*e)*o[j];counts[x[j]]+=o[j];}
 if(k>2){if(value<0)value=-value;LL m=(value+den-1)>>bits[j];b[x[j]]+=I(m)*m*o[j];}}}
 for(int th=0;th<3;th++)for(int j=0;j<12;j++){b[j]+=bt[th][j];counts[j]+=ct[th][j];}
 for(int j=0;j<12;j++){if(k==2){I den=180;residual[j]+=ceilroot((b[j]+den-1)/den)+3*ceilroot(counts[j]);}
 if(k>2)residual[j]+=ceilroot((b[j]+2*k)/(2*k+1));}if(k<degree){for(int i=0;i<n;i++)u[i]+=next[i];v.swap(next);}
 }
 if(sum_norm>4*S)abort();
 print("B",step,residual);cout<<"D "<<step<<" "<<sum_norm<<" "<<final_norm<<endl;
 }print("U",steps,norm12(u));
}

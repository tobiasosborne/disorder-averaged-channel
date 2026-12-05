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
unordered_map<LL,int> invcache;
int invert(int p,int l){LL key=((LL)l<<16)+p;auto f=invcache.find(key);if(f!=invcache.end())return f->second;auto v=lamps[l];for(auto&q:v)q=point(X(p)-X(q),Y(p)-Y(q));sort(v.begin(),v.end());int m=intern(v);invcache[key]=m;invcache[((LL)m<<16)+p]=l;return m;}
struct Key{int p,l;};Key canon(int p,int l){int best=-1;for(int a=0;a<4;a++){int q=reflect(p,a);if(X(q)<0||Y(q)<0)continue;int m=mirror(l,a);m=min(m,invert(q,m));if(best<0||m<best)best=m;}return {point(abs(X(p)),abs(Y(p))),best};}
struct Edge{int dst;double val;};
vector<Key> keys;unordered_map<LL,int> ids;vector<vector<Edge>> nb;vector<int> active;vector<char> on;
int state(int p,int l){Key k=canon(p,l);auto[it,fresh]=ids.emplace(((LL)k.l<<16)+k.p,keys.size());if(fresh){keys.push_back(k);nb.emplace_back();on.push_back(0);}return it->second;}
void expand(int i){if(on[i])return;on[i]=1;active.push_back(i);auto [p,l0]=keys[i];vector<Edge> e;for(int l:{l0,invert(p,l0)}){auto v=lamps[l];int parity=(X(p)+Y(p)+v.size())%2;double s=parity?-1:1;
 s*=.5;for(int dp:{side,-side,1,-1})e.push_back({state(p+dp,l),-s});
 auto hi=upper_bound(v.begin(),v.end(),p);int m=hi-lower_bound(v.begin(),v.end(),p);v.insert(hi,p);e.push_back({state(p,intern(v)),s*2.309*sqrt(1.+m)});
 if(m){v=lamps[l];v.erase(lower_bound(v.begin(),v.end(),p));e.push_back({state(p,intern(v)),s*2.309*sqrt(double(m))});}}nb[i]=e;
}
// orbit weight for each representative
int orbit(int i){auto [p,l]=keys[i];int stab=0;for(int a=0;a<4;a++)if(reflect(p,a)==p){int m=mirror(l,a);stab+=(m==l)+(invert(p,m)==l);}return 8/stab;}
int main(int argc,char**argv){int budget=stoi(argv[1]);double horizon=stod(argv[2]);int rounds=stoi(argv[3]);string out=argv[4];expand(state(point(0,0),intern({})));
 for(int it=0;it<rounds;it++){int n=keys.size();vector<int> orb(n);for(int i=0;i<n;i++)orb[i]=orbit(i);
 vector<double> u(n),v(n),k(n),total(n),score(n);u[0]=1;int steps=ceil(horizon*16);double h=horizon/steps;
 for(int s=0;s<steps;s++){v=u;for(int j=1;j<=6;j++){fill(k.begin(),k.end(),0);
 for(int i:active){double a=v[i]*orb[i];for(auto e:nb[i])k[e.dst]-=e.val*a;}
 for(int i=0;i<n;i++){k[i]*=h/(j*orb[i]);if(!on[i]){if(j==1)score[i]=max(score[i],abs(k[i])*sqrt(orb[i])*exp(-1.3*s*h+.61*min(11,X(keys[i].p))));k[i]=0;}}
 for(int i:active)u[i]+=k[i];v.swap(k);}}
 vector<int> candidates;for(int i=0;i<n;i++)if(!on[i]&&score[i]>0)candidates.push_back(i);
 int take=min((int)candidates.size(),max(25,(int)(budget*pow(0.73,rounds-it-1)))) ;partial_sort(candidates.begin(),candidates.begin()+take,candidates.end(),[&](int a,int b){return score[a]>score[b];});for(int j=0;j<take;j++)expand(candidates[j]);
 cerr<<it<<" "<<active.size()<<" "<<keys.size()<<"\n";
 }
 ofstream f(out);for(int i:active){auto [p,l]=keys[i];f<<X(p)<<" "<<Y(p);for(int q:lamps[l])f<<" "<<q;f<<"\n";}
}

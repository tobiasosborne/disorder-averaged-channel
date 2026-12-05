// Floating-point reference on a fixed archived orbit list, with its one-step exterior.
#define main archived_selection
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
#include <iomanip>
#include <sstream>

int main(int argc, char **argv) {
    if (argc != 6) return 1;
    const int steps = stoi(argv[1]);
    const int stride = stoi(argv[2]);
    const int degree = stoi(argv[3]);
    const string stem = argv[4];
    const int L = stoi(argv[5]);
    auto in_box=[&](int p){return max(abs(X(p)),abs(Y(p)))<=L;};
    intern({});
    string line;
    while (getline(cin,line)) {
        istringstream row(line);
        int x,y,q;
        if (!(row>>x>>y)) return 2;
        vector<int> v;
        while (row>>q) v.push_back(q);
        if (!in_box(point(x,y)) || !all_of(v.begin(),v.end(),in_box)) continue;
        int i=state(point(x,y),intern(v));
        if (i!=(int)active.size()) return 3;
        active.push_back(i);
    }
    const int n=active.size();
    struct Row { array<int,6> dest; double raise, lower; int count, hop; };
    vector<Row> rows(n);
    ids.reserve(4*n);

    if (n==0 || keys[0].p!=point(0,0) || keys[0].l!=0) return 4;
    for (int i=0;i<n;++i) {
        auto [p,l]=keys[i];
        auto v=lamps[l];
        const double s=(X(p)+Y(p)+int(v.size()))%2 ? 1 : -1;
        vector<Edge> edges;
        for (int dp:{side,-side,1,-1}) edges.push_back({state(p+dp,l),-s});
        auto hi=upper_bound(v.begin(),v.end(),p);
        int m=hi-lower_bound(v.begin(),v.end(),p);
        v.insert(hi,p);
        edges.push_back({state(p,intern(v)),s*2.309*sqrt(m+1.)});
        if (m) {
            v=lamps[l];
            v.erase(lower_bound(v.begin(),v.end(),p));
            edges.push_back({state(p,intern(v)),s*2.309*sqrt(double(m))});
        }
        auto &row=rows[i];
        row.count=edges.size();
        for (int j=0;j<row.count;++j) row.dest[j]=edges[j].dst;
        row.hop=edges[0].val;
        row.raise=edges[4].val;
        row.lower=row.count==6 ? edges[5].val : 0;
    }
    const int N=keys.size();
    vector<int> o(N);
    for (int i=0;i<N;++i) o[i]=orbit(i);
    ids.clear(); ids.rehash(0); lids.clear();
    vector<double> u(n,0),b(n),image(N);
    u[0]=1;
    double E=0;
    const double h=1./(2*stride);
    cout<<"z,active,exterior,escape,norm2,uniform_error,detector_error,omitted_snapshot_norm\n"<<setprecision(16);
    for (int step=0;step<=steps;++step) {
        const double z=h*step;
        if (step%stride==0 || step==steps) {
            double q2=0,n2=0,d2=0;
            const string base=stem+"_"+to_string(step);
            int shard=0;
            ofstream f(base+".txt");
            f<<setprecision(16);
            for (int i=0;i<n;++i) {
                auto [p,l]=keys[i];
                const double sq=o[i]*u[i]*u[i];
                n2+=sq;
                if (max(X(p),Y(p))>10) q2+=sq;
                if (abs(u[i]) < 1e-6) {
                    d2+=sq;
                    continue;
                }
                if (f.tellp()>=10000000) {
                    f.close();
                    f.open(base+".part"+to_string(++shard)+".txt");
                    f<<setprecision(16);
                }
                f<<u[i]<<" "<<X(p)<<" "<<Y(p);
                for (int q:lamps[l]) f<<" "<<q;
                f<<"\n";
            }
            cout<<z<<","<<n<<","<<N-n<<","<<q2<<","<<n2<<","<<E<<","<<2*sqrt(q2)*E+E*E<<","<<sqrt(d2)<<endl;
        }
        if (step==steps) break;
        b=u;
        for (int k=0;k<=degree;++k) {
            fill(image.begin(),image.end(),0.);
            for (int i=0;i<n;++i) {
                double amp=o[i]*b[i];
                const auto &row=rows[i];
                for (int j=0;j<row.count;++j)
                    image[row.dest[j]]+=(j<4 ? row.hop : (j==4 ? row.raise : row.lower))*amp;
            }
            const double scale=h/(k+1);
            double res=0;
            if (k==degree) {
                for (int i=0;i<n;++i) res+=image[i]*image[i]/o[i];
            }
            for (int i=n;i<N;++i) res+=image[i]*image[i]/o[i];
            E+=scale*sqrt(res);
            if (k<degree) {
                for (int i=0;i<n;++i) {
                    b[i]=scale*image[i]/o[i];
                    u[i]+=b[i];
                }
            }
        }
    }
}

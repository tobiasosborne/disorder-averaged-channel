// Walk suffixes of length k, first step east, subsequent relative turns 0,+1,-1.
// Index only legal words when multiplying the transfer matrix.
#include <vector>
#include <array>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
using U=uint64_t;
std::vector<std::array<int,3>> nexts;
std::vector<int> valid;
bool used[51][51];
const int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1},dt[3]={0,1,-1};
int K,base;
void build(int n,int code,int x,int y,int heading){
    if(n==K)valid.push_back(code);
    for(int t=0;t<3;++t){
        int dir=(heading+dt[t]+4)%4,xx=x+dx[dir],yy=y+dy[dir];
        if(used[xx][yy])continue;
        if(n==K){ nexts[code][t]=(3*code+t)%base; continue; }
        used[xx][yy]=true;
        build(n+1,3*code+t,xx,yy,dir);
        used[xx][yy]=false;
    }
}
int main(int argc,char**argv){
    K=argc>1?atoi(argv[1]):14;
    if(K<2||K>16)return 2;
    base=1;for(int n=1;n<K;++n)base*=3;
    nexts.resize(base,{-1,-1,-1});used[25][25]=used[26][25]=true;
    build(1,0,26,25,0);
    std::vector<U> v(base,1),w(base);
    // Trapped suffixes have zero successors. Use a strictly positive supersolution
    // v = sum_{j=0}^p M^j 1, iterate w=1+Mv.
    for(int n=1;n<=36;++n){
        U ub=0;
        for(int i:valid){
            U value=0;
            for(int j:nexts[i])if(j>=0)value+=v[j];
            w[i]=1+value;
            U up=(__uint128_t(1000000)*value+v[i]-1)/v[i];
            ub=std::max(ub,up);
        }
        v.swap(w);
        if(n%6==0)printf("k %d states %zu p %d upper %llu/1000000\n",K,valid.size(),n,(unsigned long long)ub);
    }
}

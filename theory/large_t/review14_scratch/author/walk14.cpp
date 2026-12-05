// Length-19 directed suffixes, modulo rotations. Codes are base-three relative turns.
// Exact positive vector iteration and componentwise upper bounds. One core.
#include <array>
#include <vector>
#include <cstdint>
#include <chrono>
#include <cstdio>
#include <algorithm>
#include <cassert>
using U=uint64_t;
constexpr int K=19;
constexpr int radix(){int r=1;for(int j=1;j<K;++j)r*=3;return r;}
constexpr int base=radix();
bool occupied[51][51]={};
int count=0;
std::vector<int> index_of;
std::vector<std::array<int,3>> edges;
constexpr int dx[]={1,0,-1,0},dy[]={0,1,0,-1},turn[]={0,1,-1};
void enumerate(int n,int code,int x,int y,int head,bool list){
 if(n==K && !list){index_of[code]=count++;return;}
 for(int j=0;j<3;++j){
  int dir=(head+4+turn[j])%4,xx=x+dx[dir],yy=y+dy[dir];
  if(occupied[xx][yy])continue;
  if(n==K){
   int id=index_of[(3*code+j)%base];assert(id>=0);
   edges[index_of[code]][j]=id;
  }else{
   occupied[xx][yy]=true;enumerate(n+1,3*code+j,xx,yy,dir,list);occupied[xx][yy]=false;
  }
 }
}
int main(){
 auto start=std::chrono::steady_clock::now();
 occupied[25][25]=occupied[26][25]=true;
 index_of.assign(base,-1);enumerate(1,0,26,25,0,false);
 edges.assign(count,{-1,-1,-1});enumerate(1,0,26,25,0,true);
 std::vector<int>().swap(index_of);std::vector<U> v(count,1),w(count);
 U best=3000000;
 for(int n=1;n<=132;++n){
  U bound=0,maxv=0;
  for(int i=0;i<count;++i){
   U sum=0;for(int j:edges[i])if(j>=0)sum+=v[j];
   maxv=std::max(maxv,v[i]);
   w[i]=1+(n<=36?sum:3*sum/8);U up=(__uint128_t(1000000)*sum+v[i]-1)/v[i];bound=std::max(bound,up);
  }
  assert(maxv < (U(1)<<57));
  best=std::min(best,bound);v.swap(w);
  if(n%6==0){std::printf("K %d count %d p %d mu_upper_millionths %llu max_input %llu seconds %.2f\n",K,count,n,(unsigned long long)best,(unsigned long long)maxv,std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count());std::fflush(stdout);}
 }
}

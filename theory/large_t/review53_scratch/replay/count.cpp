// Count square-lattice walks by visit multiplicities and endpoint dihedral orbit.
// Product of the m-th primes over occupied sites identifies the visit partition.
#include <cstdint>
#include <iostream>
#include <algorithm>
#include <vector>
#include <cassert>
#include <cstdlib>
constexpr int depth=19, side=43, limit=1<<(depth+1);
const int primes[]={1,2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67};
int ids[limit+1],occ[side*side],ends[side*side], columns=(depth+1)*(depth+2)/2;
std::vector<int> codes;
std::vector<uint64_t> counts;
int shard, prefix;
void visit(int p,int n,int code,bool reflected) {
    if(n==5 && (prefix++ % 12)!=shard)return;
    int m=occ[p]++;
    code=code/primes[m]*primes[m+1];
    if(!ids[code]) { ids[code]=codes.size()+1; codes.push_back(code); counts.resize((codes.size()+1)*(depth+1)*columns); }
    if(n>=5 || shard==0)counts[(ids[code]*(depth+1)+n)*columns+ends[p]] += n==0?1:reflected?8:4;
    if(n<depth) {
        visit(p+1,n+1,code,reflected);
        if(n) {
            visit(p-1,n+1,code,reflected);
            visit(p+side,n+1,code,true);
            if(reflected) visit(p-side,n+1,code,true);
        }
    }
    --occ[p];
}
int main(int argc,char**argv){
    assert(argc==2); shard=std::atoi(argv[1]); assert(shard>=0 && shard<12);
    int o=(side/2)*(side+1);
    for(int p=0;p<side*side;p++){
        int a=abs(p%side-side/2),b=abs(p/side-side/2);
        if(a<b)std::swap(a,b);
        ends[p]=a*(a+1)/2+b;
    }
    visit(o,0,1,false);
    for(int n=0;n<=depth;n++){
        uint64_t total=0;
        for(int code:codes)for(int a=0;a<=n;a++)for(int b=0;b<=a;b++){
            auto c=counts[(ids[code]*(depth+1)+n)*columns+a*(a+1)/2+b];
            if(c){std::cout<<n<<" "<<a<<" "<<b<<" "<<code<<" "<<c<<"\n";total+=c;}
        }
        assert(total<=(uint64_t(1)<<(2*n)));
    }
}

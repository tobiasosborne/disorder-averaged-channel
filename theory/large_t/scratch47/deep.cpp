// Integer Krylov powers, grouping the D4 and head-interchange orbits.
#include <algorithm>
#include <array>
#include <gmpxx.h>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
using int256_t=mpz_class;
using cpp_int=mpz_class;
constexpr int S=1024, zero=16*32+16;
struct Key {
    uint16_t x,y;
    array<uint16_t,14> occ{}; // zero-padded sorted list
    bool operator==(const Key& k) const {return x==k.x && y==k.y && occ==k.occ;}
};
struct Hash { size_t operator()(const Key& k) const {
    size_t v=k.x*2048+k.y;
    for(auto i:k.occ){if(!i)break;v=(v^i)*1099511628211ULL;}
    return v;
}};
int trans[8][S];
struct Image {int x,y; vector<int> codes;};
unordered_map<int,Image> images;
Image& image(int x,int y){
    auto [it,newkey]=images.try_emplace(x*S+y);
    auto& t=it->second;
    if(newkey){
        int best=S*S;
        for(int code=0;code<16;code++){
            int a=trans[code%8][x],b=trans[code%8][y];
            if(code>=8)swap(a,b);
            int k=a*S+b;
            if(k<best){best=k;t.x=a;t.y=b;t.codes.clear();}
            if(k==best)t.codes.push_back(code);
        }
    }
    return t;
}
struct Rep {Key key;int sign,stabilizer;};
Rep rep(Key key,int length,int degree,bool count=false){
    auto& im=image(key.x,key.y);
    Key out=key;out.x=im.x;out.y=im.y;
    int sign=1,n=0;
    for(int code:im.codes){
        auto occ=key.occ;
        if(code%8!=0){
            for(int i=0;i<length;i++)occ[i]=trans[code%8][occ[i]];
            sort(occ.begin(),occ.begin()+length);
        }
        if(!n || occ<out.occ){
            n=1;out.occ=occ;sign=(degree%2 && code>=8)?-1:1;
        }else if(occ==out.occ){n++; if(degree%2 && sign!=(code>=8?-1:1))sign=0;}

    }
    return {out,sign,n};
}
int main(int argc,char**argv){
    int depth=argc>1?atoi(argv[1]):12;assert(depth<=14);
    for(int t=0;t<8;t++)for(int p=0;p<S;p++){
        int x=p%32-16,y=p/32-16;
        if(t&1)swap(x,y);
        if(t&2)x=-x;
        if(t&4)y=-y;
        trans[t][p]=zero+x+32*y;
    }
    using Map=unordered_map<Key,int256_t,Hash>;
    std::ofstream land("land.log");
    Map vec;vec[{zero,zero}]=1;
    for(int k=1;k<=depth;k++){
        Map dest;dest.reserve(4*vec.size());
        for(auto& [key,total]:vec){
            if(!total)continue;
            int len=find(key.occ.begin(),key.occ.end(),0)-key.occ.begin();
            auto add=[&](Key a,int len2,int mult){
                if(k%2 && a.x==a.y)return;
                auto r=rep(a,len2,k);
                if(r.sign)dest[r.key]+=mult*r.sign*total;
            };
            for(int d:{1,-1,32,-32}){
                Key a=key;a.x+=d;add(a,len,-1000);
                a=key;a.y+=d;add(a,len,1000);
            }
            if(key.x==key.y)continue;
            for(int head:{0,1}){
                auto p=head?key.y:key.x;
                int a=head?-2309:2309;
                Key z=key;
                auto start=lower_bound(z.occ.begin(),z.occ.begin()+len,p);
                int hits=upper_bound(start,z.occ.begin()+len,p)-start;
                move_backward(start,z.occ.begin()+len,z.occ.begin()+len+1);
                *start=p;add(z,len+1,a);
                if(hits){
                    z=key;move(start+1,z.occ.begin()+len,start);z.occ[len-1]=0;
                    add(z,len-1,a*hits);
                }
            }
        }
        vec.swap(dest);Map().swap(dest);
        cpp_int norm=0;
        for(auto& [key,total]:vec)if(total){
            int len=find(key.occ.begin(),key.occ.end(),0)-key.occ.begin();
            int orb=16/rep(key,len,k,true).stabilizer;
            assert(total%orb==0);
            if(!(k%2) && !len && key.x==key.y)
                land<<k<<" "<<key.x%32-16<<" "<<key.x/32-16<<" "<<(total/orb)<<"\n";
            long weight=1;
            for(int i=0;i<len;){
                int j=i+1;while(j<len && key.occ[j]==key.occ[i]){weight*=j-i+1;j++;}i=j;
            }
            norm+=cpp_int(total)*(total/orb)*weight;
        }
        cout<<k<<" "<<vec.size()<<" "<<norm<<endl;
    }
}

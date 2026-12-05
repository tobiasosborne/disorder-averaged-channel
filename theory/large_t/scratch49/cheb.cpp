#include <algorithm>
#include <cmath>
#include <vector>
// Zero padded rows simplify all four nearest-neighbor hops.
extern "C" void propagate(int w,int nt,int m,double bound,const double *potential,
                          const double *coeff,double *escape) {
    const int stride=w+2, n=stride*stride, mid=(w/2+1)*(stride+1);
    std::vector<double> prev(n),cur(n),next(n),diag(n);
    std::vector<double> even(nt*n),odd(nt*n);
    for(int y=0;y<w;y++)for(int x=0;x<w;x++)
        diag[(y+1)*stride+x+1]=potential[y*w+x]/bound;
    cur[mid]=1;
    for(int k=0;k<=m;k++) {
        for(int j=0;j<nt;j++){
            const double a=coeff[k*nt+j];
            if(a==0)continue;
            double *acc=(k%2?odd:even).data()+j*n;
            for(int i=0;i<n;i++)acc[i]+=a*cur[i];
        }
        if(k==m)break;
        const double f=(k==0?1.:2.), h=f/bound;
        for(int y=0;y<w;y++){
            const int row=(y+1)*stride;
            for(int i=row+1;i<=row+w;i++)
                next[i]=f*diag[i]*cur[i]-h*(cur[i-1]+cur[i+1]+cur[i-stride]+cur[i+stride])-prev[i];
        }
        prev.swap(cur);cur.swap(next);
    }
    std::fill(escape,escape+2*nt,0.);
    for(int j=0;j<nt;j++)for(int y=0;y<w;y++)for(int x=0;x<w;x++){
        int r=std::max(std::abs(x-w/2),std::abs(y-w/2));
        int i=j*n+(y+1)*stride+x+1;
        double p=even[i]*even[i]+odd[i]*odd[i];
        if(r>1)escape[j]+=p;
        if(r>10)escape[nt+j]+=p;
    }
}

#include <algorithm>
#include <vector>
extern "C" void moments(int w,int m,double bound,const double *potential,double *marks) {
    const int stride=w+2,n=stride*stride,mid=(w/2+1)*(stride+1);
    std::vector<double> prev(n),cur(n),next(n),diag(n);
    for(int y=0;y<w;y++)for(int x=0;x<w;x++)
        diag[(y+1)*stride+x+1]=potential[y*w+x]/bound;
    cur[mid]=1;
    for(int k=0;k<=m;k++) {
        int j=0;
        for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){marks[(m+1)*j+k]=cur[mid+y*stride+x];++j;}
        if(k==m)break;
        const double f=(k==0?1.:2.), h=f/bound;
        for(int y=0;y<w;y++)for(int i=(y+1)*stride+1;i<=(y+1)*stride+w;i++)
            next[i]=f*diag[i]*cur[i]-h*(cur[i-1]+cur[i+1]+cur[i-stride]+cur[i+stride])-prev[i];
        prev.swap(cur);cur.swap(next);
    }
}

// Dirichlet Chebyshev propagation, padded rows give four contiguous stencil reads.
#include <stdlib.h>
#include <math.h>
void propagate(int n, int order, int nt, int radius, const double *v, double scale,
               const double *coef, double *out) {
    int m=n+2, vol=m*m, side=2*radius+1, size=side*side, center=m/2;
    double *buf=calloc(3*vol,sizeof(double));
    double *amp=calloc(2*nt*size,sizeof(double));
    double *a=buf,*b=buf+vol,*pot=buf+2*vol;
    b[center*m+center]=1;
    for(int i=1;i<=n;i++) for(int j=1;j<=n;j++)
        pot[i*m+j]=2./scale*v[(i-1)*n+j-1];
    for(int k=0;k<=order;k++){
        for(int it=0;it<nt;it++){
            double *component=amp+((k%2)*nt+it)*size;
            double c=coef[it*(order+1)+k];
            for(int i=0;i<side;i++) for(int j=0;j<side;j++)
                component[i*side+j]+=c*b[(center-radius+i)*m+center-radius+j];
        }
        if(k==order) break;
        double hop=2./scale;
        for(int i=1;i<=n;i++){
            int h=i*m+1;
            for(int j=h;j<h+n;j++)
                a[j]=pot[j]*b[j]-hop*(b[j-1]+b[j+1]+b[j-m]+b[j+m])-a[j];
        }
        if(k==0) for(int j=0;j<vol;j++) a[j]*=.5;
        double *tmp=a;a=b;b=tmp;
    }
    int radii[]={0,3,10};
    for(int it=0;it<nt;it++) for(int k=0;k<3;k++){
        int r=radii[k]; double pin=0;
        for(int i=radius-r;i<=radius+r;i++) for(int j=radius-r;j<=radius+r;j++){
            int p=it*size+i*side+j;
            pin+=amp[p]*amp[p]+amp[nt*size+p]*amp[nt*size+p];
        }
        out[it*3+k]=1-pin;
    }
    free(buf);free(amp);
}

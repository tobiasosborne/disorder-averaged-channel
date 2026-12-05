/* Each endpoint is a monotone elementary expression of fixed double inputs.
   neigh uses sentinel n, where w[n] is exactly zero. */
#include <fenv.h>
#include <math.h>
#pragma STDC FENV_ACCESS ON
static double signed_end(double x,double lo,double hi,int up){
    return ((x>=0)==up ? hi : lo)*x;
}
void verify_step(int n,const int *neigh,const double *V,const double *h,const double *w,
                 const double *hn,double dlo,double dhi,double *mem,double *ml,double *mu,double *out){
    for(int up=0;up<2;up++){
        fesetround(up?FE_UPWARD:FE_DOWNWARD);
        double rr=0,dd=0,ss=0;
        for(int i=0;i<n;i++){
            double x=w[2*i],y=w[2*i+1];
            double r=h[2*i]+signed_end(-x,dlo,dhi,up)+V[i]*y;
            double s=h[2*i+1]+signed_end(-y,dlo,dhi,up)-0.; /* add the signed product directly */
            s=s+(-V[i])*x;
            for(int j=0;j<4;j++){int k=neigh[4*i+j]; r=r-w[2*k+1]; s=s+w[2*k];}
            double dx=h[2*i]-hn[2*i]+(-8.)*x,dy=h[2*i+1]-hn[2*i+1]+(-8.)*y;
            double *m=up?mu:ml;
            m[i]=(m[i]+x*x)+y*y;
            if(!up){mem[4*i]=r;mem[4*i+1]=s;mem[4*i+2]=dx;mem[4*i+3]=dy;}
            else {
                double v=fmax(fabs(r),fabs(mem[4*i])),z=fmax(fabs(s),fabs(mem[4*i+1]));
                rr=(rr+v*v)+z*z;
                v=fmax(fabs(dx),fabs(mem[4*i+2])); z=fmax(fabs(dy),fabs(mem[4*i+3]));
                dd=(dd+v*v)+z*z;
                ss=(ss+hn[2*i]*hn[2*i])+hn[2*i+1]*hn[2*i+1];
            }
        }
        if(up){out[0]=sqrt(rr);out[1]=sqrt(dd);out[2]=sqrt(ss);}
    }
    fesetround(FE_TONEAREST);
}

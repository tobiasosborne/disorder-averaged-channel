// One paired insertion on the torus. All momentum samples use a continuous external q.
#include <vector>
#include <cmath>
#include <complex>
using Z=std::complex<double>;
extern "C" void pair_block(double t,double b,double qx,double qy,int n,int nk,int nz,
                           const double *freq,double alpha,double *out) {
    const double pi=acos(-1.);
    const int size=n*n, stride=n/nk;
    std::vector<double> omega(size),energy(size),partner(size);
    std::vector<Z> d(size),shifted(size);
    std::vector<int> minus(size);
    for(int x=0;x<n;x++)for(int y=0;y<n;y++){
        auto p=x*n+y;
        energy[p]=-2*t*(cos(2*pi*x/n)+cos(2*pi*y/n));
        partner[p]=-2*t*(cos(2*pi*x/n-qx)+cos(2*pi*y/n-qy));
        omega[p]=energy[p]-partner[p];
    }
    for(int iz=0;iz<nz;iz++){
        Z z(alpha,freq[iz]),mean=0.,den=0.,contact=0.,pair=0.;
        for(int p=0;p<size;p++){
            d[p]=1./(z+b+Z(0,omega[p]));
            mean+=d[p];den+=(z+Z(0,omega[p]))*d[p];
        }
        mean/=size;den/=size;
        for(auto h:d)contact+=(h-mean)*(h-mean);
        contact/=size;
        for(int kx=0;kx<n;kx+=stride)for(int ky=0;ky<n;ky+=stride){
            Z a=0.,c=0.,den2=0.;
            for(int x=0;x<n;x++)for(int y=0;y<n;y++){
                const int p=x*n+y,pk=((x-kx+n)%n)*n+(y-ky+n)%n;
                const Z w=z+Z(0,energy[p]-partner[pk]);
                const Z h=1./(b+w);
                const Z diff=d[pk]-d[p];
                a+=diff*h;
                c+=diff*diff*h;
                den2+=w*h;
            }
            pair+=(c+b*a*a/den2)/double(size);
        }
        pair/=nk*nk;
        out[iz]=(b*(contact-pair)/(den*den)).real();
    }
}

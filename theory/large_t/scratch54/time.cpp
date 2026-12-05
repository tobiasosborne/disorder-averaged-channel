#include <algorithm>
#include <cmath>
#include <vector>

// Degree-20 real/imaginary Taylor propagation. The Python driver
// independently charges truncation, arithmetic and the spatial cut.
extern "C" int evolve54(int L, const double* v, double t, double* out, double* errors) {
    const int n=2*L+1, N=n*n, D=20;
    double M=4;
    for(int i=0;i<N;++i) M=std::max(M,4+std::abs(v[i]));
    const int steps=std::max(1,int(std::ceil(M*t/2))+1);
    const double dt=t/steps;
    if(N>1000000 || steps>100000 || M>1024 || t<0) return 1;
    std::vector<double> stateR(N),stateI(N),termR(N),termI(N),nextR(N),nextI(N);
    stateR[N/2]=1;
    double flux=0;
    for(int m=0;m<steps;++m) {
        termR=stateR; termI=stateI;
        for(int k=0;k<=D;++k) {
            double b=0;
            auto add=[&](int i) { b+=termR[i]*termR[i]+termI[i]*termI[i]; };
            for(int j=0;j<n;++j) { add(j); add(N-n+j); add(j*n); add(j*n+n-1); }
            flux+=std::sqrt(b)*dt/(k+1);
            if(k==D) break;
            const double a=dt/(k+1);
            for(int y=0;y<n;++y) for(int x=0;x<n;++x) {
                int i=y*n+x;
                double r=v[i]*termR[i], s=v[i]*termI[i];
                auto sub=[&](int j) { r-=termR[j]; s-=termI[j]; };
                if(x>0) sub(i-1);
                if(x+1<n) sub(i+1);
                if(y>0) sub(i-n);
                if(y+1<n) sub(i+n);
                nextR[i]=a*s; nextI[i]=-a*r;
                stateR[i]+=nextR[i]; stateI[i]+=nextI[i];
            }
            termR.swap(nextR); termI.swap(nextI);
        }
    }
    for(int i=0;i<N;++i) out[i]=stateR[i]*stateR[i]+stateI[i]*stateI[i];
    errors[0]=flux; errors[1]=steps; errors[2]=M;
    return 0;
}

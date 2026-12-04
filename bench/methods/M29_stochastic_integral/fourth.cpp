// Lambda^4 coefficient of the averaged interpolated diagonal resolvent.
// References to a momentum index below are on a periodic grid of wavevectors.
#include <vector>
#include <cmath>
#include <complex>
#include <algorithm>
using Z=std::complex<double>;
class Block {
public:
    int n,m,N,M;
    double b;
    std::vector<std::vector<int>> shift,add;
    std::vector<std::vector<double>> omega;
    std::vector<std::vector<Z>> d;
    std::vector<Z> den,initial,input,scratch;
    Block(double t,double bb,double qx,double qy,int p,int k):
        n(p),m(k),N(n*n),M(m*m),b(bb),shift(M,std::vector<int>(N)),add(M,std::vector<int>(M)),
        omega(M,std::vector<double>(N)),d(M,std::vector<Z>(N)),den(M),initial(N),input(N),scratch(N){
        const double tau=2*acos(-1);
        for(int s=0;s<M;s++){
            for(int j=0;j<N;j++){
                double px=tau*(j/n)/n,py=tau*(j%n)/n;
                omega[s][j]=-2*t*(cos(px)+cos(py)-cos(px-qx-tau*(s/m)/m)-cos(py-qy-tau*(s%m)/m));
                shift[s][j]=((j/n-(s/m)*(n/m)+n)%n)*n+(j%n-(s%m)*(n/m)+n)%n;
            }
            for(int l=0;l<M;l++)add[s][l]=((s/m+l/m)%m)*m+(s%m+l%m)%m;
        }
    }
    int neg(int s){return ((m-s/m)%m)*m+(m-s%m)%m;}
    void prepare(Z z){
        for(int s=0;s<M;s++){
            Z sum=0.;
            for(int j=0;j<N;j++){
                Z u=z+Z(0,omega[s][j]);
                d[s][j]=1./(b+u);sum+=u*d[s][j];
            }
            den[s]=sum/double(N);
        }
        for(int j=0;j<N;j++)initial[j]=d[0][j]/den[0];
    }
    Z chain(std::initializer_list<int> ops){
        input=initial; int s=0;
        for(int op:ops){
            if(op<0){
                Z mean=0.;for(auto z:input)mean+=z;mean/=N;
                for(int j=0;j<N;j++)scratch[j]=input[j]-mean;
            }else{
                for(int j=0;j<N;j++)scratch[j]=input[shift[op][j]]-input[j];
                s=add[s][op];
            }
            Z sum=0.;for(int j=0;j<N;j++)sum+=d[s][j]*scratch[j];
            Z meanout=sum/(double(N)*den[s]); // <0|R f>
            for(int j=0;j<N;j++)input[j]=d[s][j]*(scratch[j]+b*meanout);
        }
        Z sum=0.;for(auto z:input)sum+=z;return sum/double(N);
    }
};
extern "C" void fourth_block(double t,double b,double qx,double qy,int n,int nk,int nz,
                    const double *freq,double alpha,double *g,double *u){
    Block B(t,b,qx,qy,n,nk);
    int M=B.M;
    for(int iz=0;iz<nz;iz++){
        B.prepare(Z(alpha,freq[iz]));
        Z value=B.chain({-1,-1}),mixed=0.,wick=0.,kurt=0.;
        // The zero-momentum commutator vanishes identically.
        for(int k=1;k<M;k++){
            int h=B.neg(k);
            mixed+=B.chain({-1,k,h})+B.chain({k,-1,h})+B.chain({k,h,-1});
            for(int l=1;l<M;l++){
                int j=B.neg(l);
                wick+=B.chain({k,h,l,j})+B.chain({k,l,h,j})+B.chain({k,l,j,h});
                for(int a=1;a<M;a++){
                    int last=B.neg(B.add[B.add[k][l]][a]);
                    if(last)kurt+=B.chain({k,l,a,last});
                }
            }
        }
        value+=-mixed/double(M)+wick/double(M*M);
        g[iz]=b*b*value.real();
        u[iz]=g[iz]-1.2*b*b*kurt.real()/(M*M*M);
    }
}

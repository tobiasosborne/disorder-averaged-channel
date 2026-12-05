#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <complex>
#include <limits>
#include <stdexcept>
#include <vector>
using Z = std::complex<double>;
using Links = std::array<int,4>;

struct Band {
    int n, width;
    std::vector<Z> entries;
    Band(int n_, int w): n(n_), width(std::min(w,n-1)), entries(n*(width+1)) {}
    Z& at(int i,int j) { return entries[i*(width+1)+j-i]; }
    Z get(int i,int j) {
        if (j<i) std::swap(i,j);
        return (j-i<=width) ? at(i,j) : Z{};
    }
    void factor() {
        for(int i=0;i<n;++i) {
            Z diag=at(i,i);
            if (!(std::real(diag)>0)) throw std::runtime_error("nonpositive pivot");
            int end=std::min(n,i+width+1);
            for(int j=i+1;j<end;++j) {
                Z scaled=at(i,j)/diag;
                for(int l=j;l<end;++l) at(j,l)-=scaled*at(i,l);
                at(i,j)=scaled;
            }
            at(i,i)=1./diag;
        }
    }
    Band inverse_band(int w) {
        Band g(n,w);
        for(int i=n-1;i>=0;--i) {
            int end=std::min(n,i+width+1);
            for(int j=std::min(n-1,i+g.width);j>=i;--j) {
                Z u=(j==i) ? at(i,i) : Z{};
                for(int k=i+1;k<end;++k) u-=at(i,k)*g.get(k,j);
                g.at(i,j)=u;
            }
        }
        return g;
    }
    void solve(Z* rhs) {
        for(int i=0;i<n;++i) {
            Z u=rhs[i];
            int end=std::min(n,i+width+1);
            for(int j=i+1;j<end;++j) rhs[j]-=at(i,j)*u;
            rhs[i]=at(i,i)*u;
        }
        for(int i=n-1;i>=0;--i) {
            Z u=rhs[i];
            int end=std::min(n,i+width+1);
            for(int j=i+1;j<end;++j) u-=at(i,j)*rhs[j];
            rhs[i]=u;
        }
    }
};
static Z rot(Z z) { return {-z.imag(),z.real()}; }

struct Sweep {
    const int *offset;
    const Links *nb;
    int L,n;
    std::vector<Band> factors;
    Sweep(int L_, const int* offsets, const Links* nbr, const double* v,int width, double shift):
      offset(offsets),nb(nbr),L(L_),n(offset[L+1]) {
        Band g(1,0);
        for(int r=L;r>=0;--r) {
            int base=offset[r], next=offset[r+1], count=next-base;
            Band d(count,width);
            for(int i=0;i<count;++i) {
                d.at(i,i)=Z(shift,v[base+i]);
                if (r==L) continue;
                for(int j=i;j<std::min(count,i+width+1);++j) {
                    Z value=0;
                    for(int u:nb[base+i]) if(u>=next && u<n)
                        for(int vj:nb[base+j]) if(vj>=next && vj<n)
                            value+=g.get(u-next,vj-next);
                    d.at(i,j)+=value;
                }
            }
            d.factor();
            if(r>0) g=d.inverse_band(width+18);
            factors.push_back(std::move(d));
        }
    }
    void solve(Z* w) {
        // Outer-to-inner elimination, followed by inner-to-outer substitution.
        for(int r=L;r>=0;--r) {
            int base=offset[r],next=offset[r+1];
            factors[L-r].solve(w+base);
            for(int j=base;j<next;++j) {
                Z val=rot(w[j]);
                for(int i:nb[j]) if(i<base) w[i]+=val;
            }
        }
        for(int r=1;r<=L;++r) {
            int base=offset[r],next=offset[r+1];
            std::vector<Z> rhs(next-base);
            for(int j=base;j<next;++j) {
                Z s=0;
                for(int i:nb[j]) if(i<base) s+=w[i];
                rhs[j-base]=rot(s);
            }
            factors[L-r].solve(rhs.data());
            for(int j=base;j<next;++j) w[j]+=rhs[j-base];
        }
    }
};

struct Bound {
    // Operations within each 1024-entry bin, then at most 1024 bins.
    double sum=0, bin=0;
    int count=0;
    void add(double value) {
        bin+=value;
        if(++count==1024) { sum+=bin; bin=0; count=0; }
    }
    double get() const { return sum+bin; }
};

extern "C" int run_sweep(int L, const int* offsets, const Links* nb, const Links* outer,
                         int outer_n, const unsigned char* q, const double* v,
                         int width, double b, double shift, double* output) {
    try {
        auto start=std::chrono::steady_clock::now();
        Sweep sweep(L,offsets,nb,v,width,shift);
        double setup=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        const int n=sweep.n;
        if(n>1048576) return -1;
        double vmax=0;
        for(int i=0;i<n;++i) vmax=std::max(vmax,std::abs(v[i]));
        std::vector<Z> h(n+1), w(n+1), resid(n+1), correction(n+1);
        h[0]=1;
        double scale=std::sqrt(4*(shift-b)*b), twoa=2*(shift-b);
        double pres=0, rres=0, update=0, direct=0, hnorm=1;
        int refinements=0, k;
        for(k=1;k<=32768;++k) {
            std::copy(h.begin(),h.end(),w.begin());
            sweep.solve(w.data());
            double measured=0, wnorm=0;
            for(int it=0;it<4;++it) {
                Bound accum, ws;
                for(int i=0;i<n;++i) {
                    const auto& l=nb[i];
                    Z near=((w[l[0]]+w[l[1]])+w[l[2]])+w[l[3]];
                    resid[i]=h[i]-shift*w[i]-rot(v[i]*w[i]-near);
                    accum.add(std::norm(resid[i]));
                    ws.add(std::norm(w[i]));
                }
                measured=std::sqrt(accum.get());
                wnorm=std::sqrt(ws.get());
                if (measured<=2e-11*hnorm || it==3) break;
                std::copy(resid.begin(),resid.end(),correction.begin());
                sweep.solve(correction.data());
                for(int i=0;i<n;++i) w[i]+=correction[i];
                ++refinements;
            }
            // Binary64 allowance derived in REPORT52, applies to the actual solution proposed.
            double err=(measured*(1+1e-9)+1e-13*(hnorm+(shift+vmax+5)*wnorm)+1e-130)/shift;
            update+=twoa*err+1e-13*(hnorm+twoa*wnorm)+1e-130;
            direct+=scale*err;
            rres+=1e-13*wnorm+1e-130;
            if(!std::isfinite(err) || !std::isfinite(update)) return -2;
            Bound pp,rr,hh;
            for(int i=0;i<outer_n;++i) {
                const auto& l=outer[i];
                Z val=((w[l[0]]+w[l[1]])+w[l[2]])+w[l[3]];
                rr.add(std::norm(val));
            }
            for(int i=0;i<n;++i) {
                if(q[i]) pp.add(std::norm(w[i]));
                h[i]-=twoa*w[i];
                hh.add(std::norm(h[i]));
            }
            pres+=pp.get();
            output[7]+=rr.get();
            hnorm=std::sqrt(hh.get());
            if(!std::isfinite(hnorm)) return -3;
            if(k%16==0 && hnorm<std::min(2e-6,b*1e-5)) break;
        }
        if(k>32768) return -4;
        output[0]=k;
        output[1]=scale*std::sqrt(pres);
        output[2]=scale*std::sqrt(output[7]);
        output[3]=(update+direct)*(1+1e-9)+1e-125;
        output[4]=(hnorm+update)*(1+1e-9)+1e-125;
        output[5]=scale*rres*(1+1e-9)+1e-125;
        output[6]=setup;
        output[7]=refinements;
        return 0;
    } catch (...) { return -9; }
}

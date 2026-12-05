/* Outward binary64 operations on exact binary64 vector inputs.
   Compile with -frounding-math -ffp-contract=off and SSE double. */
#include <fenv.h>
#include <math.h>
#include <stdlib.h>
#include <stdint.h>
#pragma STDC FENV_ACCESS ON

static double abs_upper(double l, double u) {
    return fmax(fabs(l), fabs(u));
}
static double abs_lower(double l, double u) {
    return fmax(0., fmax(l, -u));
}

int verify(int n, int m, const int32_t *inner, const int32_t *outer,
           const uint8_t *det, const uint8_t *ext,
           const double *v, const double *w, const double *h, const double *next,
           double coefflo, double coeffhi, double *out) {
    double *lower = malloc((4*n+4*m)*sizeof(double));
    if (!lower) return 1;
    for (int pass=0; pass<2; ++pass) {
        if (fesetround(pass ? FE_UPWARD : FE_DOWNWARD)) {free(lower); return 2;}
        double residual=0, defect=0, projected=0, cut=0, cutq=0, hn=0;
        for (int j=0; j<n; ++j) {
            double wr=w[2*j], wi=w[2*j+1];
            double resr=h[2*j]+(-4.)*wr+v[j]*wi;
            double resi=h[2*j+1]+(-4.)*wi+(-v[j])*wr;
            for (int k=0; k<4; ++k) {
                int i=inner[4*j+k];
                resr=resr-w[2*i+1];
                resi=resi+w[2*i];
            }
            double cr=((wr<0)==(pass!=0)) ? coefflo : coeffhi;
            double ci=((wi<0)==(pass!=0)) ? coefflo : coeffhi;
            double dr=h[2*j]-next[2*j]+cr*wr;
            double di=h[2*j+1]-next[2*j+1]+ci*wi;
            if (pass) {
                double rr=abs_upper(lower[4*j],resr), ri=abs_upper(lower[4*j+1],resi);
                double er=abs_upper(lower[4*j+2],dr), ei=abs_upper(lower[4*j+3],di);
                residual=residual+rr*rr+ri*ri;
                defect=defect+er*er+ei*ei;
                hn=hn+next[2*j]*next[2*j]+next[2*j+1]*next[2*j+1];
            } else {
                lower[4*j]=resr; lower[4*j+1]=resi;
                lower[4*j+2]=dr; lower[4*j+3]=di;
            }
            if (det[j]) projected=projected+wr*wr+wi*wi;
        }
        for (int j=0; j<m; ++j) {
            double rr=0, ii=0;
            for (int k=0; k<4; ++k) {
                int i=outer[4*j+k];
                rr=rr+w[2*i];
                ii=ii+w[2*i+1];
            }
            lower[4*n+4*j+2*pass]=rr;
            lower[4*n+4*j+2*pass+1]=ii;
            if (!pass) continue;
            rr=abs_upper(lower[4*n+4*j],rr);
            ii=abs_upper(lower[4*n+4*j+1],ii);
            double sq=rr*rr+ii*ii;
            cut=cut+sq;
            if (ext[j]) cutq=cutq+sq;
        }
        out[pass]=projected;
        out[2+pass]=cut;
        out[4+pass]=cutq;
        if (pass) {out[6]=residual; out[7]=defect; out[8]=hn;}
    }
    fesetround(FE_DOWNWARD);
    for (int j=0; j<m; ++j) {
        double rr=abs_lower(lower[4*n+4*j],lower[4*n+4*j+2]);
        double ii=abs_lower(lower[4*n+4*j+1],lower[4*n+4*j+3]);
        double sq=rr*rr+ii*ii;
        out[2]=out[2]+sq;
        if (ext[j]) out[4]=out[4]+sq;
    }
    fesetround(FE_TONEAREST);
    free(lower);
    return 0;
}

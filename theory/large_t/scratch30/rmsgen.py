from pathlib import Path
s=Path("dual.cpp").read_text()
s=s.replace('vector<LL> u(n),v(n),next(n);','''vector<LL> u(n),v(n),next(n),first(N-n),second(N-n);''')
s=s.replace('for(int i=0;i<n;i++)ss+=I(v[i])*v[i]*o[i];','for(int i=0;i<n;i++){if(v[i]>4*S||v[i]<-4*S)abort();ss+=I(v[i])*v[i]*o[i];}if(ss>I(16)*S*S)abort();')
s=s.replace('array<I,12> b{};', 'array<I,12> b{};array<int,12> counts{};')
a=s.index('else {if(value<0)');b=s.index('if(k<degree){',a)
s=s[:a]+'''else {LL den=C*o[j];LL z=value/den;
 if(k==0)first[j-n]=z;
 if(k==1)second[j-n]=z;
 if(k==2){I f=first[j-n],d=second[j-n],e=z;
 I A=6*f+3*d+2*e,B=3*(d+e);b[x[j]]+=(5*A*A+15*(d+e)*(d+e)+e*e)*o[j];counts[x[j]]+=o[j];}
 if(k>2){if(value<0)value=-value;LL m=(value+den-1)/den;b[x[j]]+=I(m)*m*o[j];}}}
 for(int j=0;j<12;j++){if(k==2){I den=180;residual[j]+=ceilroot((b[j]+den-1)/den)+3*ceilroot(counts[j]);}
 if(k>2)residual[j]+=ceilroot((b[j]+2*k)/(2*k+1));}''' +s[b:]
# integral of c1^2/3 is (d+e)^2/12 -> multiply by 180 gives 15.
s=s.replace('if(a<0)abort();','if(a<0||a>=(I(1)<<120))abort();')
s=s.replace('4*S)abort();\n print','4*S)abort();\n print')
Path("rms.cpp").write_text(s)

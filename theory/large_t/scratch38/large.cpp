// Integer certificate generator. Import only combinatorial reflection/graph utilities.
#define main selection_main
#include "../scratch30/grow.cpp"
#undef main
#include <sstream>
#include <omp.h>
using I=__int128_t;
constexpr LL S=1LL<<48, C=1LL<<30;
LL floorroot(I a){if(a<0||a>=(I(1)<<120))abort();LL l=0,h=1;while(I(h)*h<=a)h*=2;while(h-l>1){LL m=(l+h)/2;if(I(m)*m<=a)l=m;else h=m;}return l;}
LL ceilroot(I a){LL l=floorroot(a);return l+(I(l)*l!=a);}
struct Entry{LL coeff;int i;};
int main(int argc,char**argv){
 if(argc!=6)return 1;
 int subdivisions=stoi(argv[2]),degree=stoi(argv[3]),steps=stoi(argv[4]);ifstream f(argv[1]);string line;intern({});
 while(getline(f,line)){istringstream row(line);int x,y,q;row>>x>>y;vector<int> l;while(row>>q)l.push_back(q);
 if(!is_sorted(l.begin(),l.end()))abort();int i=state(point(x,y),intern(l));if(on[i])abort();on[i]=1;active.push_back(i);}
 int n=active.size();if(keys[0].p!=point(0,0)||keys[0].l!=0||!n)abort();
 // Rebuild every coefficient by integer arithmetic from the Hermite identity.
 vector<vector<Entry>> rows(n);int mx=0;
 for(int i=0;i<n;i++){auto [p,l]=keys[i];auto v=lamps[l];int parity=(X(p)+Y(p)+int(v.size()))%2,s=parity?1:-1; // source to destination
 auto put=[&](int pp,int ll,LL coeff){int j=state(pp,ll);if(j>=int(rows.size()))rows.resize(j+1);rows[j].push_back({coeff*s*orbit(i),i});};
 for(int dp:{side,-side,1,-1})put(p+dp,l,-C);
 auto hi=upper_bound(v.begin(),v.end(),p);int m=hi-lower_bound(v.begin(),v.end(),p);v.insert(hi,p);mx=max(mx,m+1);
 auto edge=[](int m){return floorroot(I(2309)*2309*C*C*m)/1000;};
 put(p,intern(v),edge(m+1));if(m){v=lamps[l];v.erase(lower_bound(v.begin(),v.end(),p));put(p,intern(v),edge(m));}
 }
 int N=keys.size();if(n>4000000||N>17000000||mx>120||subdivisions>256||degree>50)abort();
 vector<int> o(N),x(N);for(int i=0;i<N;i++){o[i]=orbit(i);x[i]=min(X(keys[i].p),11);}
 // Reduce repeated random accesses to the rows during the two passes.
 vector<int> offsets(N+1),bits(N);
 for(int j=0;j<N;++j){offsets[j+1]=offsets[j]+int(rows[j].size());bits[j]=30+__builtin_ctz(o[j]);}
 vector<Entry> flat;flat.reserve(offsets[N]);for(auto& row:rows)flat.insert(flat.end(),row.begin(),row.end());
 rows.clear();rows.shrink_to_fit();ids.clear();lids.clear();nb.clear();nb.shrink_to_fit();
 keys.clear();keys.shrink_to_fit();lamps.clear();lamps.shrink_to_fit();mirrors.clear();mirrors.shrink_to_fit();
  vector<LL> u(n),v(n),next(n),first(N-n),second(N-n);u[0]=S;
 auto norm12=[&](const vector<LL>&a){array<I,12> sq{};for(int i=0;i<n;i++)sq[x[i]]+=I(a[i])*a[i]*o[i];array<LL,12> r;for(int j=0;j<12;j++)r[j]=ceilroot(sq[j]);return r;};
 auto print=[&](const char*tag,int k,const array<LL,12>&a){cout<<tag<<" "<<k;for(auto val:a)cout<<" "<<val;cout<<"\n";};
 cout<<"GRAPH "<<n<<" "<<N<<" "<<mx<<" "<<S<<" "<<C<<" "<<subdivisions<<" "<<degree<<" "<<steps<<"\n";
 vector<LL> weight(12);ifstream wf(argv[5]);for(auto&v:weight)if(!(wf>>v))abort();
 for(int step=0;step<2*steps;step++){
 if(step==steps){for(int i=0;i<n;i++)u[i]=I(u[i])*weight[x[i]]/S;}
 print("U",step,norm12(u));v=u;array<LL,12> residual{};LL sum_norm=0,final_norm=0;
 for(int k=0;k<=degree;k++){I ss=0;for(int i=0;i<n;i++){if(v[i]>4*S||v[i]<-4*S)abort();ss+=I(v[i])*v[i]*o[i];}if(ss>I(16)*S*S)abort();LL norm=ceilroot(ss);sum_norm+=norm;final_norm=norm;
 array<I,12> b{};array<int,12> counts{};array<array<I,12>,3> bt{};array<array<int,12>,3> ct{};
 #pragma omp parallel for num_threads(3) schedule(static)
 for(int j=0;j<N;j++){auto& b=bt[omp_get_thread_num()];auto& counts=ct[omp_get_thread_num()];I value=0;for(int ii=offsets[j];ii<offsets[j+1];++ii){auto e=flat[ii];value+=I(e.coeff)*v[e.i];}
 LL cut=value<0?-LL((-value)>>bits[j]):LL(value>>bits[j]);
 if(j<n){next[j]=(step<steps?cut:-cut)/(LL(k+1)*subdivisions);}
 else {LL den=C*o[j];LL z=cut;
 if(k==0)first[j-n]=z;
 if(k==1)second[j-n]=z;
 if(k==2){I f=first[j-n],d=second[j-n],e=z;
 I A=6*f+3*d+2*e,B=3*(d+e);b[x[j]]+=(5*A*A+15*(d+e)*(d+e)+e*e)*o[j];counts[x[j]]+=o[j];}
 if(k>2){if(value<0)value=-value;LL m=(value+den-1)>>bits[j];b[x[j]]+=I(m)*m*o[j];}}}
 for(int th=0;th<3;th++)for(int j=0;j<12;j++){b[j]+=bt[th][j];counts[j]+=ct[th][j];}
 for(int j=0;j<12;j++){if(k==2){I den=180;residual[j]+=ceilroot((b[j]+den-1)/den)+3*ceilroot(counts[j]);}
 if(k>2)residual[j]+=ceilroot((b[j]+2*k)/(2*k+1));}if(k<degree){for(int i=0;i<n;i++)u[i]+=next[i];v.swap(next);}
 }
 if(sum_norm>4*S)abort();
 print("B",step,residual);cout<<"D "<<step<<" "<<sum_norm<<" "<<final_norm<<endl;
 }print("U",steps,norm12(u));
}

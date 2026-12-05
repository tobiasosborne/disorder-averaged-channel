// Integer certificate generator. Import only combinatorial reflection/graph utilities.
#define main selection_main
#include "grow.cpp"
#undef main
#include <sstream>
using I=__int128_t;
constexpr LL S=1LL<<48, C=1LL<<30;
LL floorroot(I a){if(a<0)abort();LL l=0,h=1;while(I(h)*h<=a)h*=2;while(h-l>1){LL m=(l+h)/2;if(I(m)*m<=a)l=m;else h=m;}return l;}
LL ceilroot(I a){LL l=floorroot(a);return l+(I(l)*l!=a);}
struct Entry{int i;LL coeff;};
int main(int argc,char**argv){
 if(argc!=6)return 1;
 int subdivisions=stoi(argv[2]),degree=stoi(argv[3]),steps=stoi(argv[4]);ifstream f(argv[1]);string line;intern({});
 while(getline(f,line)){istringstream row(line);int x,y,q;row>>x>>y;vector<int> l;while(row>>q)l.push_back(q);
 if(!is_sorted(l.begin(),l.end()))abort();int i=state(point(x,y),intern(l));if(on[i])abort();on[i]=1;active.push_back(i);}
 int n=active.size();if(keys[0].p!=point(0,0)||keys[0].l!=0||!n)abort();
 // Rebuild every coefficient by integer arithmetic from the Hermite identity.
 vector<vector<Entry>> rows(n);int mx=0;
 for(int i=0;i<n;i++){auto [p,l]=keys[i];auto v=lamps[l];int parity=(X(p)+Y(p)+int(v.size()))%2,s=parity?1:-1; // source to destination
 auto put=[&](int pp,int ll,LL coeff){int j=state(pp,ll);if(j>=int(rows.size()))rows.resize(j+1);rows[j].push_back({i,coeff*s*orbit(i)});};
 for(int dp:{side,-side,1,-1})put(p+dp,l,-C);
 auto hi=upper_bound(v.begin(),v.end(),p);int m=hi-lower_bound(v.begin(),v.end(),p);v.insert(hi,p);mx=max(mx,m+1);
 auto edge=[](int m){return floorroot(I(2309)*2309*C*C*m)/1000;};
 put(p,intern(v),edge(m+1));if(m){v=lamps[l];v.erase(lower_bound(v.begin(),v.end(),p));put(p,intern(v),edge(m));}
 }
 int N=keys.size();if(n>3000000||N>10000000||mx>120||subdivisions>256||degree>50)abort();
 vector<int> o(N),x(N);for(int i=0;i<N;i++){o[i]=orbit(i);x[i]=min(X(keys[i].p),11);}
 vector<LL> u(n),v(n),next(n);u[0]=S;
 auto norm12=[&](const vector<LL>&a){array<I,12> sq{};for(int i=0;i<n;i++)sq[x[i]]+=I(a[i])*a[i]*o[i];array<LL,12> r;for(int j=0;j<12;j++)r[j]=ceilroot(sq[j]);return r;};
 auto print=[&](const char*tag,int k,const array<LL,12>&a){cout<<tag<<" "<<k;for(auto val:a)cout<<" "<<val;cout<<"\n";};
 cout<<"GRAPH "<<n<<" "<<N<<" "<<mx<<" "<<S<<" "<<C<<" "<<subdivisions<<" "<<degree<<" "<<steps<<"\n";
 vector<LL> weight(12);ifstream wf(argv[5]);for(auto&v:weight)if(!(wf>>v))abort();
 for(int step=0;step<2*steps;step++){
 if(step==steps){for(int i=0;i<n;i++)u[i]=I(u[i])*weight[x[i]]/S;}
 print("U",step,norm12(u));v=u;array<LL,12> residual{};LL sum_norm=0,final_norm=0;
 for(int k=0;k<=degree;k++){I ss=0;for(int i=0;i<n;i++)ss+=I(v[i])*v[i]*o[i];LL norm=ceilroot(ss);sum_norm+=norm;final_norm=norm;
 array<I,12> b{};for(int j=0;j<N;j++){I value=0;for(auto e:rows[j])value+=I(e.coeff)*v[e.i];
 if(j<n){next[j]=(step<steps?value:-value)/(LL(k+1)*subdivisions*C*o[j]);}
 else {if(value<0)value=-value;LL den=C*o[j];LL z=(value+den-1)/den;b[x[j]]+=I(z)*z*o[j];}}
 for(int j=0;j<12;j++)residual[j]+=ceilroot(b[j]);if(k<degree){for(int i=0;i<n;i++)u[i]+=next[i];v.swap(next);}
 }
 if(sum_norm>4*S)abort();
 print("B",step,residual);cout<<"D "<<step<<" "<<sum_norm<<" "<<final_norm<<"\n";
 }print("U",steps,norm12(u));
}

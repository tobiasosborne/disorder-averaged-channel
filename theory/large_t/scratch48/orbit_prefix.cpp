// Floating-point reference on a fixed archived orbit list, with its one-step exterior.
#define main archived_selection
#include "../scratch30/grow.cpp"
#undef main
#include <iomanip>
#include <sstream>

int main(int argc, char **argv) {
    if (argc != 6) return 1;
    const int steps = stoi(argv[1]);
    const int stride = stoi(argv[2]);
    const int degree = stoi(argv[3]);
    const string stem = argv[4];
    const int L = stoi(argv[5]);
    auto in_box=[&](int p){return max(abs(X(p)),abs(Y(p)))<=L;};
    intern({});
    string line;
    while (getline(cin,line)) {
        istringstream row(line);
        int x,y,q;
        if (!(row>>x>>y)) return 2;
        vector<int> v;
        while (row>>q) v.push_back(q);
        if (!in_box(point(x,y)) || !all_of(v.begin(),v.end(),in_box)) continue;
        int i=state(point(x,y),intern(v));
        if (i!=(int)active.size()) return 3;
        active.push_back(i);
    }
    const int n=active.size();
    if (n==0 || keys[0].p!=point(0,0) || keys[0].l!=0) return 4;
    for (int i=0;i<n;++i) {
        auto [p,l]=keys[i];
        auto v=lamps[l];
        const double s=(X(p)+Y(p)+int(v.size()))%2 ? 1 : -1;
        vector<Edge> edges;
        for (int dp:{side,-side,1,-1}) edges.push_back({state(p+dp,l),-s});
        auto hi=upper_bound(v.begin(),v.end(),p);
        int m=hi-lower_bound(v.begin(),v.end(),p);
        v.insert(hi,p);
        edges.push_back({state(p,intern(v)),s*2.309*sqrt(m+1.)});
        if (m) {
            v=lamps[l];
            v.erase(lower_bound(v.begin(),v.end(),p));
            edges.push_back({state(p,intern(v)),s*2.309*sqrt(double(m))});
        }
        nb[i]=std::move(edges);
    }
    const int N=keys.size();
    vector<int> o(N);
    for (int i=0;i<N;++i) o[i]=orbit(i);
    vector<double> u(n,0),b(n),image(N);
    u[0]=1;
    double E=0;
    const double h=1./(2*stride);
    cout<<"z,active,exterior,escape,norm2,uniform_error,detector_error,omitted_snapshot_norm\n"<<setprecision(16);
    for (int step=0;step<=steps;++step) {
        const double z=h*step;
        if (step%stride==0 || step==steps) {
            double q2=0,n2=0,d2=0;
            const string base=stem+"_"+to_string(step);
            int shard=0;
            ofstream f(base+".txt");
            f<<setprecision(16);
            for (int i=0;i<n;++i) {
                auto [p,l]=keys[i];
                const double sq=o[i]*u[i]*u[i];
                n2+=sq;
                if (max(X(p),Y(p))>10) q2+=sq;
                if (abs(u[i]) < 1e-6) {
                    d2+=sq;
                    continue;
                }
                if (f.tellp()>=10000000) {
                    f.close();
                    f.open(base+".part"+to_string(++shard)+".txt");
                    f<<setprecision(16);
                }
                f<<u[i]<<" "<<X(p)<<" "<<Y(p);
                for (int q:lamps[l]) f<<" "<<q;
                f<<"\n";
            }
            cout<<z<<","<<n<<","<<N-n<<","<<q2<<","<<n2<<","<<E<<","<<2*sqrt(q2)*E+E*E<<","<<sqrt(d2)<<endl;
        }
        if (step==steps) break;
        b=u;
        for (int k=0;k<=degree;++k) {
            fill(image.begin(),image.end(),0.);
            for (int i=0;i<n;++i) {
                double amp=o[i]*b[i];
                for (auto e:nb[i]) image[e.dst]+=e.val*amp;
            }
            const double scale=h/(k+1);
            double res=0;
            if (k==degree) {
                for (int i=0;i<n;++i) res+=image[i]*image[i]/o[i];
            }
            for (int i=n;i<N;++i) res+=image[i]*image[i]/o[i];
            E+=scale*sqrt(res);
            if (k<degree) {
                for (int i=0;i<n;++i) {
                    b[i]=scale*image[i]/o[i];
                    u[i]+=b[i];
                }
            }
        }
    }
}

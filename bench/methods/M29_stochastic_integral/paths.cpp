// Conditional relative-coordinate walk bridges and exact simplex dwell time samples.
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <iomanip>
#include <chrono>
int main(int argc,char **argv){
    double t=atof(argv[1]);int count=atoi(argv[2]);
    int widths[]={1,2,4,8,16},radii[]={0,3,10};
    std::mt19937_64 rng(890032+(int)(t*100));
    std::vector<double> weights;
    for(int h=0;h<=80;h+=2) weights.push_back(exp(h*log(2*t)+lgamma(h+1)-4*lgamma(h/2+1)));
    std::discrete_distribution<int> lengths(weights.begin(),weights.end());
    double Z=0;for(auto w:weights)Z+=w;
    std::exponential_distribution<double> expdraw(1.);
    std::uniform_real_distribution<double> uni(0.,1.);
    const int orders=26; // 0..10 Gaussian incremental, 11 = fourth uniform, 12/13 = all higher Gaussian/uniform
    double mean[5][3][orders]={},square[5][3][orders]={};
    double elapsed=0;
    auto start=std::chrono::steady_clock::now();
    for(int sample=0;sample<count;sample++){
        int h=2*lengths(rng), xa=0,ya=0,xb=0,yb=0,plusU=h/2,plusV=h/2,bra=0;
        double duration=0,offtime=0;
        std::vector<int> sites;
        std::vector<double> local;
        auto add=[&](int site,double d){
            auto it=std::find(sites.begin(),sites.end(),site);
            if(it==sites.end()){sites.push_back(site);local.push_back(d);}
            else local[it-sites.begin()]+=d;
        };
        for(int j=0;j<=h;j++){
            double dwell=expdraw(rng);duration+=dwell;
            if(xa!=xb||ya!=yb){
                offtime+=dwell;add(512*xa+ya,dwell);add(512*xb+yb,-dwell);
            }
            if(j==h)break;
            int u=(uni(rng)*(h-j)<plusU)?1:-1,v=(uni(rng)*(h-j)<plusV)?1:-1;
            plusU-=(u==1);plusV-=(v==1);
            int dx=(u+v)/2,dy=(u-v)/2;
            if(rng()&1){xa+=dx;ya+=dy;}else{xb-=dx;yb-=dy;bra++;}
        }
        int radius=std::max(abs(xa),abs(ya));
        if(radius==0)continue;
        double f=offtime/duration,m2=0,m4=0;
        for(auto &m:local){m/=duration;m2+=m*m;m4+=m*m*m*m;}
        double sign=(h/2+bra)%2?-1:1;
        for(int wi=0;wi<5;wi++){
            double wt=widths[wi]*t,b=wt*wt/12,edge=b*(f-m2/2),term=exp(-b*f);
            double values[orders];
            values[0]=term;
            for(int j=1;j<=10;j++){term*=edge/j;values[j]=term;}
            values[11]=values[2]-values[0]*b*b*m4/20;
            values[12]=exp(-b*m2/2)-values[0]-values[1];
            double sinc=1;for(auto m:local){double x=wt*m/2;if(x!=0)sinc*=sin(x)/x;}
            values[13]=sinc-values[0]-values[1];
            double accum=0;for(int j=0;j<=10;j++){accum+=values[j];values[14+j]=exp(-b*m2/2)-accum;}
            values[25]=sinc-values[0]-values[1]-values[11];
            for(int r=0;r<3;r++)if(radius>radii[r])for(int j=0;j<orders;j++){
                double v=values[j]*Z*sign;
                mean[wi][r][j]+=v;square[wi][r][j]+=v*v;
            }
        }
    }
    elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::cout<<"W,R,t,j,correction,se,wall\n"<<std::setprecision(16);
    for(int w=0;w<5;w++)for(int r=0;r<3;r++)for(int j=0;j<orders;j++){
        double m=mean[w][r][j]/count;
        double se=sqrt(std::max(0.,square[w][r][j]/count-m*m)/(count-1));
        std::cout<<widths[w]<<","<<radii[r]<<","<<t<<","<<j<<","<<m<<","<<se<<","<<elapsed<<"\n";
    }
}

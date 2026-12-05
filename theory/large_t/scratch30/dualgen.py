from pathlib import Path
s=Path("verify.cpp").read_text().replace("argc!=5","argc!=6")
s=s.replace("for(int step=0;step<steps;step++){print", """vector<LL> weight(12);ifstream wf(argv[5]);for(auto&v:weight)if(!(wf>>v))abort();
 for(int step=0;step<2*steps;step++){
 if(step==steps){for(int i=0;i<n;i++)u[i]=I(u[i])*weight[x[i]]/S;}
 print""").replace("next[j]=value/","next[j]=(step<steps?value:-value)/")
Path("dual.cpp").write_text(s)

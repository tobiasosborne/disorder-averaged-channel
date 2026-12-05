from pathlib import Path
p=Path("deep.cpp").read_text().replace('#include <fstream>','#include <fstream>\n#include <sstream>')
p=p.replace('expand(state(point(0,0),intern({})));','''intern({});ifstream input(argv[5]);string line;while(getline(input,line)){istringstream row(line);int x,y,z;row>>x>>y;vector<int> l;while(row>>z)l.push_back(z);int id=state(point(x,y),intern(l));expand(id);}''')
Path("refine.cpp").write_text(p)
p=Path("rms.cpp").read_text().replace('#include <sstream>','#include <sstream>\n#include <omp.h>')
p=p.replace('array<I,12> b{};array<int,12> counts{};for(int j=0;j<N;j++){I value=0;', '''array<I,12> b{};array<int,12> counts{};array<array<I,12>,3> bt{};array<array<int,12>,3> ct{};
 #pragma omp parallel for num_threads(3) schedule(static)
 for(int j=0;j<N;j++){auto& b=bt[omp_get_thread_num()];auto& counts=ct[omp_get_thread_num()];I value=0;''')
p=p.replace('for(int j=0;j<12;j++){if(k==2)', 'for(int th=0;th<3;th++)for(int j=0;j<12;j++){b[j]+=bt[th][j];counts[j]+=ct[th][j];}\\n for(int j=0;j<12;j++){if(k==2)'.replace('\\n','\n'))
Path("rms3.cpp").write_text(p)

"""Add endpoint site masses to the checked forward Hermite recurrence."""
from pathlib import Path
src = (Path(__file__).parent.parent / 'scratch30' / 'rms3.cpp').read_text()
src = src.replace('step<2*steps', 'step<steps')
src = src.replace(' if(step==steps){for(int i=0;i<n;i++)u[i]=I(u[i])*weight[x[i]]/S;}','')
src = src.replace(' print("U",step,norm12(u));v=u;', ' masses(step); print("U",step,norm12(u));v=u;')
src = src.replace(' }print("U",steps,norm12(u));',' }masses(steps); print("U",steps,norm12(u));')
src = src.replace('#include <omp.h>', '#include <omp.h>\n#include <map>')
marker = ' for(int step=0;'
insert = '''
 auto masses=[&](int step){
    std::map<std::pair<int,int>,I> mass;
    for(int i=0;i<n;i++) {
        if(u[i]>4*S||u[i]<-4*S)abort();
        int p=keys[i].p;
        if(X(p)<0 || Y(p)<0)abort();
        mass[{X(p),Y(p)}]+=I(u[i])*u[i]*o[i];
    }
    for(auto [xy,m]:mass){
        // 10^-9 outward endpoints, generated without a floating conversion.
        if(m>=I(2)*S*S)abort();
        I shifted=m*1000000000LL;
        I den=I(S)*S;
        cout<<"P "<<step<<" "<<xy.first<<" "<<xy.second<<" "<<LL(shifted/den)
            <<" "<<LL((shifted+den-1)/den)<<"\\n";
    }
 };
'''
# Avoid intermediate products larger than 128 bits.
src = src.replace(marker, insert+marker)
Path('prefix.cpp').write_text(src)

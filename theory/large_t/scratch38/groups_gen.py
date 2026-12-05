"""Insert a read-only summary at the end of the published forward polynomial."""
from pathlib import Path
here=Path(__file__).resolve().parent
code=(here.parent/'scratch30/rms3.cpp').read_text()
a=code.index('if(step==steps){')
code=code[:a]+'''if(step==steps){
 // A four-way label per column shell: 0, 1, 2, or >=3 Hermite quanta.
 map<pair<int,int>,I> mass;
 for(int i=0;i<n;++i){
   int histogram[12]={};
   for(int pos:lamps[keys[i].l]) ++histogram[min(11,abs(X(pos)))];
   int tag=0;
   for(int j=0;j<7;j++)tag|=min(3,histogram[j])<<(2*j);
   mass[{tag,x[i]}]+=I(u[i])*u[i]*o[i];
 }
 for(auto row:mass){
   I v=row.second;string digits;
   do{digits+=char('0'+v%10);v/=10;}while(v);
   reverse(digits.begin(),digits.end());
   cout<<"M "<<row.first.first<<" "<<row.first.second<<" "<<digits<<"\\n";
 }
 return 0;
 }
 '''+code[a:]
(here/'groups.cpp').write_text(code.replace('"grow.cpp"','"../scratch30/grow.cpp"'))

"""Generate the expanded-list verifier from the archived integer checker."""
from pathlib import Path
here=Path(__file__).resolve().parent
code=(here.parent/'scratch30/rms3.cpp').read_text().replace('"grow.cpp"','"../scratch30/grow.cpp"')
code=code.replace('n>3000000||N>10000000','n>4000000||N>17000000')
code=code.replace('struct Entry{int i;LL coeff;};','struct Entry{LL coeff;int i;};')
code=code.replace('push_back({i,coeff*s*orbit(i)})','push_back({coeff*s*orbit(i),i})')
start=code.index(' vector<LL> u(n)')
code=code[:start]+''' // Reduce repeated random accesses to the rows during the two passes.
 vector<int> offsets(N+1),bits(N);
 for(int j=0;j<N;++j){offsets[j+1]=offsets[j]+int(rows[j].size());bits[j]=30+__builtin_ctz(o[j]);}
 vector<Entry> flat;flat.reserve(offsets[N]);for(auto& row:rows)flat.insert(flat.end(),row.begin(),row.end());
 rows.clear();rows.shrink_to_fit();ids.clear();lids.clear();nb.clear();nb.shrink_to_fit();
 keys.clear();keys.shrink_to_fit();lamps.clear();lamps.shrink_to_fit();mirrors.clear();mirrors.shrink_to_fit();
 '''+code[start:]
code=code.replace('for(auto e:rows[j])value+=I(e.coeff)*v[e.i];','for(int ii=offsets[j];ii<offsets[j+1];++ii){auto e=flat[ii];value+=I(e.coeff)*v[e.i];}')
code=code.replace('if(j<n){next[j]=(step<steps?value:-value)/(LL(k+1)*subdivisions*C*o[j]);}', '''LL cut=value<0?-LL((-value)>>bits[j]):LL(value>>bits[j]);
 if(j<n){next[j]=(step<steps?cut:-cut)/(LL(k+1)*subdivisions);}''').replace('LL z=value/den;','LL z=cut;').replace('LL m=(value+den-1)/den;','LL m=(value+den-1)>>bits[j];')
code=code.replace('print("B",step,residual);','print("B",step,residual);').replace('<<final_norm<<"\\n";','<<final_norm<<endl;')
(here/'large.cpp').write_text(code)

"""Generate an allocation-only variant of the archived prefix code for the 2 GB review."""
from pathlib import Path
here=Path(__file__).resolve().parent
src=here.parent/'scratch48'/'orbit_prefix.cpp'
grow=(here.parent/'scratch30'/'grow.cpp').read_text()
assert grow.count('nb.emplace_back();')==1
grow=grow.replace('nb.emplace_back();','')
code=src.read_text().replace('#include "../scratch30/grow.cpp"', grow)
code=code.replace('const int n=active.size();','''const int n=active.size();
    struct Row { array<int,6> dest; double raise, lower; int count, hop; };
    vector<Row> rows(n);
    ids.reserve(4*n);
''')
code=code.replace('nb[i]=std::move(edges);','''auto &row=rows[i];
        row.count=edges.size();
        for (int j=0;j<row.count;++j) row.dest[j]=edges[j].dst;
        row.hop=edges[0].val;
        row.raise=edges[4].val;
        row.lower=row.count==6 ? edges[5].val : 0;''')
code=code.replace('vector<double> u(n,0),b(n),image(N);','''ids.clear(); ids.rehash(0); lids.clear();
    vector<double> u(n,0),b(n),image(N);''')
code=code.replace('for (auto e:nb[i]) image[e.dst]+=e.val*amp;', '''const auto &row=rows[i];
                for (int j=0;j<row.count;++j)
                    image[row.dest[j]]+=(j<4 ? row.hop : (j==4 ? row.raise : row.lower))*amp;''')
(here/'compact.cpp').write_text(code)

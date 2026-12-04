from pathlib import Path
import fitz, shutil, zipfile, re, unicodedata
from PIL import Image,ImageDraw
w=Path(__file__).resolve().parent
out=w.parents[1]/'output'
out.mkdir(exist_ok=True)
keys=['Interacting_Chain','Anderson_Model']
for k in keys:
    log=(w/(k+'.log')).read_text()
    assert not re.search(r'^!|Overfull \\hbox|Missing character',log,re.M)
    doc=fitz.open(w/(k+'.pdf'))
    t=[unicodedata.normalize('NFKC',p.get_text()) for p in doc]
    assert all(len(s)>180 and '\ufffd' not in s for s in t)
    summary='\n'.join(t)
    for term in (['Typical samples','19/24','seven','Extending the time window'] if k==keys[0] else ['finite-volume time-averaged coefficient','typical fluctuations','Comparison with prior','Extending the time window']):
        assert term.lower() in summary.lower(), (k,term)
    if k==keys[1]:
        assert summary.index('5.2. Taking')<summary.index('6. Probability of reaching')
    blocks=[b for p in doc for b in p.get_text('blocks')]
    assert all(b[0]>28 and b[2]<565 for b in blocks)
    for p in doc:
        for l in p.get_links():
            if 'uri' in l: assert l['uri'].startswith('https://'),l
    if k==keys[1]:
        j=next(i for i,s in enumerate(t) if 'finite-volume time-averaged coefficient' in s)
        p=doc[j]
        p.get_pixmap(matrix=fitz.Matrix(.85,.85)).save(str(w/'final_cesaro.png'))
    print(k,'pages',len(doc),'size',(w/(k+'.pdf')).stat().st_size)
    shutil.copyfile(w/(k+'.pdf'),out/(k+'.pdf'))
with zipfile.ZipFile(out/'Disorder_Proofs_LaTeX.zip','w',zipfile.ZIP_DEFLATED) as z:
    for k in keys:
        src=(w/(k+'.tex')).read_text()
        assert r'\begin{document}' in src and r'\end{document}' in src
        assert r'\includegraphics' not in src and r'\input{' not in src
        z.write(w/(k+'.tex'),k+'.tex')
with zipfile.ZipFile(out/'Disorder_Proofs_LaTeX.zip') as z:
    assert z.testzip() is None
print(out)

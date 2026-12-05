from pathlib import Path
for name in ["dynfit","combinedfit"]:
 p=Path(name+".py");s=p.read_text().replace("import sys,json,time","from moment import gram\na0,b0,c0=map(float,gram())\ndef cap(m):return 2*m-m*m*a0*a0/(m*b0+12*c0)\nimport sys,json,time")
 s=s.replace("min(2*mean,.700320*mean+12*.173787)","cap(mean)").replace(".700320*float(T)**2+12*.173787","cap(float(T)**2)").replace(".700320*(s0+float(T))**2+12*.173787","cap((float(T)+s0)**2)")
 Path(name+"2.py").write_text(s)

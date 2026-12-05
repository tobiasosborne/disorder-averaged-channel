"""Unite quotient trial spaces by spatial reflection orbit."""
import sys
def orbit(line):
 x,y,*v=map(int,line.split())
 opts=[tuple(sorted((128+a*(p//256-128))*256+128+b*(p%256-128) for p in v)) for a in ((1,) if x else (1,-1)) for b in ((1,) if y else (1,-1))]
 return (x,y,*min(opts))
seen=set()
for f in sys.argv[1:]:
 for line in open(f):
  k=orbit(line)
  if k not in seen:
   seen.add(k);print(*k)

from fast32 import *
i=int(sys.argv[1])
rng=np.random.default_rng(49732 if i==9 else 49832+i)
count=256 if i==9 else 1024
a=[]
for j in range(count):
    v=2.309*rng.normal(size=(32,32))
    a.append([grid(v,b) for b in tree_b])
np.save(D/f'cv{i}.npy',a)

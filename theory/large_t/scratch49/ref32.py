from common import *
rng=np.random.default_rng(49732)
a=np.array([analytic(2.309*rng.normal(size=(32,32)),tree_b) for _ in range(256)])
np.save(D/'ref32.npy',a)
print(a.mean(0),a.std(0,ddof=1)/16)

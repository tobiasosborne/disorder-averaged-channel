import time
import numpy as np
from propagation import Compact, m01

rng = np.random.default_rng(42)
v = m01.sample_potential(40, 16, rng)
for h in (2, 4, 8, 1):
    solver = Compact(16, 40, step=h)
    values = []
    for split in (False, True):
        solver.draw(rng, [h], v=v, split=split)
        start = time.process_time()
        out, domain = solver.draw(rng, [128, 256], v=v, split=split)
        print(h, split, time.process_time()-start, out, domain, flush=True)
        values.append((out, domain))
    np.testing.assert_allclose(*[v[0] for v in values], rtol=0, atol=1e-12)
    np.testing.assert_allclose(*[v[1] for v in values], rtol=1e-9, atol=1e-12)

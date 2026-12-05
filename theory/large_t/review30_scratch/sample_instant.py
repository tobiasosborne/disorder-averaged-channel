"""Sampled diagnostic on n-exp1's patch and seeds, outside the certificate."""
import subprocess
from pathlib import Path
import numpy as np
from scipy.sparse import diags, kronsum
from scipy.sparse.linalg import expm_multiply

side = 81
n = side**2
exe = Path(__file__).with_name("exp1_fields").resolve()
fields = np.frombuffer(subprocess.check_output([exe])).reshape(40, n)
adjacency_1d = diags([1, 1], [-1, 1], shape=(side, side), format="csr")
hopping = -kronsum(adjacency_1d, adjacency_1d, format="csr")
center = side // 2
launch = np.zeros(n)
launch[n//2] = 1
rows, cols = np.indices((side, side))
outside = np.maximum(abs(rows-center), abs(cols-center)).ravel() > 10
times = [4.25, 4.44, 4.629085, 4.85, 6, 9]
populations = np.empty((len(fields), len(times)))
for row, field in zip(populations, fields):
    H = hopping + diags(field, format="csr")
    for i, t in enumerate(times):
        state = expm_multiply((-1j*t) * H, launch)
        assert abs(np.linalg.norm(state) - 1) < 1e-12
        row[i] = np.linalg.norm(state[outside])**2
print("SAMPLED instantaneous P_10 on open side 81, 40 n-exp1 fields. Errors are one sample SE.")
for t, mu, se in zip(times, populations.mean(0), populations.std(0, ddof=1)/np.sqrt(len(fields))):
    print(f"{t:.9g} {mu:.9g} +/- {se:.3g}")

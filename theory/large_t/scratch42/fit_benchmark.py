"""Descriptive extrapolation of sampled central-energy full-square terms."""
import re
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
records = {}
for path in ('benchmark.out', 'benchmark-large.out'):
    for row in (HERE / path).read_text().splitlines():
        match = re.match(r'^([0-9]+) 0(?:\.0)? mean \[([^\]]+)\]', row)
        if match:
            records[int(match[1])] = np.fromstring(match[2], sep=' ')

for radii in ((64, 96, 128), (48, 64, 96, 128), (32, 48, 64, 96, 128)):
    radius = np.asarray(radii)
    count = (8 * radius + 12) * (8 * radius + 4)
    means = np.asarray([records[r] for r in radius])
    print("sampled central full-square data, radii", radii)
    for s, score in zip((.35, .50, .65, .80), means.T):
        slope, intercept = np.polyfit(radius, np.log(score / count), 1)
        projection = np.arange(radius[-1], 20001)
        log_projection = intercept + slope * projection + np.log(
            (8 * projection + 12) * (8 * projection + 4)
        )
        crossing = projection[log_projection < 0]
        print(f"s={s:.2f} length={-1/slope:.3f} radius={crossing[0] if crossing.size else 'none'}")

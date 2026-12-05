"""Generate reproducible rounded candidates and check their bounds in exact arithmetic.

Check the saved JSON with 'verify' using standard Python only. Generate with
'make' using SciPy, the author's floating-point candidate generator.
"""
import json
from pathlib import Path
import runpy
import sys
from fractions import Fraction as Q

HERE = Path(__file__).resolve().parent
WITNESS = HERE / 'root_witness.json'
SIDE = 43
N = SIDE**2
ORIGIN = N // 2
SCALE = 10**10
LABELS = {'0', '-100', '-10', '-1'}


def neighbours(i):
    y, x = divmod(i, SIDE)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        yy, xx = y + dy, x + dx
        if 0 <= yy < SIDE and 0 <= xx < SIDE:
            yield yy * SIDE + xx


def check(data):
    assert set(data) == LABELS
    for label, coords in data.items():
        assert len(coords) == N
        b_real, b_imag = 8 * SCALE, int(label) * (SCALE // 200)
        for i, (x, y) in enumerate(coords):
            ns = tuple(neighbours(i))
            # The exact real and imaginary residuals, multiplied by SCALE**3.
            linear_real = ((b_real * x - b_imag * y) - SCALE * sum(coords[j][0] for j in ns)) * SCALE
            linear_imag = ((b_real * y + b_imag * x) - SCALE * sum(coords[j][1] for j in ns)) * SCALE
            residual_real = linear_real - x * (x*x - 3*y*y)
            residual_imag = linear_imag - y * (3*x*x - y*y)
            assert (abs(residual_real) + abs(residual_imag)) * 10**7 < SCALE**3
            longitudinal_real = b_real * SCALE - 3 * (x*x - y*y)
            assert longitudinal_real < -6*SCALE**2 if i == ORIGIN else longitudinal_real > 6*SCALE**2
            limit = 274 if i == ORIGIN else 49
            assert 100**2 * (x*x + y*y) < (limit*SCALE)**2
            if label == '0':
                assert y == 0
        assert 2*coords[ORIGIN][0] > 5*SCALE
    # Banach's estimate from residual and contraction gives ||w-c|| < 5.1e-8.
    radius = Q('0.000000051')
    assert Q(5, 10**8) / (1 - Q('0.0000090000015')) < radius
    c = [Q(x, SCALE) for x, _ in data['0']]
    squared_norm = sum(x*x for x in c)
    norm_error = 2*radius*sum(map(abs, c)) + N*radius**2
    assert (c[ORIGIN] - radius)**2 / (squared_norm + norm_error) > Q('0.921771')
    assert (c[ORIGIN] + radius)**2 / (squared_norm - norm_error) < Q('0.921773')
    print('Four exact witness checks passed. Real centre intensity is in (0.921771, 0.921773).')


def make():
    author = runpy.run_path(str(HERE.parent / 'scratch45' / 'profile.py'))
    data = {}

    def record(values, label, side):
        assert side == SIDE
        data[str(label)] = [
            [round(float(z.real) * SCALE), round(float(z.imag) * SCALE)]
            for z in values
        ]

    main = author['main']
    main.__globals__['certify'] = record
    main()
    check(data)
    WITNESS.write_text(json.dumps(data, separators=(',', ':')) + '\n')


if __name__ == '__main__':
    if sys.argv[1:] == ['make']:
        make()
    elif sys.argv[1:] == ['verify']:
        check(json.loads(WITNESS.read_text()))
    else:
        raise SystemExit('Specify make or verify.')

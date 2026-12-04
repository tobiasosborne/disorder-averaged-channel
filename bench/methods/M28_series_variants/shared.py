"""Benchmark I/O shared by the four calculations."""
from pathlib import Path
import csv
import json

METHOD = 'M28_series_variants'
BENCH = Path(__file__).resolve().parents[2]
W_GRID = (1, 2, 4, 8, 16)
RADII = (0, 3, 10)
COLUMNS = 'method variant dist W R init t P_esc lo hi bound_type wall_s notes'.split()


def save(path, records, columns=None):
    if columns is None:
        columns = list(records[0])
    with open(path, 'w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(records)


def read(path):
    with open(path, newline='') as stream:
        return list(csv.DictReader(stream))


def index(rows):
    return {(int(float(r['W'])), int(r['R']), float(r['t'])): r for r in rows}


def result(variant, w, r, t, value, wall, notes='', bound='none', lo='', hi=''):
    return dict(zip(COLUMNS, (METHOD, variant, 'uniform', w, r, 'A', t, value,
                              lo, hi, bound, wall, notes)))


def taylor_data():
    path = BENCH / 'methods/M04_time_series/taylor.json'
    return {(r['R'], r['h']): r['coefficients'] for r in json.loads(path.read_text())}

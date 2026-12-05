"""Check the frozen list's integer encodings in actual square-lattice coordinates."""
from gzip import open as gzip_open
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "scratch30" / "refined.txt.gz"
row_count = 0
particle_radius = 0
lamp_radius = 0
with gzip_open(source, "rt", encoding="ascii") as stream:
    for row in stream:
        x, y, *lamps = map(int, row.split())
        if row_count == 0:
            assert (x, y, lamps) == (0, 0, [])
        assert 0 <= x < 120 and 0 <= y < 120
        particle_radius = max(particle_radius, x, y)
        last = -1
        for lamp in lamps:
            assert lamp >= last
            last = lamp
            px, py = divmod(lamp, 256)
            lamp_radius = max(lamp_radius, abs(px-128), abs(py-128))
        row_count += 1
assert particle_radius + 1 < 120 and lamp_radius < 120
assert row_count == 2_115_612
print("Active rows", row_count, "max particle radius", particle_radius,
      "max occupied Gaussian-site radius", lamp_radius)

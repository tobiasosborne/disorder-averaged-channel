#!/usr/bin/env bash
# Run as "nice -n 10 bash reproduce.sh" from any working directory.
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=1 REPLAY=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c final.sha256
tmpdir=$(mktemp -d .replay30.XXXXXXXX)
trap 'rm -rf -- "$tmpdir"' EXIT
g++ -std=c++17 -O3 -fopenmp -ftrapv rms3.cpp -o "$tmpdir/rms3"
RMS_EXEC="$tmpdir/rms3" python3 -S independent.py | cmp - independent3.out
python3 -S floor.py | cmp - floor.out
python3 -S currentpoly.py | cmp - currentpoly.out
python3 -S moment.py | cmp - gram.out
python3 -S costs.py | cmp - costs.out
python3 -S taylorcost.py | cmp - taylorcost.out
if [[ ${1:-} != --scalars-only ]]; then
    gzip -dc refined.txt.gz | "$tmpdir/rms3" /dev/stdin 16 10 30 refined.weights > "$tmpdir/refined.out"
    cmp "$tmpdir/refined.out" refined.out
fi
read -r -a horizons < final.horizons
python3 -S socmix.py refined.out barrier_93_20_64_4.json 4.65 refined.weights "${horizons[@]}" | tee "$tmpdir/final.cert"
cmp "$tmpdir/final.cert" final.cert

#!/bin/bash
# Run from project root, jobs in three serial lanes. Aggregate address limits <2 GB.
set -eu
S=theory/large_t/scratch48
D=theory/large_t/review48_scratch
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
case "$1" in
a) ulimit -v 680000
python3 -B "$S/exact_cutoffs.py" > "$D/exact_replay.txt"
python3 -B "$S/check_tt.py" > "$D/check_replay.txt"
python3 -B "$S/diagonalize.py" 15 32 480015 "$D/diag15.csv"
python3 -B "$S/diagonalize.py" 21 48 480021 "$D/diag21.csv"
;;
b) ulimit -v 640000
python3 -B "$S/tt.py" --radius 15 --cap 8 --levels 15 --step .125 --degree 4 --filter --zip --normalize --order radial --taper 9 --spectral-stride 4 --output "$D/radial15_stable"
;;
c) ulimit -v 675000
cp "$S"/orb_refined7{.csv,_6.txt} "$D"
for rad in 7 4; do
opt=()
if [[ $rad = 4 ]]; then opt=(--clip); fi
python3 -B "$S/sparse_spectra.py" "$D/orb_refined7" --start .5 --end .5 --radius "$rad" --order radial --limit 128 "${opt[@]}"
done
python3 -B "$D/adapt_replay.py" --fixed
;;
esac

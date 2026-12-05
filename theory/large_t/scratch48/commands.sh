#!/usr/bin/env bash
# Commands are given from the project root. Run sequentially to reproduce on one core.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
S=theory/large_t/scratch48
py() { nice -n 10 python3 -B "$@"; }

free -g
py "$S/exact_cutoffs.py" > "$S/exact_cutoffs.out"
py "$S/check_tt.py" > "$S/check_tt.out"
py "$S/diagonalize.py" 15 32 480015 "$S/diag15.csv"
py "$S/diagonalize.py" 21 48 480021 "$S/diag21.csv"
nice -n 10 g++ -O3 -std=c++17 "$S/orbit_prefix.cpp" -o "$S/orbit_prefix"
nice -n 10 gzip -dc theory/large_t/scratch30/selected.txt.gz | nice -n 10 "$S/orbit_prefix" 72 6 10 "$S/orb_selected" 21 > "$S/orb_selected.csv"
# The historical prefix was stopped after writing z=1.5. Its large files were split.
nice -n 10 gzip -dc theory/large_t/scratch30/refined.txt.gz | nice -n 10 "$S/orbit_prefix" 18 6 10 "$S/orb_refined7" 7 > "$S/orb_refined7.csv"
py "$S/sparse_spectra.py" "$S/orb_refined7" --radius 7 --order radial --end .5 --limit 128
# The historical ARPACK series at z=1 was stopped after ring 3.
# Preserve that series before rerunning a full z=1 sparse solve with --end 1.
py "$S/sparse_spectra.py" "$S/orb_refined7" --radius 7 --order radial --start 1 --end 1 --limit 40 --fast
py "$S/sparse_spectra.py" "$S/orb_refined7" --radius 4 --order radial --start .5 --end .5 --limit 128 --clip

py "$S/tt.py" --radius 15 --cap 8 --levels 15 --step .25 --degree 4 --filter --zip --order radial --taper 9 --spectral-stride 2 --output "$S/radial15_long"
py "$S/tt.py" --radius 15 --cap 8 --levels 15 --step .25 --degree 4 --filter --zip --normalize --order radial --taper 9 --spectral-stride 2 --output "$S/radial15_normalized"
py "$S/tt.py" --radius 15 --cap 8 --levels 15 --step .125 --degree 4 --filter --zip --normalize --order radial --taper 9 --spectral-stride 4 --output "$S/radial15_stable"
# Historical snake series uses the unprojected occupied-mass sum as its readout.
# The current code contracts the charge-one sector, especially relevant for capped runs.
py "$S/tt.py" --radius 21 --cap 12 --levels 18 --step .25 --degree 4 --filter --zip --output "$S/plane21_filter"

# Short SVD pilots. The historical jobs were stopped after the rows saved in the raw files.
py "$S/tt.py" --radius 4 --cap 10 --levels 10 --step .125 --degree 3 --filter --order radial --taper 2 --spectral-stride 1 --horizon .625 --output "$S/radial4_quick"
py "$S/tt.py" --radius 4 --cap 10 --levels 10 --step .125 --degree 3 --filter --order radial --taper 2 --spectral-stride 1 --horizon .625 --adapt --budget .001 --output "$S/radial4_quick_adapt"
py "$S/tt.py" --radius 4 --cap 18 --levels 16 --step .0625 --degree 4 --filter --order radial --taper 3 --spectral-stride 2 --horizon .75 --budget .001 --output "$S/radial4_tight"
py "$S/tt.py" --radius 5 --cap 18 --levels 16 --step .0625 --degree 4 --filter --order radial --taper 3 --spectral-stride 2 --horizon .75 --output "$S/radial5_loose"
py "$S/tt.py" --radius 5 --cap 18 --levels 16 --step .0625 --degree 4 --filter --order radial --taper 3 --spectral-stride 2 --horizon .75 --budget .001 --adapt --output "$S/radial5_adapt_tight"

nice -n 10 bench/.venv/bin/python -B "$S/plots.py"

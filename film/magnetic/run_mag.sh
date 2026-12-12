#!/bin/bash
# Production runs for the magnetic-field plates. SAMPLED data.
cd "$(dirname "$0")"
export UV_CACHE_DIR=../../.uv-cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PY="nice -n 10 uv run --quiet --with numpy --with scipy python sim_mag.py"
W=${W:-6}
run() { name=$1; shift; if [ -f data/$name/meta.json ]; then echo "skip $name"; else echo "== $name"; $PY "$@" --workers $W --out data/$name > logs/$name.log 2>&1; tail -1 logs/$name.log; fi; }
run edge   --R 48 --alpha 0.0625 --sigma 0.8 --launch lll --x0 -46 --y0 0 --filter 25 --tmax 400 --frames 300 --samples 192 --keep
run site   --R 64 --alpha 0.0625 --sigma 1.0 --launch site --tmax 120 --frames 240 --samples 192 --keep
run hall   --R 80 --alpha 0.0625 --sigma 0.5 --force 0.05 --launch lll --x0 -40 --y0 0 --tmax 500 --frames 300 --samples 192 --keep
run hallm  --R 80 --alpha -0.0625 --sigma 0.5 --force 0.05 --launch lll --x0 40 --y0 0 --tmax 500 --frames 300 --samples 96
run site0  --R 64 --alpha 0.0 --sigma 1.0 --launch site --tmax 120 --frames 240 --samples 96
run orbit  --R 40 --alpha 0.03125 --sigma 0.3 --launch lll --filter 0 --kick 1.0 --tmax 80 --frames 320 --samples 96 --keep
run orbit2 --R 40 --alpha 0.015625 --sigma 0.2 --launch lll --filter 0 --kick 0.5 --tmax 160 --frames 320 --samples 96 --keep
run ring   --R 40 --alpha 0.0625 --sigma 0.3 --launch lll --x0 -39 --y0 0 --e0 -3.25 --ewidth 0.12 --tmax 480 --frames 320 --samples 192 --keep
# the film and the page use hall, hallm, orbit2 and ring; edge, site, site0 and orbit are the trials that led to them
# the long-time state of a site launch (about 40 minutes on 3 cores):
#   uv run --with numpy --with scipy python plateau_mag.py --R 14 --alpha 0.125 --sigma 3 --samples 4000 --workers 3 --out data/still
echo ALL DONE

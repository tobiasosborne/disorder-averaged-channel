#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p diagnostics
./run.sh validate.py > diagnostics/validation.txt
./run.sh tmt.py --out diagnostics/tmt_weak_causal.csv --variant weak_causal --W 0 1 2 --resolution 128 --padding 8 --eta .03 --iterations 600 --mixing .08 --causal-bath
./run.sh tmt.py --out diagnostics/tmt_strong.csv --variant strong --W 4 8 16 --resolution 128 --padding 8 --eta .01 --iterations 600 --mixing .15
./run.sh tmt.py --out diagnostics/tmt_fine.csv --variant fine --W 4 16 --eta .003 --resolution 192 --padding 8 --margin 14 --iterations 600 --mixing .15
./run.sh tmt.py --out diagnostics/tmt_semicircle.csv --variant semicircle --W 0 1 2 --bare semicircle --resolution 128 --eta .01 --iterations 600
./run.sh square_reference.py --out diagnostics/square_short.csv --W 1 2 4 8 16 --samples 1536 --seed 12456 --times .05 .1 .2 .25 .5 1 2 4 8 16
./run.sh square_reference.py --out diagnostics/square_long_weak.csv --W 1 2 4 --samples 224 --seed 12457 --times 32 64
./run.sh square_reference.py --out diagnostics/square_long_strong.csv --W 8 16 --samples 320 --seed 12457 --times 32 64
./run.sh square_plateau.py
./run.sh cavity.py --out diagnostics/tree_base.csv --variant base --W 1 2 4 8 16 --n 1024 --sweeps 96
./run.sh cavity.py --out diagnostics/cactus_base.csv --variant base --graph cactus --W 1 2 4 8 16 --n 1024 --sweeps 96
./run.sh cavity.py --out diagnostics/shuffle_run.csv --variant shuffle_parent --W 4 --permute --n 768 --sweeps 48
./run.sh cavity.py --out diagnostics/atomic_weak.csv --variant atomic_boundary --W 1 --n 768 --sweeps 48 --draws 4096 --boundary atomic
./run.sh cavity.py --out diagnostics/clean_weak.csv --variant clean_boundary --W 1 --n 768 --sweeps 48 --draws 4096
./run.sh cavity.py --out diagnostics/tree_grid.csv --variant grid --W 4 16 --n 1024 --sweeps 96 --resolution 256
./run.sh cavity.py --out diagnostics/tree_eta.csv --variant eta --W 4 16 --n 1024 --sweeps 96 --resolution 256 --eta .0125
./run.sh cavity.py --out diagnostics/tree_pool.csv --variant pool --W 4 8 16 --n 2048 --sweeps 128 --seed 83119 --distinct
./run.sh cavity.py --out diagnostics/cactus_pool.csv --variant pool --graph cactus --W 4 16 --n 1280 --sweeps 112 --seed 83119 --distinct
./run.sh spectral_scan.py
mv spectral_scan.csv diagnostics/
./run.sh assemble.py diagnostics/{tree_base,cactus_base,shuffle_run,tree_grid,tree_eta,tree_pool,cactus_pool,tmt_weak_causal,tmt_strong,tmt_fine,tmt_semicircle}.csv

./run.sh plot_comparison.py

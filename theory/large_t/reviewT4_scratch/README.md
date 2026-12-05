# Deterministic checks for REVIEW_T4

Run from the project root. The scalar replay checks the frozen manifest, small exact integer propagation, floor and current calculations, Taylor comparisons, and all fourteen upper endpoints from the saved trajectory. The full replay additionally rebuilds the trajectory. The runner stages the inputs in this scratch directory.

```bash
bash theory/large_t/reviewT4_scratch/replay_f1.sh --scalars-only > theory/large_t/reviewT4_scratch/replay30.log
bash theory/large_t/reviewT4_scratch/replay_f1.sh > theory/large_t/reviewT4_scratch/replay30-full.log
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 taskset -c 0-3 nice -n 10 python3 theory/large_t/reviewT4_scratch/check_t4.py
```

The `check_t4.py` run computes the norm of the witness directly and reads the scalar replay log to compare all endpoint rationals against `ft-enclosure`. It also independently checks the last passing Taylor thousandths, a deleted-root Schur response, the bond symmetries and hop counts, and the strip kernel and cap formulas. The small exact computations test identities.

The other logs record fresh runs of the following archived scripts. Each was run with `PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 taskset -c 0-3 nice -n 10 python3`.

- `theory/large_t/scratch29/check.py`
- `theory/large_t/review29_scratch/check_exact.py`
- `theory/large_t/scratch31/check_chart.py`
- `theory/large_t/review31_scratch/check_sea.py`
- `theory/large_t/review30_scratch/independent_current.py`
- `theory/large_t/review30_scratch/independent_row.py`
- `theory/large_t/scratch33/check33.py`
- `theory/large_t/review33_scratch/check_abel.py`

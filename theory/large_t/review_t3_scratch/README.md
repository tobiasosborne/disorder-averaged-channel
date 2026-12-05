# Deterministic checks for REVIEW_T3

Run from the project root. Each process uses a single BLAS and OpenMP thread.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
review_output=theory/large_t/review_t3_scratch
nice -n 10 python3 theory/large_t/scratch27/check.py > "$review_output/exact-chain.out"
(
  nice -n 10 python3 theory/large_t/scratch28/check.py &&
  nice -n 10 python3 theory/large_t/review28_scratch/check_exact.py
) > "$review_output/exact-strip.out"
(
  nice -n 10 python3 theory/large_t/scratch25/cubic_cert.py 9 26650 5420 6144 54 &&
  nice -n 10 python3 theory/large_t/review25_scratch/constants.py
) > "$review_output/cubic.out"
(
  nice -n 10 python3 theory/large_t/scratch22/check.py &&
  nice -n 10 python3 theory/large_t/review22_scratch/check_exact.py
) > "$review_output/exact-thresholds.out"
nice -n 10 python3 "$review_output/check_constants.py"
```

The additional arithmetic script uses exact rational operations. It takes the previously verified upper endpoint for the open cubic threshold as an input and checks the strict closed-endpoint inequality by integer powers. The Gaussian upper density bound uses \(\pi>25/8\), as in REVIEW22. The cubic certificate and independent postprocessing use outward interval enclosures and exact integer tests. The figures in these outputs are deterministic.

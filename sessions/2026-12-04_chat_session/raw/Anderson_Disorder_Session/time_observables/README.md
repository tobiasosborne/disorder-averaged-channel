# Time-domain return for static Gaussian Anderson disorder

The experiment releases one particle from a lattice site and measures its return probability. Units are J = hbar = 1. W is the standard deviation of an independent real Gaussian onsite potential. The open square and cubic lattices have side 19, or side 13 in the W = 8 check. All experiments use fixed seeds. No downloaded data are required.

## Reproduce

Use Python 3, NumPy, SciPy, and Matplotlib. The reference environment used NumPy 2.3.5 and SciPy 1.17.0. In this directory run

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 calculate.py --dim 2 --samples 16384
python3 calculate.py --dim 3 --samples 16384
python3 fourth.py --order 12 --radius 9
python3 fourth.py --order 14 --radius 11 --step 4
python3 control.py --dim 2 --samples 2048
python3 control.py --dim 3 --samples 2048
python3 strong.py
python3 make_figure.py
~~~

## Results

- return_2d.csv and return_3d.csv contain direct propagation estimates, one-standard-error uncertainties, clean results, the second-order coefficient and a conservative analytic finite-box bound. Each row describes a marginal mean. Points from the same dimension are correlated across times and main-run disorder strengths.
- fourth_q12_r9.csv contains the production coefficients of W^4 and fourth_q14_r11.csv contains a quadrature and spatial-cutoff check at six times. Both include the two same-branch terms, the mixed-branch terms and all Wick pairings. Multiply the coefficient by W^4 and add it to order_W2 to obtain the full fourth-order prediction.
- benchmark.csv puts the deterministic curves, direct estimates and independent control-variate estimates together for convenient plotting.
- control_2d.csv and control_3d.csv contain independent paired raw and adjusted sample means and standard errors. The last column estimates equal-precision efficiency from measured kernel times. It excludes random-number generation and setup other than the deterministic finite-box Born mean. The coefficient of the control variate was fixed in advance. No regression has been fitted to these samples.
- strong.csv contains the 8,192-sample comparison against the leading-hop and single-bond predictions at W = 8.
- Anderson_Time_Domain.tex and return_curves.pdf are the source and figure for the accompanying report. Compile with XeLaTeX.

Running times depend on the machine, implementation, random seed, and simultaneous workloads. The measured ratios compare single-origin estimators on these small lattices. The physics question at long time requires increasing the volume and testing the energy preparation.

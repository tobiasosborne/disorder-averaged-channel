# Benchmark SPEC — disorder-averaged escape probability, 2D Anderson model

Project root: `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457` (below: `ROOT`).

## 0. Why we are doing this

Big picture: a quantum lattice system with *static* disorder whose distribution is known but whose
realisation is not. Best knowledge of the state at time t is the disorder-averaged channel

    rho(t) = E[ e^{-itH} rho(0) e^{itH} ] =: E_t(rho(0)).

We want to understand **methods for computing observables of E_t in all time regimes (short,
intermediate, long-time asymptotics), with special emphasis on methods that come with a bound or
trustworthy estimate of the error against the exact quantity.** Highest level of rigour is the target.

This benchmark takes ONE concrete observable in ONE model and attacks it with every available method,
one worker per method family. The deliverable of the whole exercise is a comparison table: strengths,
weaknesses, cost, trustable regime, and what kind of error statement each method can honestly make.
**The goal is NOT the best possible number. The goal is an honest, quantitative characterisation of
what each method can and cannot do.** A method that fails informatively is a good result. A serious,
real attempt to compute the quantity with your method is expected, not a literature essay.

## 1. The model (fixed conventions — do not change)

    H = - sum_{<x,y>} ( |x><y| + |y><x| ) + sum_x v_x |x><x|      on l^2(Z^2)

* nearest-neighbour hopping amplitude 1, sign as shown (kinetic band [-4,4], k=0 at the bottom).
* v_x iid **uniform on [-W/2, W/2]** (variance W^2/12). ||H|| <= 4 + W/2.
* hbar = 1.
* Secondary distributions (ONLY if your method needs/prefers them; always say which one you used and
  keep variance W^2/12): gaussian N(0, W^2/12); cauchy (Lloyd) with half-width W/2;
  bernoulli +-W/(2 sqrt 3).

Box: Lambda_R = { x in Z^2 : |x|_inf <= R }, side 2R+1, |Lambda_R| = (2R+1)^2.

Initial states
* **A (primary):** rho0 = |0><0| (particle on the centre site).
* B (optional): rho0 = 1_{Lambda_R} / |Lambda_R| (maximally mixed on the box).
* C (optional): pure state psi0(x) ∝ cos(pi x1/(2R+2)) cos(pi x2/(2R+2)) on the box (free-box ground state).

Observable (the **quantity of interest**):

    P_esc(t; W, R) = 1 - E[ sum_{x in Lambda_R} <x| e^{-itH} rho0 e^{itH} |x> ]

i.e. the disorder-averaged probability that the particle is found outside the box at time t.
R = 0 is 1 minus the averaged return probability.

Useful exact facts:
* W = 0: <x|e^{-itH}|0> = i^{x1+x2} J_{x1}(2t) J_{x2}(2t); so P_in for init A is
  [ sum_{|j|<=R} J_j(2t)^2 ]^2.
* t -> infinity (a.s. pure point non-degenerate spectrum): P_in(inf) = E sum_E |<psi_E|psi0>|^2
  sum_{x in box} |psi_E(x)|^2 (eigenfunction correlator). In 2D all states are believed localised for
  any W > 0, but the localisation length grows like exp(c/W^2) at small W, so P_esc(inf) < 1 always but
  is astronomically close to 1 for W = 1, 2 at the box sizes below.
* e^{-itH} delta_0 = sum_k c_k(t) T_k(H/a) delta_0 with a >= ||H||, and polynomials of H are strictly
  local: no finite-volume error if the domain is big enough for the polynomial degree
  (see `bench/common/anderson.py`).

## 2. Parameter grid

* W in {1, 2, 4, 8, 16}
* R in {0, 3, 10}
* init A (B, C optional)
* core times t in {0.25, 0.5, 1, 2, 4, 8, 16, 32, 64}; extended {128, 256, inf}.

Cover whatever part of the grid your method can naturally reach, and **find and document the edge of
where it stops working** (in t, W, R, accuracy). Understanding > coverage. If your method only makes
sense on a sub-grid (e.g. only large W, or only short t), do that sub-grid well and say why.

## 3. Shared resources

* Python env: `ROOT/bench/.venv/bin/python` (numpy, scipy, matplotlib, sympy, mpmath, numba, pandas,
  python-flint for ball arithmetic). Add packages with
  `uv pip install --python ROOT/bench/.venv/bin/python <pkg>` if you really need them. Julia is installed.
* `ROOT/bench/common/anderson.py` — small, tested reference implementation (sampling the potential,
  initial states, exact-locality Chebyshev propagation, Hoeffding / empirical-Bernstein half-widths,
  finite-domain ED for t = inf). Import it for cross-checks. Do NOT edit it.
* `ROOT/bench/reference/reference_v0.csv` — quick Monte-Carlo reference (init A, N = 200 samples,
  core times; being produced as you start; statistical error ~ 1e-2). A higher-quality reference
  `ROOT/bench/reference/reference.csv` is being produced by the M01 worker and will appear later.
  If you need a reference value that is not there, compute it yourself with `anderson.py` at small N.

## 4. COMPUTE RULES (hard constraints — shared 12-core / 30 GB workstation, many workers at once)

* At most **ONE compute process at a time, single-threaded**: set
  `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1` and prefix every
  compute command with `nice -n 19`.
* **<= 2 GB RAM** per worker. Any single run **<= 10 minutes** wall-clock. Total budget
  **~1 CPU-hour** per worker (unless your brief says otherwise).
* No GPUs. Never leave background processes running when you finish.
* If the method needs more than this to reach some regime, DO NOT run it: measure the scaling on small
  instances, extrapolate the cost, and report "this regime would cost X". That extrapolation is itself
  a key deliverable (it is the method's limitation).

## 5. File rules

* Work ONLY inside your own directory `ROOT/bench/methods/<your method id>/`. Do not touch other
  workers' directories, `common/`, `reference/`, or `litdb/`.
* Do not start sub-agents. Do the work yourself.

## 6. Deliverables (in your directory)

1. **Code** — runnable scripts, with a `run.sh` or documented commands that reproduce the numbers.
2. **`results.csv`** with header exactly

       method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes

   * `method` = your method id; `variant` = sub-method/order/approximation level.
   * `t` numeric or `inf`. `P_esc` = your estimate (may be empty for a pure bound).
   * `lo`,`hi` = the interval your method *itself* certifies for the exact P_esc (empty if none).
   * `bound_type` in {`rigorous` (theorem, deterministic), `rigorous-probabilistic` (holds with stated
     confidence, say delta in notes), `a-posteriori-estimate` (computable error indicator, not a proof),
     `heuristic` (order-of-magnitude argument), `none`}.
   * `wall_s` = single-thread wall time for that number (approximate is fine).
3. **`REPORT.md`** with these sections, in this order:
   1. *Method in one paragraph* + canonical references (author, title, year; mark any you are not sure
      exist as "unverified").
   2. *What is computed exactly and what is approximated* — the precise chain of approximations.
   3. *Error control* — what bound/estimate against the exact P_esc the method provides; is it a
      theorem, a-posteriori indicator, or nothing? Be precise and honest. If a rigorous bound is
      possible in principle but you did not implement it, say what it would take.
   4. *Results* — table(s) of your numbers vs the reference; where it agrees, where it fails, and why.
   5. *Complexity* — cost scaling in t, W, R, target accuracy eps; measured timings; extrapolations.
   6. *Trustable regime* — explicit statement, e.g. "t <= 0.8/W to 1e-6, rigorous".
   7. *Strengths / weaknesses / failure modes* — bullet lists.
   8. *Generalisation* — would this extend to other observables of E_t, other lattices, interacting
      many-body lattice systems?
   9. *Open ideas* — anything you noticed that might be new or worth following up (clearly flagged
      as speculation).
4. Optional: plots as PNG (matplotlib, no display needed).

Your final message back must be a <= 25-line summary: what you implemented, the headline numbers,
the trustable regime, the nature of the error bound, and the paths of `REPORT.md` and `results.csv`.

## 7. Standards

* Be rigorous and honest about the status of every statement: theorem / controlled approximation /
  uncontrolled approximation / numerical observation. Never present a heuristic as a bound.
* Validate your implementation against at least one independent check (W = 0 exact formula, tiny
  system exact averaging, or `anderson.py` Monte Carlo) before trusting it, and record the check.
* When you quote the literature, do not invent references. If unsure, say "unverified".

# Plans A and B compared, and the merged first step

> **Status 2026-12-04, later the same day: the merged first week below is withdrawn.** The user's objection: the two-site
> and three-site systems are exactly solvable (the user has the two-site solution), their asymptotics are standard, and
> nothing transfers from them to the north star. Accepted: their role here was verification and the strong-disorder
> theorem, neither of which bears on σ = 2.3. The user's second point (the stochastic-integral series is built from
> contractive Lindblad semigroups whose rate grows with t) was tested the same day: register rows PL-7, PL-8.

2026-12-04. Plan A: `PLAN_A_claude.md`. Plan B: `PLAN_B_astra.md` (astra 6.2, xhigh, written without sight of A).
Checks run for this comparison: `scratch_A/tail_check.py`, `scratch_A/d4_check.py` (single-threaded, about a minute each).

## Where the two plans agree (independently)

- The averaged channel is the compression of a unitary group; its Laplace transform is a Herglotz function; the
  plateau is the atom at zero of a spectral measure; the memory-kernel (Volterra) equation is the exact
  compositional law in time and CH-10 is its recursive form.
- Finite-time or positive-s data bound the atom from one side only. The other side needs new information.
- Perturbation theory around the zero eigenspace of the averaged dilation is singular (no gap). It is regular only
  inside spectrally isolated resonant blocks of individual samples, with the Gaussian integral done after the block
  is diagonalised.
- The resonant dimer is the right first test. Both plans derive the same late-time law,
  p_2(t) = (√π/2) ε e^{ε²} erfc(ε) − ε cos(2Jt + π/4)/(2√(Jt)) + O(t^{−3/2}), and Plan A's sampling at σ = 20, 40
  follows it.
- At σ ≈ 2.3 there is no parametric overlap between a short-time and a long-time expansion; the middle is carried
  by sampling on a time mesh with an explicit error budget.
- Nothing in the register is verified; the first days go to audits on small systems.

## What Plan B has that Plan A missed

1. **The channel has no non-trivial fixed points of its own.** If Φ_t X = X for all t then X commutes with H_g for
   almost every g, hence with every site projector and the hopping: X = 0 in Hilbert–Schmidt class. The
   infinite-time map V*1_{0}(L)V is not a projection, and iterating Φ_{t_0} is the experiment with fresh disorder at
   every step (which diffuses). Plan A's "fixed points = conserved fields" is correct only in the dilation. This is
   the sharpest correction to the fixed-point premise.
2. **Small s is not enough.** The dimer's leading late-time term comes from the threshold at gap 2J, invisible near
   s = 0. The Abel/Cesàro limit and the ordinary limit are different statements; the Tauberian converse needs sign
   and monotonicity hypotheses that are not available. Pointwise control needs regularity of the weighted gap measure
   at every critical frequency.
3. **Launch-site conditioning (its D4).** Integrating out the Gaussian at the origin exactly gives a positive
   one-energy integral for the plateau, A_B = E_D ∫ p_σ(a(E)) w_B(E) dE, and an exact regulated version in infinite
   volume (a Voigt profile). Checked here on six small systems at σ = 2.0 and 2.309 (dimer against closed form;
   trimer, 5-chain, 5 × 5 square with R = 0 and 1 against direct sampling): all agree within 1.2 standard errors,
   and the per-sample standard deviation drops by a factor 2.4–5.3. This is the best new analytic handle in either
   plan and fits "analytic expectation first, sampling as fallback" exactly.
4. A concrete three-region overlap at strong disorder (initial layer in σt, pair layer in Jt, overlap
   ε ≪ Jt ≪ ε^{1/3}, common term √π ε Jt), the shortest-hop coefficient for box escape, and a Lipschitz bound
   |dS_B/dt| ≤ √2 J that prices the sampling mesh.
5. Practicalities of Gaussian references: the Chebyshev radius used for uniform disorder is invalid for an unbounded
   law; blind cells must be frozen before references are generated.
6. Lower odds, argued: at most 1% per analytic route for the full north-star certificate, because even an exact
   plateau gives no time after which the curve stays within 0.01 of it.

## What Plan A has that Plan B does not

- The many-layer picture in log-time and a number for the next order of the strong-disorder plateau
  ((6.0 ± 0.5) ε² at σ = 20, (8.8 ± 1.4) ε² at σ = 40 above 2√π ε; suggests ε² log(1/ε)).
- The constrained-interpolation program (moments at one end, atom and regularity at the other).
- A 1D transfer-operator test bed, and one-day probes of a self-consistently terminated continued fraction and of
  the large-t (Zeno) limit of the stochastic-integral series. Plan B argues against the last two as routes to a
  theorem; they stay as cheap probes only.

## Revisions to Plan A after reading B

- R5 (hybrid certificate for the north star): odds lowered from 40% to about 15%. The plateau part is more
  promising than I rated it (D4), the half-line t ≥ T_tail less.
- F2/§3 wording: "fixed points" means ker L in the dilation, not fixed points of Φ_t.
- F3: the tail entry of the Tauberian dictionary holds only under sign/monotonicity hypotheses.

## Merged first week

| days | work | source |
|---|---|---|
| 1–2 | Dimer audit with enclosures: atom, regulated Abel value at three regulators, oscillation coefficient and sign; re-derive CH-10 and AM-1 on the dimer | B |
| 3–4 | Trimer and five-site chain: plateau integral D4 with enclosures; weighted gap measure and its critical curves; first gap-gradient dephasing bound with a ledger of discarded weight; ε² log(1/ε) coefficient of the 2D return plateau from three-site clusters | B + A |
| 3–5 | 1D half-line cavity recursion for the plateau integral (deterministic), as the exact test bed | B (= A's R4) |
| 5 | Gaussian sampling pilot on easy cells; freeze protocol and blind cells; then generate the reference grid | B + A's stage 0a |
| any | One-day probes: Zeno limit of the stochastic-integral series; terminated continued fraction on the dimer | A |

Go/no-go at the end of the week: the size of the first rigorous remainder on the five-site chain (plateau and
dephasing separately).

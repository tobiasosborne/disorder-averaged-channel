# ft-costs

## Verdict

Verdict table row 4 (REVIEW30 line 10): "4. Positive-measure obstruction and cost comparisons | **CORRECT AFTER REPAIR** | Record the two precise measure obstructions and the sufficient bounds for specified algorithms. The finite-cubature arithmetic completion in (g) makes its in-principle claim effective." Section (g), "§3.4 steps 1-3 and 5" (lines 113 to 121) and "§5 cost and scope" (line 123). Accepted statement 4 (line 147): "Quantitative comparisons. At the stated benchmark the sufficient whole-mode cutoffs, first sufficient elementary Dyson orders, tensor midpoint radii and term counts, one-site perturbation bound, Taylor remainder and passing thousandths in (g) may be recorded for the specific algorithms and tolerances stated there. The proof uses o-truncation (a,b), the cut bound of z-finite-time proof step 6, and p-moments (a), respectively. The Dyson order and dimension-reduction derivations are given directly. The asymptotic operation counts in (g) are for the specified algorithms. The finite-cubature sums and actual work needed to achieve a target with them were not computed."

## Repairs

The arithmetic completion of the finite cubature argument (line 119: rational Taylor enclosures of the bin masses with uniform remainder $(81/2)^{k+1}/(k+1)!$ on $[-9,9]$, a rational interval for $1/\sqrt{2\pi}$, norm of the midpoint matrix at most $4+9w$, spectral Taylor remainder $((4+9w)T)^{k+1}/(k+1)!$, projected squared-norm error at most $2\delta+\delta^2$, "width below 0.01 at both finite horizons if the sums are evaluated. This is a finite prescription and no such numerical enclosure was produced") and the statement of the scope of the algorithmic bounds (line 123: "These statements concern specified bounds and algorithm counts. They supply no measured cost of evaluating cubature, lower bound on computational effort, or guarantee on the growth of the selected Hermite list"). Applied in `ft-costs` (c) item 6 and step $\langle2\rangle5$ of step $\langle1\rangle3$, in (f) and in the remark `Repair.`.

## Gaps

The finite cubature sums ($249372^{1849}$ and $664992^{9409}$ terms) were not evaluated, so no enclosure of width 0.01 at $J|t|=6$ or $16$ results (lines 119 and 127). The escape Taylor coefficients at degrees 30 and 40 were not evaluated (line 121). The small-time lower bound of `o-truncation` (c) "cannot be used to infer a necessary cutoff here" (line 113); nothing is a lower bound on effort. The review does not state which $k$ corresponds to "degree 30 and 40" (the node reads $k=32,42$ from `taylorcost.py`). The dimension-reduction bound is stated in the review (line 117) in one sentence and gives no ANOVA remainder.

## Checked

Line 113: the exact ceilings 9,147,827 at $z=6$ and 456,686,067 at $z=16$ (alternating-series interval for $\pi$ from Machin's identity). Line 115: first passing Dyson orders 132 and 349, "exact factorial tests". Line 117: $L=21,48$ with $6T^{L+1}/(L+1)!<0.001$; the term counts $249372^{1849}$ and $664992^{9409}$; the total radius before arithmetic $0.002+2N/2^{40}$. Line 121: passing thousandths 0.199 (degree 30) and 0.250 (degree 40), "confirmed by directed square roots", and the next thousandths fail. Line 63: `reproduce.sh` verifies "the bridge and Dyson constants, the cubature counts and the Taylor thresholds". Line 123: the operation counts, with $\Theta(T)$ and $\Theta(T^4)$ growth at fixed tolerance (since $m!\le m^m$ and $m!\ge(m/e)^m$).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item F2** (section "F2. Units in the Taylor remainder"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of `ft-costs`.
- Checked by the referee: the referee checked the conversion (sigma |t|)^k [2(4h + sqrt(2k))]^k = [2z(4 + w sqrt(2k))]^k with sigma|t| = wz and wh = 1, the Lagrange remainder |sigma t g|^k/k! for the degree k-2 Taylor polynomial of the cosine, the count |B_10| = 441, and the last passing thousandths 199/1000 at k = 32 and 250/1000 at k = 42 by exact rational bounds on sqrt(2k) (`theory/large_t/reviewT4_scratch/check_t4.py`, item F2: degree 30 passes at 199/1000 and fails at 200/1000, degree 40 passes at 250/1000 and fails at 251/1000).

**Item F3** (section "F3. The half-plane estimate in the one-site perturbation"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of `ft-costs`.
- Checked by the referee: the referee read step 1.1 of `ft-positivity` (each fixed field, each of the two axes, both signs; Duhamel recursion n_j(u) <= int_0^u n_{j-1}) and checked that the bound w|Delta| min(1,u^r/r!) for the Duhamel integrand and the inequality | ||P psi||^2 - ||P phi||^2 | <= 2||psi - phi|| give 2 w|Delta| min(z, z^{r+1}/(r+1)!). No script is cited for this item.

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.

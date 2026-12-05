# Ledger part L

Pieces: (1) paper/campaign4.tex lines 272-396; (2) paper/paper.tex lines 241-254; (3) paper/open.tex, the last three open problems and the last four closed routes; (4) paper/sources.tex, fourth-campaign sentences and table rows; (5) summary/summary.tex, fourth-campaign block and counts; (6) paper/audit-note.tex, last paragraph. Statuses are those of dag.md at the time of writing (checked by `tools/dag.py check`: 508 nodes: 375 accepted, 37 checked, 18 conjecture, 35 open, 26 numerics, 17 input).

## 1. campaign4.tex 272-396: the four fourth-campaign paragraphs and "Sampled evidence"

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| "Each edge of a diamond is a stretch of a diagonal" | a half-plane bounded by a diagonal is built from identical layers; surface Green operator on l^2(Z) obeys a Schur recursion with hopping -J(I+S) | dg-halfplane statement (a) "hopping -J(I+S)" | statement | refereed, recomputed | supported | dg-halfplane is checked. |
| "The exact images of one relaxed ball ... are nested" | images nested, contain the surface of every continuation of the revealed fields | dg-halfplane (c), (d) | statement | refereed, recomputed | supported | Relaxed ball is \lVert 2bg-iI \rVert <= 1. |
| "diameter at most min{1/b, 16J^2 b^-3 (1+b/(8J))^-2(n-1)}" | the half-plane diameter bound | dg-halfplane.tex:33 "c=2J and diam B_n <= min(1/b, 16J^2 b^-3 e^{-2 kappa(n-1)})" with e^kappa = 1+b/(8J) | statement | refereed, recomputed | supported | Holds for n>=1, every E. |
| "unique stationary law, covariant under the shift" | independent Gaussian layers: unique stationary law, shift covariant | dg-halfplane (g) | statement | refereed, recomputed | supported |  |
| "the clean surface has the symbol -2/(z+sqrt(z^2-4c_q^2)), c_q=2J abs(cos(q/2))" | clean-surface symbol | dg-halfplane (h) | statement | refereed, recomputed | supported |  |
| "one layer is not a strict contraction in operator norm for b<=2J" | no strict operator-norm contraction of one layer map on the relaxed class for b<=2J | dg-obstruction.tex:11 (a) | statement | refereed | supported | dg-obstruction (d) says (a) concerns one layer on the relaxed class and is compatible with dg-halfplane. |
| "the hopping has a dense range that is not closed, so that there is no bounded transfer matrix on the full boundary" | dense non-closed range of the hopping I+S | dg-obstruction (b), (c) | statement | refereed | supported |  |
| "four such stretches and four corner rows of three bonds" | the diamond boundary decomposition | dg-corners setup | statement | refereed | supported |  |
| "at distance m from the corners the exterior agrees with the half-plane up to 8Jb^-2(1+b/(8J))^-(4m+1)" | corner comparison | dg-corners.tex:17 (2) | statement | refereed | supported | The comparison needs fields that agree on the half-plane region, r>=1 and 0<=m<=r/2; the prose omits these ranges (a reader's gap, not a contradiction). |
| "number of singular values above epsilon ... at most ceil(log(2/(b eps))/(2 log(1+b/(8J))))" | rank bound across one cut | dg-ranks.tex:7 (1) k_1(eps)=ceil(log(2/(b eps))/(2 kappa)), kappa=log(1+b/(8J)) | statement | refereed | supported | "Whatever the length of the cut and the field": dg-ranks has no length or field dependence in (1). |
| "no bound uniform as b falls to zero is known" | scope of dg-ranks / dg-open | dg-ranks Scope (i); dg-open | remark (Scope) | open | supported |  |
| "sampled ranks around a diamond did not fall with the radius" | sampled ranks | dg-numerics (rank tables) | statement | sampled | supported | Sampled, and the prose says so. |
| "stores the surface in compressed form and verifies its proposals by residuals on the original sparse matrix" | the sweep | dg-sweep statement | statement | refereed | supported |  |
| "for seven fields the stopping radii were 66 to 74 at clock rate 0.1J, 130 at 0.03J and 202 at 0.01J" | stopping radii | dg-sweep; dg-numerics | statement | sampled | supported | Data of seven fields; the radii are outputs of a run, not a theorem. |
| "the enclosures being conditional on a stated model of binary rounding" | rounding model | dg-sweep (conditional clause) | statement | refereed | supported |  |
| "the measured times were 3.07 s and 33.36 s per field" | timings | dg-numerics.tex:31 3.069 s and 33.356 s | file | sampled | supported | Timings, sampled. |
| "against 18.5 s and 207 s for the dense computation of the paragraph before last" | comparison with the earlier computation | dg-numerics.tex:45 "(REPORT51 is often described as dense; its actual source solver is not)"; cp-numerics.tex:26-27 "18.5 ... 207" | file | sampled | differs | The earlier computation is sparse (SuperLU with reused factors), not dense; the node says expressly the description "dense" is wrong. The ratios compare different runs. |
| "dg-cylinder bounds the error of closing a long edge into a cylinder" | cylinder closing error | dg-cylinder statement | statement | refereed | supported |  |
| "dg-circuit gives the same geometry for a product formula in time, with no estimate of ranks" | circuit geometry | dg-circuit Scope | remark (Scope) | refereed | supported |  |
| "All of this concerns fields that were drawn, at positive clock rates" | scope | dg-open; dg-halfplane (b>0) | statement | open | supported |  |
| "on Hilbert-Schmidt operators it is a direct integral of maps B_t(q), each a contraction on L^p ... for every p and continuous in q in norm" | fibre decomposition | fb-fibres statement | statement | refereed | supported |  |
| "Complete positivity appears fibre by fibre as the positivity of a covariance kernel" | CP as kernel positivity | fb-fibres statement | statement | refereed | supported |  |
| "the fibres are not a semigroup in t" | fibres not a semigroup | fb-coherent (g) (lines 51-55); fb-fibres Scope (iii) | statement | refereed | supported, other node | Proved in fb-coherent (g); fb-fibres only records the fact in Scope. |
| "two channels of random translations are at diamond distance two while their fibres differ by at most 2 sqrt(2/N)" | the fibres do not control the diamond norm | fb-diamond statement | statement | refereed | supported |  |
| "M_t = E e^{-itH} is multiplication by g_t(k) and Phi_t(rho) = M_t rho M_t^* + Xi_t(rho), Xi_t completely positive" | mean evolution and decomposition | fb-coherent (a), (b) lines 13-18 | statement | refereed | supported |  |
| "In the fibre q=0 ... abs(g_t(k))^2 is exactly the weight that stays at the incoming momentum, and the rest has a continuous density" | coherent multiplier | fb-coherent (b) | statement | refereed | supported |  |
| "enclosed for 0<=J abs(t)<=7/2 by a computation in integers and fractions that the referee repeated" | enclosure | fb-enclosure; Check remark (referee repeated) | statement | refereed, recomputed | supported | fb-enclosure scope: certified through 7/2. |
| "width at most 0.00953325 through J abs(t)=27/8" | width | fb-enclosure.tex:52 (c2) | statement | refereed, recomputed | supported |  |
| "the supremum is below 0.01 on the whole interval [71/32, 27/8]" | below one percent | fb-enclosure.tex:53 (c3) | statement | refereed, recomputed | supported | The supremum of abs(g_t)^2, which the prose calls "the supremum" of the enclosure of the squared weight; the sentence before it says so. |
| "So after about two hopping times less than one per cent of any plane wave is left unscattered, as far as the enclosure reaches" | reading of (c3) | fb-enclosure.tex:53 | statement | refereed, recomputed | supported | 71/32 = 2.22; "about two" is a rounding. The qualifier "as far as the enclosure reaches" is in the prose. |
| "integrated over the momenta is at most 1.17^2 (1+J abs(t))^-0.074 at all times" | benchmark integral bound | fb-beam.tex:16-18 (b) C<=1.164816<1.17, 2 eta=0.07404834722 | statement | refereed | supported | The exponent 0.074 is below 2 eta, so the stated bound is weaker than the node's and holds. |
| "its mean square over windows of time decays uniformly in the momentum" | window mean | fb-temporal.tex:27 (c) and statement (1) | statement | refereed | supported | Scope remark (fb-temporal.tex:68): the explicit window needed for a mean below 0.01 is very long. |
| "no momentum has an atom in energy" | absence of atoms | fb-temporal statement | statement | refereed | supported |  |
| "the upper limit of sup_k abs(g_t(k)) is at most e^{-w^2/8}, about 0.51" | limsup bound | fb-temporal statement; arithmetic: 2.309^2/8=0.6664, e^-0.6664=0.5135 | statement | refereed | supported | Arithmetic recomputed. |
| "Exponential decay uniform in the momentum is proved for sigma/J>4 sqrt(pi/2) approx 5.01" | strong disorder decay | fb-strong.tex:5-13: w>4 sqrt(pi/2); 4 sqrt(pi/2)=5.0133 | statement | refereed | supported | The hypothesis is written exactly, and "approx 5.01" is a rounding down of 5.0133. |
| "at the benchmark the sum over paths with absolute values is not polynomially bounded" | no majorant bound | fb-majorant.tex:13 | statement | refereed | supported |  |
| "The long-time average of the fibre q=0 exists at every disorder" | existence of the average | fb-plateau.tex:7 (a) | statement | refereed | supported |  |
| "on finite tori, and on the plane under a confinement hypothesis that is proved for sigma/J>=11.249903" | hypothesis (C) proved from z-threshold | fb-plateau.tex:62 "0<h<=1/11.249903 (sigma/J>=11.2499...)" | proof | refereed | supported | The proof is in fb-plateau (e)(i), via z-threshold (c). |
| "its densities at the incoming momentum and at the opposite momentum are equal and exceed the uniform density by at least epsilon(k)^2/(4J^2+sigma^2)" | density comparison | fb-plateau (c), (d) lines 15-21 | statement | refereed | supported |  |
| "The stochastic-integral formula of in-ko, summed over the endpoint with its phase, gives g_t(k) as an entire series with an explicit remainder" | the bridge | fb-bridge statement | statement | refereed | supported | "Entire" means entire in alpha^2, the interpolation parameter. |
| "Sampled kernels are in fb-numerics; an enclosure of the supremum at all times is open" | scope | fb-numerics; fb-open (a) | statement | sampled | supported |  |
| "Populations are mapped to populations by convolution with p_t" | population map | df-transfer.tex:9-13 (b) | statement | refereed | supported | A density wave is an eigenvector of the population map only; the full channel is not (df-transfer Scope (i)). |
| "the return probability is the mean of F over q and the collision probability is the mean of F^2" | identities | df-transfer (c) lines 15-22 | statement | refereed | supported |  |
| "0<=1-F(q,t)<=(2-cos q1-cos q2) M_2(t), and this is sharp" | moment bound | df-transfer (d) lines 24-32 | statement | refereed | supported |  |
| "the escape from a diamond and averages of 1-F over wavevectors of order 1/R bound each other with explicit constants" | two-sided bound | df-transfer (e) lines 34-40 | statement | refereed | supported |  |
| "F(q, .) is the Fourier transform of a probability measure of gaps" | gap law | df-gap.tex:12-28 | statement | refereed | supported |  |
| "averages over a window and over an exponential clock converge at every disorder, to the weight K(q) of the gap zero" | convergence | df-gap statement | statement | refereed | supported |  |
| "K(q) equals the transform of the plateau for almost every q and exceeds it by at most the mass that the plateau lacks" | comparison of K with plateau | df-gap statement | statement | refereed | supported |  |
| "plateau has mass one is equivalent to uniform convergence of F(q,t) in q, and to existence of the limit at every q with continuity at q=0" | equivalence | df-gap statement | statement | refereed | supported |  |
| "existence of the limits alone does not imply it" | counterexamples | df-existence.tex:17 | statement | refereed | supported | The examples have a limit discontinuous at q=0. |
| "At the benchmark F is enclosed on a grid through Jt=4.700 ... F((pi,0),1/J) in [-0.00987,-0.00199]" | grid enclosure | df-grid.tex:23; table line 47 | statement | refereed, recomputed | supported |  |
| "return probability exceeds 7e-16 and the collision probability 6.968e-12, K(q)>7e-16 for every q, K(pi,pi)<0.657116" | floors | df-floors.tex:12, 17, 25 | statement | refereed | supported | The floor 7.4e-16 is computed at df-floors.tex:63. |
| "These floors are positive and tiny: they establish neither that the plateau has mass one nor that a macroscopic fraction is retained" | scope | df-floors.tex:19 and Scope; df-open | remark (Scope) | refereed | supported |  |
| "the sampler of cp-sampler gives unbiased estimators of the transfer function and of two different collision probabilities, with enclosures for the fields that were drawn" | clock-rate estimators | df-clock statement; cp-sampler | statement | refereed | supported |  |
| "for the plateau of a single field no finite set of queries suffices, for the return and the collision as for the escape" | query obstruction | df-queries statement | statement | refereed | supported | Model: iid-field real-value oracle. |
| "At strong disorder the leading correction to F is proportional to 4-2cos q1-2cos q2, with explicit remainders" | strong-disorder expansion | df-strong.tex:12-25 | statement | refereed | supported |  |
| "the author and the referee both judge that the return probability is the quantity for which a statement at all times is nearest" | judgement | df-open remark "Referee's view of leverage" | remark | project record | supported | "Nearest" paraphrases the referee's "prioritizing return"; the author's judgement is not separately quoted in the node. |
| "The owner of the project asked whether the difficulty of the escape curve comes from the wide band of energies ... and from the sharp edge of the box" | history | project memory MEMORY.md (2026-12-05 steer); wp-open scope | file | project record | supported | Recorded as a project fact only. |
| "variance Var_psi(H_0)+sigma^2, H_0=-JA" | energy variance | wp-energy.tex:11-21 | statement | refereed | supported |  |
| "sigma^2 sum abs(psi(x))^4 is the variance of its mean energy from field to field" | smaller quantity | wp-energy statement | statement | refereed | supported |  |
| "for every unit vector psi and every compact detector the averaged expectation converges as t->infinity, at every disorder" | convergence | wp-plateau (c) | statement | refereed | supported |  |
| "finite-time certificates extend to packets with explicit additional terms; no enclosure for a packet was computed" | certificate | wp-certificate statement; wp-numerics | statement | refereed | supported |  |
| "A diagonal detector f changes at a rate of at most 4J times its Lipschitz constant, and sees a resonant pair of sites only through the difference of its values" | detector | wp-detector.tex:11-14, 22-26 | statement | refereed | supported | The mark carries the factor abs(kappa)/(2 omega). |
| "The launch G(E+ib) psi selects the energies within b of E, with an enclosure of its escape for a given field" | selector | wp-selector statement | statement | refereed | supported | "Within b of E" paraphrases the Lorentzian weight. |
| "the obstruction for the plateau of a single field survives the smearing" | smeared query obstruction | wp-queries.tex:15 | statement | refereed | supported |  |
| "sigma/J = Gamma/w ... a shift of all energies cancels from the channel and the averaged weight above the energy -3J is of order w^-2" | continuum family | wp-continuum.tex:15-26 | statement | refereed | supported | Applies to the packet at rest; "lattice form of white noise" is from the remark "Outside the statement" (ii). |
| "that the family has a limit is not proved" | open | wp-continuum; wp-open (d) | remark | open | supported |  |
| "bound of fractional-moment type with explicit constants for abs(E)>=16J, where every launch has less than 2.74e-6 of its averaged weight" | far-energy bound | wp-far.tex:21 (c); proof: 2 exp(-72/2.309^2) = 0.0000027291 | proof | refereed | supported | 2.7291e-6 < 2.74e-6, recomputed. |
| "so that it decides nothing about the curve" | scope | wp-far Scope | remark | refereed | supported |  |
| "On open squares the plateau of the escape from B_10 still grows between sides 41 and 69 for every launch" | sampled growth | wp-numerics.tex:14, 21, 22 | file | sampled | supported | Sampled. |
| "by 0.077(11) for the point launch, 0.028(3) at rest, 0.096(3) band centre" | table | wp-numerics.tex:40, 47 | file | sampled | supported |  |
| "with a smooth detector ... 0.057(8), 0.020(2), 0.067(2)" | table | wp-numerics.tex:48 | file | sampled | supported |  |
| "through Jt=8192 no launch shows a time after which its curve stays within 0.01 of the plateau" | late correction | wp-numerics.tex:104 | file | sampled | supported | No entry is certified; the statement is about samples and the prose says so. |
| "The referee's reading ... is a reading of samples and not a result" | scope | wp-numerics referee remark | remark | sampled | supported |  |
| "wp-open states two targets with smeared states; both are open" | targets | wp-open (a), (b) | statement | open | supported |  |
| "Schmidt spectra ... were sampled at the benchmark" | n-exp3 | n-exp3 (statement) | statement | sampled | supported |  |
| "the entropy ... does not grow with the length of the cut on the patches tested and grows as the height decreases" | sampled trend | n-exp3 tables | file | sampled | supported |  |
| "ranks at tolerance 1e-3 sit at the cap set by the number of sampled fields" | cap | n-exp3 | file | sampled | supported |  |
| "decide nothing about the conjecture tn-rank" | scope | tn-rank (conjecture) | statement | conjecture | supported |  |

## 2. paper.tex 241-254: "After the third and fourth campaigns"

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| "the escape plateau lies in [7.376e-13, 0.999889596108]" | z-table interval | z-table statement | statement | refereed | supported |  |
| "the return plateau in [0.000011643517, 0.43920983]" | z-table interval | z-table statement | statement | refereed | supported |  |
| "upper end 0.434563 for the return from the Abel averages" | fm-return | fm-return statement | statement | refereed, recomputed | supported |  |
| "at finite times 0<=P_10(t)<=0.009961368 for J abs(t)<=4.700" | fc-curve | fc-curve.tex:21 | statement | refereed, recomputed | supported |  |
| "the weight that the averaged evolution leaves in the incoming plane wave is below 0.01, for every momentum, on 71/32<=J abs(t)<=27/8, where its enclosure ends" | fb-enclosure | fb-enclosure.tex:53 (c3) | statement | refereed, recomputed | differs | The enclosure reaches 7/2 (fb-enclosure.tex:103 Scope); 27/8 is where the bound below 0.01 stops (the cell through 217/64 has upper endpoint above 0.01, line 52). |
| "the multiplier of density waves is enclosed on a grid through Jt=4.700" | df-grid | df-grid.tex:23-24 | statement | refereed, recomputed | supported |  |
| "at all times the return probability exceeds 7e-16" | df-floors | df-floors.tex:12 | statement | refereed | supported |  |
| "None of these narrows the plateau of the escape" | the escape interval is that of z-table; nodes above state no new plateau bound | z-table; dag.md | file | owner's reading | supported | Deduction: each listed result is a finite-time bound, a Fourier-space bound, or a return bound; none states a new interval for the escape plateau. |
| "At every positive clock rate the Abel average of the escape of a single field is enclosed by a finite computation" | cp-source | cp-source statement | statement | refereed | supported |  |
| "at clock rate zero no finite set of values of the field determines it" | cp-plateau | cp-plateau statement | statement | refereed | supported | For the finite-query iid-field oracle model. |
| "the sampled plateau still depends on the patch at side 69, for point launches and for smeared ones, with sharp and with smooth detectors" | wp-numerics | wp-numerics.tex:40, 47, 48 | file | sampled | supported | Sampled. |

## 3. open.tex: the last three open problems and the last four closed routes

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| "At a complex energy of height b>0 the exterior of a diamond is forgotten at the rate log(1+b/(8J)) per shell, for every field" | cp-balls and dg-halfplane diameter bound | dg-halfplane (d): diam B_n <= ... (1+b/(8J))^-2(n-1); cp-balls (3) | statement | refereed | differs | The node bounds the diameter by (1+b/(8J))^-2(n-1) per shell, so the decay rate of the diameter is 2 log(1+b/(8J)); log(1+b/(8J)) is the rate of amplitude decay per unit distance (dg-halfplane (5)). |
| "the ranks across a cut are bounded accordingly (dg-ranks)" | rank bound | dg-ranks.tex:7 (1) | statement | refereed | supported |  |
| "No bound that is uniform as b falls to zero is known, for single fields or for the average" | open | dg-open; cp-open; tn-open | statement | open | supported |  |
| "that the averaged network has a bounded Schmidt rank is a conjecture (tn-rank)" | conjecture | tn-rank | statement | conjecture | supported |  |
| "cp-open, dg-open, tn-open and rp-open say what is missing" | open nodes | cp-open, dg-open, tn-open, rp-open | statement | open | supported |  |
| "Fourier modes: whether sup_k abs(g_t(k))^2 stays below 0.01 after J abs(t)=27/8, where its enclosure ends" | open (a) | fb-open (a); fb-enclosure.tex:52 | statement | open | differs | fb-open (a) says the certified enclosure ends at J abs(t)=7/2, with width at most 0.00953325 through 27/8; the bound below 0.01 stops at 27/8. The prose conflates the two. |
| "and whether it decays at all (fb-open)" | open (b) | fb-open (b) | statement | open | supported | Refers to the instantaneous supremum at the benchmark. |
| "whether the plateau has mass one, whether a macroscopic fraction ... retained, enclosure of the return probability to within 0.01 at all times (df-open)" | open | df-open | statement | open | supported |  |
| "Smeared states: enclosure to within 0.01 at all times of the return probability of a Gaussian packet, or of the escape of a packet at rest seen by a smooth detector" | open (a), (b) | wp-open (a), (b) | statement | open | supported |  |
| "whether the lattice family sigma/J=Gamma/w has a continuum limit as a channel" | open (d) | wp-open (d) | statement | open | supported |  |
| "The plateau of one field from finitely many of its values: ... plateau weight of a finite set, the plateau of the return and the limiting collision probability of a single field are not determined, for point launches and for packets" | queries | cp-plateau; df-queries; wp-queries.tex:15 | statement | refereed | supported | Finite adaptive queries, iid-field oracle. |
| "This closes certificates field by field at clock rate zero; it says nothing against a statement about the average" | scope | cp-plateau; wp-open (g) | remark | refereed | supported |  |
| "Positivity for the escape: no positive representation of the kind that gives two-sided intervals from moments or Abel averages (ft-positivity, fm-positivity, fc-hankel)" | obstruction | ft-positivity; fm-positivity; fc-hankel | statement | refereed, recomputed | supported | fc-hankel: no positive Laplace or Stieltjes representation near zero. |
| "the return probability and the multipliers of density waves have one (df-gap)" | positive representation | df-gap (gap law) | statement | refereed | supported |  |
| "The sum over paths with absolute values does not bound the mean evolution at sigma/J=2.309 (fb-majorant)" | majorant | fb-majorant.tex:13 | statement | refereed | supported |  |
| "the block test does not contract there for any radius up to 19 (zb-obstruction)" | block test | zb-obstruction.tex:27 "2.309 & 0-19 & 1.125043 & 30.945787" | statement | refereed | supported |  |
| "grouping pivots with a constant weight diverges already near sigma/J=10 (zb-grouped)" | grouped pivots | zb-grouped statement | statement | refereed | supported | Relies on the literature bound of in-saw2 (Jensen). |
| "A local dimension linear in sigma t suffices for the dilated wave, and no bound uniform over superpositions of dwells holds (tn-bases)" | bases | tn-bases statement; tn-dilation | statement | refereed | supported, other node | The sufficiency is tn-dilation; the non-uniformity is tn-bases. |
| "on a fixed patch the occupation outside any fixed number of collective modes grows at least linearly in sigma t (cg-obstruction)" | obstruction | cg-obstruction statement | statement | refereed | supported | Fixed finite connected patch at large t; constants depend on the patch (Scope (i)). |
| "the radial network and the recombined blocks were less accurate than sampling at equal cost in the tests that were run (rp-numerics, fm-numerics)" | sampled comparison | rp-numerics (data-do-not-show remark line 142); fm-numerics | file | sampled | supported | Sampled; the nodes say no certified error. |
| "This is a record of what was tried and of one lower bound, not a proof that no network can work" | scope | cg-open Scope | remark | open | supported |  |

## 4. sources.tex: the fourth campaign

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| "The fourth campaign, on 5 December 2026" | date | theory/large_t/CAMPAIGN4.md; consolidation/STATUS_CHANGES.md | file | project record | supported |  |
| "both models as authors" | authors | theory/large_t/CAMPAIGN4.md | file | project record | supported | gpt-6.2-sol for cx, qm, zb, mm, tt, cg, dg, df, wp; astra for the others. |
| "each report was refereed in one round by the model that had not written it" | rounds | theory/large_t/REVIEW36-55 | file | project record | supported |  |
| "One report, EXP3.md, holds sampled measurements and was not refereed" | EXP3 | n-exp3 (numerics); theory/large_t/EXP3.md | file | project record | supported |  |
| "Three further referee reports, REVIEW_T6a to T6c ... groups js, ko, qm, ts, zb and cx / tn and sp / mm" | T6 groups | theory/large_t/REVIEW_T6a-c.md; audit sections "After REVIEW_T6" | file | project record | supported |  |
| "seven statements (js-cap, ts-crossing, qm-early, tn-bases, sp-stationary, sp-words, mm-spatial)" | list | consolidation/STATUS_CHANGES.md:15-22 | file | project record | supported | qm-early's T6a change is a scope sentence only. |
| "consolidation/STATUS_CHANGES.md records each" | file | consolidation/STATUS_CHANGES.md | file | project record | supported |  |
| rows js, cx, fc, qm, ko, ts, zb, tn, sp, mm, fm, tt, rp, cg, cp, dg, fb, df, wp (REPORT36-55 except 44) | report/referee numbers for the nineteen prefixes | theory/large_t file listing; CAMPAIGN4.md | file | project record | supported | Author sol marked for cx, qm, zb, mm, tt, cg, dg, df, wp; T6a referee astra, T6b sol, T6c astra as in the table. |
| rows ts, tn, sp: REVIEW_T6a, T6b, T6b | assignment | audit sections "After REVIEW_T6" | file | project record | supported |  |
| "The audits of the groups fc, fm, tt, rp, cg, ..." | the groups without T6 | audit Counts per prefix | file | project record | supported | See piece 6. |

## 5. summary.tex: the fourth-campaign block and the counts

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| "R17: On open strips of every width W>=2, at every disorder, loglog(J T_f(d))/log d -> 1/2" | ts-crossing (c) | ts-crossing.tex:44-47 | statement | refereed | supported | W>=2 integer, h>0 arbitrary. |
| "the scale sqrt d of R12 holds on strips up to a factor of order log d" | scope | ts-crossing.tex:53 | statement | refereed | supported | Sharp sqrt d not proved. |
| "On the chain the profile of R12 is proved for ordinary windows with the error 30(d-1)^-1/20000" | cx-ordinary | cx-ordinary (a) | statement | refereed | supported | For d>=D_*(h,p,P), xi in [p,P]. |
| "On the lattice the existence of the spatial rate is reduced, for l>=10^7, to one integral estimate that is not proved" | js-criterion | js-criterion.tex:5 (hypothesis (1) not proved) | statement | refereed | supported |  |
| "three inferences towards it are refuted" | js-cap, js-entropy, js-quarter | js-cap (a); js-entropy setting (finite local counterexample); js-quarter (a) | statement | refereed | supported | Each is a local counterexample or a lower bound on a rate. |
| "A pivot on blocks lowers the certified threshold of R9 to sigma/J>=11.135 (to 11.110 with a bound from a preprint)" | zb-threshold | zb-threshold.tex:7, 13 | statement | refereed, recomputed | supported | 11.135 uses the published bound mu_SAW<=2.662343, 11.110 the preprint mu_SAW<=2.6586513. |
| "the block test does not contract at the benchmark for any radius up to 19" | zb-obstruction | zb-obstruction.tex:27 | statement | refereed | supported |  |
| "R18: 0<=P_10(t)<=0.009961368 for J abs(t)<=4.700, ceilings 0.024268878 through 5 and 0.198652972 through 6" | fc-curve | fc-curve.tex:12, 18, 21 | statement | refereed, recomputed | supported |  |
| "the referee replayed the largest computation" | fc-curve Check | fc-curve.tex:68 (scalar replay of the author's script) | remark (Check) | refereed, recomputed | supported | The replay named in the node is of the author's script in a staged copy. |
| "A certificate ... cannot give a ceiling below 0.014545770 at J abs(t)=6" | fc-relaxation (c) | fc-relaxation.tex:23 "at least 0.014545770 for the stop 17/8" | statement | refereed | differs | The bound holds for a prefix ending at 17/8 with exact masses at 17/8; the prose omits the stop. |
| "the escape has no positive Laplace or Stieltjes representation near zero" | fc-hankel | fc-hankel statement | statement | refereed, recomputed | supported |  |
| "R19: diameter at most 4 norm(Gamma)^2 b^-3 (1+b/(8J))^-2(n-1) after n shells, whatever the fields outside" | cp-balls | cp-balls (diameter lines) | statement | refereed | supported | For diamonds with norm(Gamma); campaign4 states the half-plane constant 16J^2 (norm Gamma = 2J). cp-balls has hypothesis b<J (audit correction). |
| "With an oracle for the field ... an exact sample of the landing site on the infinite lattice at any positive clock rate after finitely many queries" | cp-source, cp-sampler | cp-sampler.tex:11, 53 | statement | refereed | supported | Almost sure finiteness in cp-sampler; the oracle model is in cp-sampler line 11. |
| "enclosures for single fields that the referee verified in directed rounding" | cp-certificate | cp-certificate.tex:74 | remark (Check) | refereed | supported |  |
| "At clock rate zero no algorithm that reads finitely many values ... reproduces the plateau weight of a finite set whose mean weight is positive" | cp-plateau | cp-plateau statement | statement | refereed | supported |  |
| "On diagonals the same recursion lives on one fixed space, with a unique stationary law" | dg-halfplane (g) | dg-halfplane (g) | statement | refereed, recomputed | supported |  |
| "number of singular values above epsilon across a cut at most ceil(log(2/(b eps))/(2 log(1+b/(8J)))) for every field and length; nothing is uniform as b->0" | dg-ranks | dg-ranks.tex:7 (1); Scope | statement | refereed | supported |  |
| "the average over the disorder is still sampled" | scope | dg-open; cp-open | statement | open | supported |  |
| "R20: The averaged evolution is a unitary evolution with one conserved Gaussian coordinate per site" | tn-dilation | tn-dilation statement | statement | refereed | supported |  |
| "Its wave is within an explicit distance of a product with an empty exterior across the diamond of radius r" | tt-diamond | tt-diamond statement | statement | refereed | supported |  |
| "the pair of paths remembers exactly the two positions and the difference of the two dwell profiles" | mm-register | mm-register statement | statement | refereed | supported |  |
| "the best Gaussian frame for truncating the oscillators is explicit" | cg-optimum | cg-optimum statement | statement | refereed | supported |  |
| "the local dimension that is known to suffice grows linearly in sigma t" | tn-bases, tn-dilation | tn-bases statement | statement | refereed | supported, other node | See piece 3. |
| "on a fixed patch the occupation outside any m modes grows at least linearly in sigma t in every Gaussian frame" | cg-obstruction | cg-obstruction statement; Scope (i) | statement | refereed | supported | Fixed finite patch, large t. |
| "the truncated networks that were run have no certified error, and no advantage over sampling at equal cost was found" | rp-numerics, fm-numerics, cg-open | rp-numerics.tex:142 "no certified error"; cg-open (a) | file | sampled | supported |  |
| "R21: The channel is a direct integral over q of contractions; E e^{-itH} is multiplication by g_t(k); abs(g_t(k))^2 is the weight left at the incoming momentum" | fb-fibres, fb-coherent | fb-fibres; fb-coherent (b) | statement | refereed | supported |  |
| "sup_k abs(g_t(k))^2 is enclosed to within 0.00953325 for J abs(t)<=27/8 and is below 0.01 on [71/32, 27/8]" | fb-enclosure | fb-enclosure.tex:52-53 | statement | refereed, recomputed | supported |  |
| "weight integrated over k is at most 1.17^2 (1+J abs(t))^-0.074" | fb-beam | fb-beam.tex:16-18 | statement | refereed | supported |  |
| "limsup_t sup_k abs(g_t(k)) <= e^{-(sigma/J)^2/8}, approx 0.51" | fb-temporal | fb-temporal statement | statement | refereed | supported | 0.5135 at 2.309. |
| "exponential decay uniform in k is proved for sigma/J>5.01" | fb-strong | fb-strong.tex:5-13: w>4 sqrt(pi/2)=5.0133 | statement | refereed | differs | The hypothesis is w>5.0133; the summary's 5.01 would include 5.011, which is not covered. |
| "F(q,t)=sum_x e^{-iq.x} p_t(x), the Fourier transform in time of a probability measure of gaps; its time averages converge at every disorder" | df-gap | df-gap.tex:12-28 | statement | refereed | supported |  |
| "the plateau has mass one iff the limit of F exists at every q and is continuous at q=0" | df-gap | df-gap statement | statement | refereed | supported |  |
| "F is enclosed on a grid through Jt=4.700" | df-grid | df-grid.tex:23-24 | statement | refereed, recomputed | supported |  |
| "At all times the return probability exceeds 7e-16" | df-floors | df-floors.tex:12 | statement | refereed | supported |  |
| "R22: variance Var_psi(H_0)+sigma^2" | wp-energy | wp-energy.tex:11-21 | statement | refereed | supported |  |
| "for every unit vector and every compact detector the averaged expectation converges ... with no time average, at every disorder" | wp-plateau | wp-plateau (c) | statement | refereed | supported |  |
| "explicit localisation bound holds for abs(E)>=16J, where every launch has less than 2.74e-6 of its weight" | wp-far | wp-far.tex:21, 57 | statement | refereed | supported | 2.7291e-6. |
| "Sampled on open squares of side 41 to 69, the plateau of the escape from B_10 still grows with the patch for point launches, packets at rest and at the band centre, with a sharp and with a smooth detector" | wp-numerics | wp-numerics.tex:40, 47, 48 | file | sampled | supported |  |
| "R23: Of the four claims about the interpolation family left as a draft, three are false as stated and one holds for the two-hop bond walk only" | ko-inner, ko-walk, ko-plateau, ko-bridge | ko-open; the four ko nodes | statement | refereed | supported | The ko nodes are accepted; the claims in original form stay in x-pl-ko-open (open). |
| "new criteria and bounds for the quantum capacity of the plateau, which is still not decided at intermediate disorder" | qm-tangent, qm-blocks, qm-early | qm-open | statement | refereed | supported |  |
| "stationary phase does not select an isolated trajectory" | sp-words, sp-stationary | sp-stationary statement | statement | refereed | supported |  |
| "intervals for the Abel average of the return probability at clock rates J, 0.3J, 0.1J" | fm-return | fm-return statement | statement | refereed, recomputed | supported |  |
| "Of the 508 results in the record, 412 have this status; for 37 of them an identity, a constant or a certificate was reproduced" | counts | tools/dag.py check: "508 nodes: 375 accepted, 37 checked, ..." | file | project record | supported | 412 = 375+37, recomputed. |
| "The record lists fourteen open problems" | count | paper/open.tex | file | project record | supported | Fourteen items counted in the Open problems list. |
| "Fourteen routes are recorded as closed" | count | paper/open.tex | file | project record | supported | Fourteen items counted. |
| "prints all 508 results" | count | dag.md; tools/dag.py check | file | project record | supported |  |

## 6. audit-note.tex: "The fourth campaign"

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| "nineteen reports (36 to 43 and 45 to 55)" | numbering | theory/large_t file listing | file | project record | supported | 8 + 11 = 19. |
| "the nineteen audits corrected 15 passages" | total severity A | consolidation/audit/<prefix>.md Counts: mm 3, cg 3, fm 2, rp 1, cp 1, fb 2, df 1, wp 2 | file | project record | supported | 3+3+2+1+1+2+1+2 = 15 recomputed. |
| "three in mm ... mm-forgetting, mm-cutoffs" | mm | consolidation/audit/mm.md | file | project record | supported |  |
| "three in cg ... cg-gram, cg-optimum, cg-volume" | cg | consolidation/audit/cg.md | file | project record | supported |  |
| "two in fm (fm-tree, fm-open)" | fm | consolidation/audit/fm.md | file | project record | supported |  |
| "one in rp (rp-residual)" | rp | consolidation/audit/rp.md | file | project record | supported |  |
| "one in cp (a missing hypothesis b<J, cp-balls)" | cp | consolidation/audit/cp.md | file | project record | supported |  |
| "two in fb ... fb-temporal" | fb | consolidation/audit/fb.md | file | project record | supported |  |
| "one in df (a digit of the table of df-grid)" | df | consolidation/audit/df.md | file | project record | supported |  |
| "two in wp (wp-certificate, wp-far)" | wp | consolidation/audit/wp.md | file | project record | supported |  |
| "REVIEW_T6a to T6c ... found seven statements that needed correction" | T6 | consolidation/STATUS_CHANGES.md:15-22 | file | project record | supported |  |
| "in the other ten groups the audits found no new mathematics among the supplied steps" | other groups | consolidation/audit/{fc,fm,tt,rp,cg,cp,dg,fb,df,wp}.md "Supplied passages" and "Owner's decisions" | file | project record | supported | The ten groups not read by T6 are fc, fm, tt, rp, cg, cp, dg, fb, df, wp. |
| "The prose of the fourth campaign was read against the node files by three further agents, which wrote the parts J, K and L" | ledger | paper/ledger/J.md, K.md; this file | file | project record | supported | Parts J and K exist; L is this file. |

## Not supported

1. summary.tex R21, "exponential decay uniform in k is proved for sigma/J>5.01" (differs). fb-strong.tex:5-13 requires w=sigma/J>4 sqrt(pi/2)=5.0133. Replacement: "exponential decay uniform in k is proved for sigma/J>4 sqrt(pi/2), about 5.0133".
2. summary.tex R18, "cannot give a ceiling below 0.014545770 at J abs(t)=6" (differs). fc-relaxation.tex:23: the bound "is at least 0.014545770 for the stop 17/8" (exact masses at 17/8, doubling a coordinate bound). Replacement: "doubles a bound for one coordinate, cannot give a ceiling below 0.014545770 at J abs(t)=6 when it starts from the exact shell masses at J abs(t)=17/8".
3. campaign4.tex, dg paragraph, "against 18.5 s and 207 s for the dense computation of the paragraph before last" (differs). dg-numerics.tex:45: "REPORT51 is often described as dense; its actual source solver is not"; the baseline is a sparse solver with reused factors (cp-numerics.tex:26-27). Replacement: "against 18.5 s and 207 s (sampled timings on different runs) for the sparse-solver computation of the paragraph before last".
4. open.tex, limit of zero clock rate, "forgotten at the rate log(1+b/(8J)) per shell" (differs). dg-halfplane (d) and cp-balls (3): the diameter after n shells is at most 16J^2 b^-3 (1+b/(8J))^-2(n-1) (4 norm(Gamma)^2 b^-3 in cp-balls). Replacement: "the images of the exterior after n shells have diameter at most 4 norm(Gamma)^2 b^-3 (1+b/(8J))^-2(n-1), for every field".
5. paper.tex 241-254, "below 0.01 ... on 71/32<=J abs(t)<=27/8, where its enclosure ends" (differs). fb-enclosure.tex:52 and :103: the enclosure reaches J abs(t)=7/2; the upper endpoint exceeds 0.01 on the cell through 217/64. Replacement: "below 0.01, for every momentum, on 71/32<=J abs(t)<=27/8, beyond which the enclosure, which reaches 7/2, no longer stays below 0.01".
6. open.tex, Fourier modes, "after J abs(t)=27/8, where its enclosure ends" (differs). Same node lines as item 5. Replacement: "after J abs(t)=27/8, beyond which the enclosure, which ends at 7/2, no longer shows it below 0.01".
7. campaign4.tex, fb paragraph, "the fibres are not a semigroup in t (fb-fibres)" (supported, other node): proved in fb-coherent (g), lines 51-55. Replacement citation: "(fb-coherent)".
8. open.tex, tn-bases sentence and summary R20, "local dimension linear in sigma t suffices" (supported, other node): sufficiency is proved in tn-dilation. Replacement citation: "(tn-dilation, tn-bases)".

## Counts

Rows: 180 in all, by piece: campaign4.tex 79, paper.tex 11, open.tex 21, sources.tex 10, summary.tex 46, audit-note.tex 13.

By verdict: supported 171, supported other node 3, differs 6, not found 0, overstated status 0.

By status: refereed 95, refereed recomputed 23, project record 29, sampled 17, open 13, conjecture 2, owner's reading 1, draft 0, literature 0.

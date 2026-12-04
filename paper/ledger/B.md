# Ledger, part B: division "Results" (opening paragraph, seven headline statements, figure captions, "Numerical evidence")

ROOT = `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`; node files are `ROOT/nodes/<id>.tex`.
Status words are those of `dag.md` (accepted = refereed, checked = refereed, recomputed). `b-inputs` is `accepted` again
(`consolidation/STATUS_CHANGES.md`, second row); `consolidation/CLOSURE.md` lists no unproved result under any node cited here,
only literature inputs (`in-*`). Line numbers are those of the node files as they now stand; where I give a single number it is the line of the statement item.

## Opening paragraph

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| Results, "Throughout, h=J/sigma ..." | h=J/sigma, ell=log(1/h), M=1/sqrt(2pi), base=4Mh ell, d=R+1, bar = average over [0,T] | `dictionary-body.tex:88` "base=4Mh ell=sqrt(8/pi) h ell"; `:35` "ordinary (Cesaro) average"; `:49-56` P_R, Q_d, "d=R+1"; `b-bracket.tex:5` "base=4Mh ell" | project record (dictionary) | project record | supported | |
| "The margin beside each statement gives the range ... and the results whose proofs make it up" | rails list range and proving nodes | the seven `\headlinerail` blocks; ranges checked row by row below | file | project record | supported | |
| "Each statement is the statement of the results named beside it, all of which were accepted by the referee model" | every node in a "Proved in" item has status accepted or checked | `dag.md` rows (all `accepted`; `h-certificate`, `w-congruence`, `b-walk` `checked`); `consolidation/CLOSURE.md` (no unproved dependency; `b-inputs` now accepted) | file | project record | supported | The nodes in the "Open" items (`b-conjectures`, `t-next`) are conjectures, but they sit in "Open", not in "Proved in". Several nodes rest on literature inputs (`in-fm`, `in-rage`, ...), which the sentence does not mention. |
| "None has been checked by a human." | no status confirmed by a human | `CLAUDE.md` "No status has been confirmed by a human" | file | project record | supported | |

## First statement: The plateau

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| rail, Applies | h->0, d fixed | `s-coefficient.tex:5` "For every fixed integer d>=1 ... h downarrow 0" | statement | refereed | supported | |
| rail, Proved in | s-series, s-distance, s-coefficient | `dag.md`: all accepted | file | project record | supported | |
| rail, Not covered | d growing with 1/h is not covered by this statement; see fourth and fifth | `s-coefficient.tex:5` fixed d; `w-window.tex:12` d up to ell^{1/1000}; `b-bracket.tex:5` d->infty at fixed h | statement | refereed | supported | owner's remark about scope. |
| P_R(infty), "For every disorder the window average converges as T->infty to P_R(infty)=1-sum_{x in B_R} Pi_xo" | convergence of the Cesaro average of the escape, at every disorder, to 1 - sum of plateaux over B_R | `s-series.tex:7-10` "Both the Cesaro average ... converge ... to Pi_xo ... P_R(infty)=1-sum_{x in B_R}Pi_xo. This holds at every disorder strength" | statement (a) | refereed | supported | The node states convergence of the population p_t(x) at each x and defines P_R(infty) by the display; P-bar_R = 1 - finite sum of window averages by conservation of mass, so the escape statement follows. |
| "For every fixed d>=1, as h->0, P_{d-1}(infty)=4 C_d h^d ell^{d-1}[1+O_d(ell^{-1/4})]" | square escape plateau asymptotic with relative error ell^{-1/4}, d fixed | `s-coefficient.tex:11` "P_{d-1}(infty)=4C_d h^d ell^{d-1}[1+O_d(ell^{-1/4})]"; `:5` "every fixed integer d>=1, R=d-1" | statement | refereed | supported | It is the square P_{d-1}, as in the node. |
| C_d = 2^{d-1} pi/((2pi)^{d/2} sqrt(d+1)) . (1/d!) sum_{j=0}^{floor(d/2)} (-1)^j binom(d,j) (d-2j)^{d-1} | closed form of C_d | `s-coefficient.tex:8-9` same prefactor, 1/d!, j from 0 to floor(d/2), power d-1 | statement (1) | refereed | supported | Compared term by term. |
| "with constants in the error that depend on d" | O_d | `s-coefficient.tex:11` "relative error is O_d(ell^{-1/4}) at fixed d" | statement | refereed | supported | |
| "The four axial sites at distance d carry the leading term, each with the coefficient C_d" | P_{d-1}(infty) = 4 Pi_{(d,0)o} + lower order; each axial path gives C_d | `s-distance.tex:28` "P_R(infty)=4Pi_{(d,0)o}+O_R(h^{d+1}log^d(1/h))"; `s-coefficient.tex:13` "Each of the four axial minimal paths contributes the same coefficient C_d" | statement (e); statement | refereed | supported | `s-distance.tex:31` says it "does not identify the coefficient with four bare path integrals"; the identification of the coefficient is `s-coefficient`. |
| "C_d = sqrt(3pi/8)(8/pi)^{d/2} d^{-2}(1-13/(20d)+O(d^{-2})) as d->infty" | large-d expansion of C_d | `s-coefficient.tex:21-22` "C_d=sqrt(3pi/8)(sqrt(8/pi))^d/d^2(1-13/(20d)+O(d^{-2}))" | statement, "Iterated limit" paragraph | refereed | supported | (sqrt(8/pi))^d=(8/pi)^{d/2}. The node calls it an iterated limit; the paper's reading ("about the numbers C_d, that is, the limit h->0 taken first") is the same. `reviews/s-coefficient.md` may mark this display as judged rather than refereed as a theorem; I did not reread the review. |

## Second statement: Confinement

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| rail, Applies | sigma/J >= 11.85 | `h-certificate.tex:34` "this holds for every sigma/J>=11.85 (take the last row)"; `h-spatial.tex:5` "nu<1, which holds for sigma/J>=11.85" | statement (c) | refereed, recomputed | supported | |
| rail, Proved in | h-criterion, h-certificate, h-spatial | `dag.md`: accepted, checked, accepted | file | project record | supported | |
| rail, "the earlier threshold 17.40 in s-threshold" | sufficient ratio 17.40 | `s-threshold.tex:9` "sigma/J>=17.40 is sufficient for a_s mu_SAW<1" | statement (b) | refereed, recomputed | supported | |
| rail, "the earlier threshold 17.40 in ... s-rate" | s-rate holds the threshold 17.40 | `s-rate.tex` has no 17.40; `s-rate.tex:20-21` (c) gives bounds for admissible (s,theta) and "at sigma/J=21 the certified tilt gives 0.3577"; 17.40 occurs in `s-threshold.tex:9` and `s-remainder.tex:64` | statement | refereed | not found | In `s-rate` the number is 21, not 17.40. |
| rail, Limit of the method: "cannot reach sigma/J=8: h-obstruction" | no verification at sigma/J=8 | `h-obstruction.tex:13` "(3) cannot be verified at sigma/J=8 with s=6/7: the certified loss is at most 1/2<.609782"; `:31` "not a necessity theorem for the physical Hamiltonian or even for (1) with different weights" | statement; remark Scope | refereed | differs | Node: the verification (3) of `h-certificate`, with s=6/7 and the stated contraction target, cannot hold at 8. The paper's "the method cannot reach 8" is wider. |
| "For every sigma/J >= 11.85 there are explicit numbers nu<1 and U, functions of h given in h-spatial" | nu, U explicit in h | `h-spatial.tex:5` "nu=mu alpha(h)<1"; `:17` "U=4rho(0)Gamma_h S(4h+1)+4" | statement (c) | refereed | supported | |
| "sup_t P_R(t) <= U nu^{d/2} for every R>=0, d=R+1" | time-uniform escape bound, exponent d/2 | `h-spatial.tex:15-17` "sup_t P_R(t)<=U e^{-theta d/2}", theta=-log nu, so e^{-theta d/2}=nu^{d/2}; `:5` "L>=0, R>=0, d=R+1" | statement (c) | refereed | supported | Arithmetic: e^{-theta d/2}=(e^{-theta})^{d/2}=nu^{d/2}. The quantity is the square escape P_R. |
| "on the lattice and on every finite patch" | | `h-spatial.tex:19` "The same holds on every finite patch" | statement (c) | refereed | supported | |
| "the spectral measure of the origin is pure point throughout this range" | | `h-spatial.tex:19` "the infinite-volume root measure is pure point throughout this range" | statement (c) | refereed | supported | The node's Scope remark (`:39`) says the sentence on pure point type is a consequence stated in the report and the justification is the referee's reading. |
| "nu = mu alpha(h) with mu=2.693851 and alpha(h) the edge weight of the certificate h-certificate" | | `h-spatial.tex:5` "let mu=2.693851 and suppose nu=mu alpha(h)<1"; `h-certificate.tex:20-21` "edge weight alpha(h)=ch^s[1-(1-Lambda)r^{2(1-s)}]" (4); `s-threshold.tex:7` mu_SAW<=2.693851 | statement | refereed, recomputed | supported | |
| "The certificate is a finite computation in exact arithmetic, rerun by the referee; no sampling enters." | | `h-certificate.tex:69` "Every inequality of the table is an exact integer computation ..., reproduced by the referee"; `:60` "do not estimate any random input"; `:3` provenance "exact integer finite sums, not sampling" | remark Check; proof step <2>3; provenance | refereed, recomputed | supported | Not in the statement. The same remark records that the margin at 11.85 is 2.6e-7 and that outward rounding is used. |

## Third statement: The time law at fixed distance

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| rail, Applies | h->0; d and tau fixed | `l-axial.tex:8` "fixed d>=2 and fixed finite tau"; error symbols O_{d,tau} as h->0 (`:5`) | statement | refereed | supported | The last sentence of the statement (d=2, JT->infty) is outside "tau fixed"; see its row. |
| rail, Proved in | l-axial, l-volume, l-two, c-log | `dag.md`: all accepted | file | project record | supported | |
| rail, Meaning: "the plateau fraction at window T is V_d(tau)/V_d(infty)" | P-bar_{d-1}(T)/P_{d-1}(infty) -> V_d(tau)/V_d(infty) | `l-axial.tex:8-9` (1); `l-volume.tex:8` "V_d(tau)=V_d(infty) for tau>=d-1 (the plateau volume of s-coefficient (1))"; `s-coefficient.tex:11` | statement | refereed | supported | owner's reading: divide (1) by P_{d-1}(infty)/(4h^dell^{d-1}) = C_d[1+O(ell^{-1/4})] with C_d=k_d V_d(infty); the quotient is V_d(tau)/V_d(infty)+O(ell^{-1/8}). No node states the quotient for the square at fixed d. |
| "Let tau=log(JT)/ell. For fixed d>=2 and fixed real tau, as h->0" | | `l-axial.tex:5` "tau=log a/ell", a=JT; `:8` "fixed d>=2 and fixed finite tau" | statement (a) | refereed | supported | "real"="finite". |
| P-bar_{d-1}(T)/(4h^d ell^{d-1}) = C_d(tau)+O_{d,tau}(ell^{-1/8}) | square escape, window average, additive error | `l-axial.tex:9` (1) "=C_d(tau)+O_{d,tau}(ell^{-1/8})" | statement (a) | refereed | supported | |
| C_d(tau)=k_d V_d(tau), k_d = 2^{d-1} pi (2pi)^{-d/2}(d+1)^{-1/2} | | `l-volume.tex:5` "k_d=2^{d-1}pi(2pi)^{-d/2}(d+1)^{-1/2} and C_d(tau)=k_dV_d(tau)"; `l-axial.tex:5` | statement | refereed | supported | |
| V_d(tau)= volume of {y_0=y_d=0, y_i>=0, \|y_i-y_{i-1}\|<=1, y_i+y_{i-1}<=tau} | height form of the cut volume | `l-volume.tex:5` same set "on every edge"; `:8` (a) identification with the pivot polytope cut by q<tau | statement | refereed | supported | `l-axial` itself defines V_d as the pivot-polytope cut; the height form is `l-volume`. The paper cites both. |
| "The same holds for P_{d-1}(T) without the average." | | `l-axial.tex:12` "The same formula holds instantaneously, with P_{d-1}(T) in place of P-bar" | statement (a) | refereed | supported | |
| "For d=2, along every sequence with h->0 and JT->infty, P-bar_1(T) ~ (4/sqrt3) h^2 log min{JT,1/h}" | | `c-log.tex:36-38` "Along every sequence h downarrow0, JT->infty, P-bar_1(T) ~ (4/sqrt3)h^2 log(min{JT,1/h})" (3) | statement (f) | refereed | supported | Ordinary window, escape from B_1 on the lattice. The node adds that it fixes only the leading logarithm and gives no pointwise-in-time statement. `l-two.tex:17` (c) is weaker (a<=h^{-phi}). |
| rail, Applies "tau fixed" against the d=2 sentence | the d=2 sentence is covered by the rail | `c-log.tex:36` JT->infty along any sequence (so tau need not be fixed) | statement | refereed | differs | The rail restricts to fixed tau; the sentence allows JT->infty with no relation to ell. Replacement: add "(last sentence: every sequence with JT->infty)" to the rail. |
| title "a spline in the logarithm of time" | C_d(tau) is a spline in tau=log(JT)/ell | `l-volume.tex:5` title "integer-knot spline"; (b) "polynomial of degree at most n on each [j,j+1]" | statement (b) | refereed | supported | |

## Fourth statement: The bridge-range law

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| rail, Applies | h<=exp(-e^{10000}); 2<=d<=ell^{1/1000} | `w-window.tex:5` "h_*=exp[-exp(10000)] (so ell>=e^{10000})"; `:12` "0<h<=h_*, 2<=d<=ell^{1/1000}" | statement | refereed | supported | |
| rail, Proved in | w-window, w-congruence, w-upper, w-retained, w-crossing | `w-window.tex:1` header lists w-volume, w-congruence, w-upper, w-retained, ...; `w-crossing.tex:5` | file | project record | supported | statuses accepted; `w-congruence` checked. |
| rail, "the limit law in l-sqrt, g-joint" | source of F(sqrt3 xi/2) | `l-sqrt.tex:5-7` (1); `g-joint.tex:17` "F(sqrt3 xi/2)=1/2, xi~1.41276" | statement | refereed | supported | `g-joint` is stated for d<=10^{-3} log ell (`g-joint.tex:4`), a smaller window than the rail's; `l-sqrt` is the fixed-d scaling (h->0 first). The limit law in the rail's own range is `w-window` (b). |
| rail, Does not extend: "to d=floor(ell/100): w-correction" | | `w-correction.tex:5` "d=floor(ell/100)" | statement | refereed | supported | |
| U_d = h^d ell^{d-1} k_d V_d(infty) | | `w-window.tex:7-8` same | statement | refereed | supported | |
| "Uniformly for 0<h<=exp(-e^{10000}), 2<=d<=ell^{1/1000} and 0<=tau<=d" | range | `w-window.tex:12` "uniformly for 0<h<=h_*, 2<=d<=ell^{1/1000} and 0<=tau=log(JT)/ell<=d" | statement (a) | refereed | supported | |
| \|Q_d(infty)/U_d - 1\| + \|Q-bar_d(T)/U_d - V_d(tau)/V_d(infty)\| <= ell^{-1/20} | half-plane plateau, window average | `w-window.tex:13-15` (1), identical | statement (a) | refereed | supported | Q_d is the half-plane population (`dictionary-body.tex:55`), as in the node. |
| "if d->infty inside this window and log(JT)/(ell sqrt d)->xi>0 then Q-bar_d(T)/Q_d(infty) -> F(sqrt3 xi/2), F(z)=sum_{j in Z}(1-4j^2z^2)e^{-2j^2z^2}" | | `w-window.tex:19-24` (b) f_d(T)=Q-bar_d(T)/Q_d(infty)->F(sqrt3 xi/2), same F | statement (b) | refereed | supported | |
| "the distribution function of the range of a Brownian bridge" | | `w-window.tex:24` "distribution function of the range of a standard Brownian bridge" | statement (b) | refereed | supported | |
| "the first time T_f(d) at which the fraction f in (0,1) is reached satisfies log(JT_f(d))/(ell sqrt d) -> (2/sqrt3) F^{-1}(f)" | | `w-crossing.tex:5-7` (1); `dictionary-body.tex:59` T_f first T with f_d(T)=f | statement | refereed | supported | Same joint window and d->infty. Arithmetic: F(sqrt3 xi/2)=f gives xi=(2/sqrt3)F^{-1}(f). |
| "The square of radius d-1 has four times the plateau asymptotic and the same limiting fraction." | | `w-window.tex:26` "(c) The square of radius R=d-1 (four axial landings) has four times the plateau asymptotic of (2) and the same limiting fraction F(sqrt3 xi/2)" | statement (c) | refereed | supported | |
| "At d=floor(ell/100) the first inequality fails: liminf_{h->0} Q_d(infty)/U_d > 1.0004" | | `w-correction.tex:5-7` "liminf Q_d(infty)/U_d >= exp((log2-gamma-E_1(8))/200) > 1.0004" | statement | refereed | supported | The liminf is the node's. "Fails" is the owner's deduction: liminf>1.0004 and ell^{-1/20}->0, so \|Q/U-1\|<=ell^{-1/20} fails for small h. Recomputed: (0.693147-0.577216-0.0000377)/200=5.79e-4, exp=1.00058>1.0004. The display is one inequality with two terms, so "the first inequality" should read "the first term". The d is outside the window d<=ell^{1/1000}, as the rail says. |
| title "distance growing with the disorder" | d may grow with ell | `w-window.tex:12` d up to ell^{1/1000} | statement | refereed | supported | |

## Figure 1 (caption)

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| Fig. 1 "The fraction of the plateau reached in a window T, against tau/sqrt d." | plotted variable | `paper/figures.tex` `\figtimelaw`: x = tau/sqrt d, y = plateau fraction; `paper/data/spline_d*.dat` header "tau/sqrt(d) V_d(tau)/V_d(inf)" | file | project record | supported | |
| "Grey: the splines V_d(tau)/V_d(infty) of the third statement for d=4, 8, 16, 32" | | `tools/figdata.py:21-45` (midpoint quadrature of the height polytope, d in (4,8,16,32)); data files `paper/data/spline_d{4,8,16,32}.dat` (261 rows); `l-volume.tex:5-8` | file | project record | supported | The third statement states C_d(tau)=k_d V_d(tau) with an additive O(ell^{-1/8}); the plotted ratio is the h->0 limit at fixed d. |
| "Black: their limit, the distribution function of the range of a Brownian bridge" | curve F(sqrt3 xi/2) | `paper/data/bridge_F.dat` header "xi F(sqrt3 xi/2)"; `l-sqrt.tex:5-7`; `w-window.tex:19-24` | file | project record | supported | The curves V_d/V_d(infty) tend to F(sqrt3 xi/2) with xi=tau/sqrt d by `l-sqrt`. |
| "All curves are closed forms evaluated by quadrature; nothing is sampled." | | `tools/figdata.py:1-8` "Closed-form objects only (no disorder, no sampling) ... midpoint rule ... error O(1/N) ... illustrations, not certificates" | file | project record | supported | The quadrature error is not mentioned in the caption. |
| "The median of the limit is at tau/sqrt d = 1.413." | | `g-joint.tex:17` "F(sqrt3 xi/2)=1/2, that is xi~1.41276"; recomputed F(sqrt3 *1.41276/2)=0.49999710 | statement | refereed | supported | 1.41276 rounds to 1.413. |

## Fifth statement: The spatial rate at fixed disorder

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| rail, Applies | h<=exp(-e^{10000}); h fixed, d->infty | `b-bracket.tex:5` "0<h<=exp[-exp(10000)] ... as d->infty at that fixed disorder" | statement | refereed | supported | |
| rail, Proved in | b-bracket, b-upper, b-shell, b-walk, b-lower | `dag.md` b-bracket accepted <- b-upper, b-lower; b-lower <- b-shell, b-walk, b-inputs | file | project record | supported | b-walk is `checked`. |
| rail, Open: "that r_-=r_+ at any fixed h: b-conjectures" | existence of the limit is conjectural | `b-conjectures.tex:8` "(2) The fixed-disorder spatial rate lim -d^{-1}log Q_d(infty) exists for every h in the range, (author's subjective estimate: 70%)" | statement | conjecture | supported | |
| "Let r_-(h)<=r_+(h) be the lower and upper limits of -d^{-1} log Q_d(infty) as d->infty at fixed h" | half-plane quantity, lower and upper limits | `b-bracket.tex:5` same; `dictionary-body.tex:90` | statement | refereed | supported | |
| "For 0<h<=exp(-e^{10000}), with p=ell^{1/8} and m=floor(p): -log base - 20 log ell/(m+2) <= r_- <= r_+ <= -log base + 10/p^2" | | `b-bracket.tex:5,8` (1), identical | statement (a) | refereed | supported | |
| "Hence r_pm(h)-(ell-log ell) -> -log(4M) as h->0" | | `b-bracket.tex:14` (2) "lim_{h downarrow0}[r_pm(h)-(ell-log ell)]=-log(4M)" | statement (c) | refereed | supported | Arithmetic: -log base = ell - log ell - log(4M); both error terms tend to 0. |
| "The enclosure has positive width at every fixed h: the two limits are not shown to agree." | | `b-bracket.tex:11` "(b) The enclosure has width 20 log ell/(m+2)+10/p^2, strictly positive at every fixed h of this range" | statement (b) | refereed | supported | The width of the proved enclosure; no statement that r_-<r_+. |
| title "enclosed, not yet shown to exist" | | as above; `b-conjectures.tex:8` | statement | refereed | supported | |

## Sixth statement: The rate as a function of time

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| rail, Applies | ell>=exp[(100B)^{1000}], B=20+2v+2/u, u<=tau<=v | `t-rate.tex:5-6` "B=20+2 tau_+ +2/tau_-, ... ell>=exp[(100B)^{1000}]" | statement | refereed | supported | tau_-=u, tau_+=v. |
| rail, Proved in | t-rate, t-kernel, t-wall, t-floor, t-chain, t-summation, t-windows | `dag.md`: all accepted | file | project record | supported | |
| rail, Open: "a pointwise-in-time lower bound; a single rate at fixed h: t-next" | | `t-next.tex:5-14` (a) existence of the Abel rate, (b) lower comparison for the instantaneous Q_d(T_d); both unproved | statement | conjecture | supported | |
| "lambda(tau) the top eigenvalue of the kernel (1/2) 1{\|y-y'\|<=1} 1{y+y'<=tau} on y,y'>=0; kappa=-log lambda" | | `t-kernel.tex:4-9` "K(y,y')=1/2 1{\|y-y'\|<=1}1{y+y'<=tau}" on L^2(I), I=[0,min(tau,(tau+1)/2)]; `t-rate.tex:13` "-log lambda(tau)"; `dictionary-body.tex:94` | statement (a) | refereed | supported | owner's reading: the kernel vanishes off I x I, so the eigenvalue on y,y'>=0 is the same. The equivalence is not stated in the node. |
| "Fix 0<u<v and assume the threshold in the margin. Then for every tau in [u,v] the lower and upper limits as d->infty of -(1/d) log Q-bar_d(T_d), JT_d=d e^{tau ell}, and of the corresponding Abel average at width h e^{-tau ell}, lie within ell^{-1/64} of -log base + kappa(tau)" | | `t-rate.tex:5-16` (a) "both the lower and the upper limits ... lie within ell^{-1/64} of -log base - log lambda(tau): -d^{-1}log Q^A_d(h e^{-tau ell}), -d^{-1}log Q-bar_d(T_d), JT_d=d e^{tau ell}" | statement (a) | refereed | supported | At every fixed h with ell above the threshold. The Abel mean time is 1/(2 sigma eta) (`:17-18`, part (b)). |
| "lambda(tau)=tau/pi for 0<tau<=1" | | `t-kernel.tex:12` "(c) For 0<tau<=1, lambda(tau)=tau/pi" | statement (c) | refereed | supported | |
| "lambda is strictly increasing" | | `t-kernel.tex:11` "(b) lambda is continuous and strictly increasing" | statement (b) | refereed | supported | |
| "lambda(tau)->1 as tau->infty" | | `t-wall.tex:13-14` "lambda(tau)>=sinc(pi/L), in particular lambda(tau)->1 as tau->infty" | statement (c) | refereed | supported, other node | In `t-wall`, not `t-kernel` (which has lambda<1). The paper cites both. |
| "for tau >= 2.10^12, kappa(tau)=pi^2/(6(tau/2+a_0+a_1)^2)+O(tau^{-7/2})" | | `t-wall.tex:13-16` "L=tau/2>=10^12 ... -log lambda(tau)=pi^2/(6(L+a_0+a_1)^2)+O(L^{-7/2})" | statement (c) | refereed | supported | L=tau/2>=10^12 is tau>=2.10^12; L^{-7/2}=2^{7/2}tau^{-7/2}, so O(tau^{-7/2}) with a larger constant. |
| "a_0 and a_1 are the limits of the mean overshoot of a walk with uniform steps killed at two kinds of wall (t-wall)" | | `t-wall.tex:5-12` "m_j(x)=E_x X_stop ... a_j=-lim_{x->infty} m_j(x)", wall 0: X_n<0, wall 1: (X_{n-1}+X_n)/2<0, steps uniform on [-1,1] | statement (b) | refereed | supported | "mean overshoot" is the owner's word for -E X_stop. |
| "a_1 = 1/2 (derived by the referee)" | | `t-wall.tex:69` "so a_1=1/2 ... This derivation is the referee's; the report defines a_1 only through (1)" | remark Check | refereed | supported | The paper says it is recorded in the checks and not part of the statement; that is correct. |
| "a_0 ~ 0.297952 (computed, without a certified error)" | | `t-wall.tex:69` "give a_0 ~ 0.297952 ... numerical estimate ... no certified error for the extrapolated digits" | remark Check | refereed | supported | Numerical; the paper labels it. |
| title "an excess that decreases as the window grows" | kappa decreasing in tau | `t-kernel.tex:11` lambda strictly increasing, so kappa=-log lambda strictly decreasing | statement (b) | refereed | supported | owner's reading, one line. |

## Figure 2 (caption)

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| Fig. 2 "The excess rate kappa(tau) of the sixth statement" | plotted quantity kappa=-log lambda | `paper/data/kappa.dat` header "tau kappa ..."; `paper/figures.tex` `\figkappa` | file | project record | supported | |
| "from the top eigenvalue of the height kernel on a grid (a closed form evaluated numerically, no disorder)" | | `tools/figdata.py:47-63` power iteration on a midpoint grid of spacing 1/4000; `kappa.dat`: kappa(1)=1.14460 vs log pi=1.14473; kappa(2)=0.55428 vs `t-wall.tex:71` table 0.5543675 | file | project record | differs | The eigenvalue is computed by a grid; it is not a closed form ("a closed form evaluated numerically" is wrong for lambda), and the grid error (O(1/N), about 1e-4 here) is not mentioned. Replacement: "from the top eigenvalue of the height kernel, computed on a grid (no disorder; an illustration, not a certificate)". |
| "and the leading term of its expansion" | dashed curve 2 pi^2/(3 tau^2) | `t-wall.tex:18` "first two terms are 2pi^2/(3tau^2)-8pi^2(a_0+a_1)/(3tau^3)"; `figures.tex` dashed curve column 3 of kappa.dat | statement (c) | refereed | supported | The expansion is proved for tau>=2.10^12; the curve is drawn for tau in [1.3,12.2] as an illustration, and `t-wall.tex:71` calls the table "checks of the formula's form only". The caption does not say so. |
| "For tau<=1 it is -log(tau/pi) exactly." | | `t-kernel.tex:12` lambda=tau/pi; `t-rate.tex:20` "for 0<tau<=1 it equals log(pi/tau)" | statement | refereed | supported | |
| "By the sixth statement the rate of spatial decay of the window average at JT=d h^{-tau} is within ell^{-1/64} of -log base+kappa(tau)" | | `t-rate.tex:12-17` (a), JT_d=d e^{tau ell}=d h^{-tau} | statement (a) | refereed | supported | The node speaks of the lower and the upper limit as d->infty and requires ell above the threshold; the caption's "rate" hides both. |

## Seventh statement: Bounds at every disorder

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| rail, Applies | every J,sigma>0 | `k-cut.tex:5`, `k-fermi-tail.tex:5`, `k-entropy.tex:5` "J,sigma>0"; `k-plateau.tex:5` "h=J/sigma>0" | statement | refereed | supported | |
| rail, Proved in | k-cut, k-plateau, k-fermi-tail, k-entropy | `dag.md`: all accepted | file | project record | supported | |
| rail, Sharpness: "not proved at any sigma>0; without disorder the half-filled sea has a tail of order 1/r (a remark of k-fermi-tail)" | | `k-fermi-tail.tex:51` "clean half-filled square lattice has a Fermi-column tail of order 1/r ... establishes no sharpness at a fixed positive Gaussian strength. Only the upper bound (1) is proved here" | remark Scope (sharpness) | refereed | supported | The paper marks it as a remark. |
| "Let w=M/sigma. (a) For every real projection D, every fixed energy gamma and every T>=w" | | `k-cut.tex:5-12` "orthogonal projection with real matrix entries ... fixed deterministic cut gamma ... every T>=M/sigma" | statement (a) | refereed | supported | |
| "the expected absolute value of the interference term ... in the window average of <o,e^{itH}D e^{-itH}o> is at most (w/2T)[2+log(T/w)]" | | `k-cut.tex:12-13` "E\|X_T(D)\|<=(M/(2 sigma T))[2+log(sigma T/M)]" (1) | statement (a); remark Lattice form (`:93`) | refereed | supported | (M/(2 sigma T))=w/(2T), log(sigma T/M)=log(T/w). X_T is defined by the eigenbasis sum; the integral form <o,e^{itH}D e^{-itH}o> is the transcriber's lattice reading (Lattice form remark). |
| "(b) For a site x at distance d=\|x-o\|_inf, Pi_xo=O_h(1/d), with the explicit bound of k-plateau" | | `k-plateau.tex:13-17` "(b) Let (E,Q_0) be either (5+12h, 4/(.96*12^{3/4})) ... Assume the tail-band estimate ... Then for every K>=E: Pi_xo<=E kappa-hat+2(K-E)M Q_0^d/(1-Q_0)+2e^{-(K-4h)^2/2}. Choosing K=E+d gives Pi_xo=O_h(1/d)"; `k-fermi-element.tex:13` kappa-hat<2h/d | statement (b) | refereed | supported, other node | The node's (b) is conditional on the "tail-band estimate"; the estimate for the all-disorder choice is `s-energy.tex` (c) (Lambda_c<.647, error Lambda_c^L/(1-Lambda_c)), which the paper does cite ("uses the estimate of s-energy for the tails of the band"). The paper's sentence does not say that (b) is conditional on that estimate. |
| "(c) For the Fermi projection S_gamma at a fixed deterministic energy gamma and all u,r>0, sum_{\|x-o\|_2>=r} E\|S_gamma(x,o)\|^2 <= u/(1-e^{-u^2/2}) . sqrt(Mh/2)/r" | | `k-fermi-tail.tex:5-9` (1), identical, norm \|x-o\|_2 | statement | refereed | supported | |
| "(d) The von Neumann entropy of Phi_t(\|o><o\|) is at most 2 log(3+2J\|t\|)+2 sqrt2" | | `k-entropy.tex:28-30` "Ent(B)<=2 log coth(zeta/2)+2 sqrt2 zeta J\|t\| ... For zeta=(1+J\|t\|)^{-1} this is at most 2log(3+2J\|t\|)+2 sqrt2", "for every disorder strength, every t" | statement (d) | refereed | supported | B=E rho_v(t)=Phi_t(\|o><o\|) (dictionary). Recomputed: coth(zeta/2)<=1+2/zeta=3+2J\|t\|, zeta J\|t\|<=1. |
| title "no smallness assumed" | | as the Applies row | statement | refereed | supported | |

## Numerical evidence

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| first sentence "The project's sampled data are evidence and are kept apart from the results." | | `dag.md` n-exp1 `numerics`; `n-exp1.tex:4` "evidence, not a theorem"; `CLAUDE.md` statuses | file | sampled | supported | |
| "The largest experiment (n-exp1) diagonalised 1,816 independent Gaussian fields on open squares at sigma/J=6, 4, 3 and 2.309." | 1,816 fields, four disorders, open squares | `n-exp1.tex:9-15` table 1,024+512+240+40 and "The total is 1,816 independent fields"; "dense LAPACK DSYEVD" (`:7`) | statement (a) | sampled | supported | 1024+512+240+40=1816. |
| "The largest experiment" | n-exp1 is the largest | no node compares experiment sizes; `g-strip.tex:25` reports a 64,000-strip diagonalisation (a check) and `s-numerics.tex:53` 2,048 fields | statement | sampled | not found | "Largest" is not stated. Replacement: "The experiment of n-exp1 diagonalised ...". |
| "At sigma/J=6 the times at which half the plateau is reached are compatible with each of the candidate laws (logarithm, cube root, square root, linear) over d=4 to 10." | | `n-exp1.tex:160` "sigma/J=6, d=4--10. All four flexible fixed forms survive, with p=0.161--0.800" | statement (e) | sampled | supported | The paper's section opens by calling these data sampled. |
| "At sigma/J=4 only a fitted logarithm survives over d=4 to 16." | | `n-exp1.tex:161` "The log law has b=2.448+-0.062 and p=0.111. The cube-root, square-root and linear laws each reach the bootstrap probability floor" | statement (e) | sampled | supported | The node adds that starting at d=1 excludes the log law too (p=0.00125). |
| "At 3 and at the benchmark all four fail." | | `n-exp1.tex:162-163` "sigma/J=3: All fixed laws reach the bootstrap floor"; "2.309: All fixed laws reach the bootstrap floor, including the log law" | statement (e) | sampled | supported | "benchmark"=sigma/J=2.309. |
| "The Brownian-bridge curve of the fourth statement, fitted at its median, fails a test on the width between quartiles at all four disorders." | | `n-exp1.tex:186` "Each median-fitted bridge width is rejected at the bootstrap floor in all four cells"; `:171` quartile widths | statement (f) | sampled | supported | The ratio of widths alone is not rejected in every cell (`:186` "less discriminatory power"); the paper speaks of the median-fitted curve. |
| "So the strong-disorder time law is not seen at these disorders, which are far outside the range where it is proved." | | `n-exp1.tex` Scope "The data are not evidence for a lattice statement or for fixed-disorder asymptotics"; `w-window.tex:12` range h<=exp(-e^{10000}) | statement; remark Scope | sampled; refereed | supported | owner's reading: sigma/J<=6 against h<=exp(-e^{10000}). |
| "At the benchmark the sampled half-plane plateau at distances 20 and 26 rises by 8.9% and 16.2% (standard errors 2.5 and 4.3 points, twelve matched fields) when the side of the patch grows from 81 to 91." | | `n-exp1.tex:234` "Q_20(infty) rises by 8.9% with a paired error of 2.5 percentage points and Q_26(infty) by 16.2% with an error of 4.3 points", "first 12 matched benchmark fields"; table `:216-228` (0.005589/0.062521=8.94%, 0.005807/0.03575=16.2%) | statement (g) | sampled | supported | Half-plane Q_d(infty), as in the node. |

## Figure 3 (caption)

| where | assertion | support | place | status | verdict | note |
|---|---|---|---|---|---|---|
| "Sampled. The window at which half of the half-plane plateau at distance d is reached, for four disorders, with one bootstrap standard error" | plotted: ln(J T_{1/2}) against d | `paper/figures.tex` `\figexp` plots column 4 (lnJT12) with error column 5 of `paper/data/exp1_crossing.dat`; all 73 rows compared with the tables of `n-exp1.tex` (d, ln JT_{1/2}, error): no mismatch; `n-exp1.tex:15` "one standard error" | file; statement (d) | sampled | supported | The y-axis is log(JT_{1/2}); the caption says "window", the axis says the log. |
| "Open squares of side 33, 43, 53 and 81; 1,024, 512, 240 and 40 fields." | | `n-exp1.tex:9-14` table | statement (a) | sampled | supported | Order of the disorders is 6, 4, 3, 2.309. |
| "The data are conditional on the finite patch and do not separate the candidate laws at sigma/J=6, where the points at d=11 and 12 are outside the experiment's range of 10% precision." | | `n-exp1.tex` Scope "conditional on the fields drawn and on the finite open patch"; `:160` (e); `:60-70` relative errors 11.1% and 13.1% at d=11,12, asterisks in (d) | statement; remark Scope | sampled | supported | |## Not supported

Most serious first.

1. Rail of the second statement, "the earlier threshold 17.40 in s-threshold, s-rate": verdict not found for `s-rate`. `s-rate.tex` contains no 17.40; its numerical example is at sigma/J=21 (`s-rate.tex:20`). Replacement: "the earlier threshold 17.40 in \nref{s-threshold}" (and, if wanted, "\nref{s-rate} at sigma/J=21: `at sigma/J=21 the certified tilt gives 0.3577`").
2. Rail of the second statement, "Limit of the method: cannot reach sigma/J=8": differs. `h-obstruction.tex:13`: "(3) cannot be verified at sigma/J=8 with s=6/7: the certified loss is at most 1/2<.609782"; `:31` "not a necessity theorem". Replacement: "the scalar-loss verification of \nref{h-certificate} (s=6/7) cannot reach sigma/J=8: \nref{h-obstruction}".
3. Caption of Figure 2, "(a closed form evaluated numerically, no disorder)": differs. lambda is the top eigenvalue of an operator, computed on a grid (`tools/figdata.py:47-63`), with error of order 1e-4 here. Replacement: "from the top eigenvalue of the height kernel, computed on a grid (no disorder; an illustration, not a certificate)".
4. "The largest experiment (n-exp1)": not found. No node says it is the largest. Replacement: "The experiment of \nref{n-exp1} diagonalised 1,816 independent Gaussian fields ...".
5. Rail of the third statement, "Applies h->0; d and tau fixed", against the last sentence of the statement (d=2, every sequence with JT->infty; `c-log.tex:36`): differs in range. Replacement: add to the rail "the last sentence: every sequence with $JT\to\infty$ (\nref{c-log})".
6. Seventh statement (b), "Pi_xo=O_h(1/d), with the explicit bound of k-plateau": supported, other node. `k-plateau.tex:13` states the bound under "Assume the tail-band estimate"; the estimate for the all-disorder choice is `s-energy` (c). Replacement: "(b) With the tail-band estimate of \nref{s-energy}, valid at every disorder, $\Pi_{xo}\le\mathcal E\hat\varkappa+2(K-\mathcal E)M\mathcal Q_0^d/(1-\mathcal Q_0)+2e^{-(K-4h)^2/2}$ for every $K\ge\mathcal E$, hence $\Pi_{xo}=O_h(1/d)$ for $d=\abs{x-o}_\infty$ (\nref{k-plateau})".
7. Sixth statement, "lambda(tau)->1 as tau->infty": supported, other node. It is in `t-wall.tex:13-14`, not `t-kernel`. Replacement: none needed if `t-wall` is cited, as it is.

(Rows marked supported with a note, for the reader's attention: "first inequality fails" in the fourth statement should read "the first term fails"; the caption of Figure 2 says "rate" where `t-rate` speaks of the lower and upper limits; the d=11 and 12 points in Figure 3.)

## Counts

Rows: 100.

By verdict: supported 93, differs 3, not found 2, supported, other node 2.

By status of the support: refereed 65, project record 17, sampled 11, refereed, recomputed 4, conjecture 2, sampled; refereed 1.

("project record" rows concern the paper, the rails, the code and data of the figures, not a node statement. "supported" includes rows whose note says owner's reading.)

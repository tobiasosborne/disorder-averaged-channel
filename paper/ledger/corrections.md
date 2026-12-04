# Corrections made by the owner after the ledger passes

Each block names a part of the ledger and a phrase that identifies one row of it (a substring of the
row's first cell). The row was written against the sentence quoted in it; the owner then changed the
sentence. `present` is the sentence as it now stands, `support` and `status` are the owner's, and no
agent has re-read the present sentence unless the block says so. `tools/ledger.py` reads this file.

## A | one research session
present: "This volume collects what the work of one day, 4 December 2026, established about that channel"
support: dates of the files in `theory/large_t/` and `sessions/`; `paper/sources.tex` ("ran on 4 December 2026")
status: project record

## A | A square is
present: "A square is a statement taken from the literature and not proved here."
support: `dag.md`: the ten results of status `input` are the `in-*` nodes
status: project record

## A | verification holds from
present: "The scalar fractional-moment verification of h-certificate holds from sigma/J = 11.85 and cannot be carried out at 8 with the exponent s = 6/7 (h-obstruction)"
support: `h-certificate` statement; `h-obstruction` statement and its Scope remark ("not a necessity theorem")
status: refereed, recomputed (h-certificate); refereed (h-obstruction)

## A | supersymmetric and convexity
present: "Two devices that work for related models fail in the form tried: the reduction to a normalised superfield with a hard constraint, and log-concavity of the density of the plateau in pinned logarithmic coordinates, which fails at the benchmark on an open square of nine by nine sites (f-obstructions). No general impossibility is claimed."
support: `f-obstructions` Part I; Part II (g), `nodes/f-obstructions.tex:70-71`; Scope remark, `:185-186` ("other coordinates, marginals and adapted inequalities remain open")
status: refereed

## A | Every result is one numbered
present: "Every result is one numbered item with a status mark, a line saying which report it comes from, what the referee said and what was computed, and a statement; a result that is proved also has a proof in numbered steps."
support: the node files; 28 of 132 have no proof environment (ledger part A)
status: project record

## A | region that grows with time
present: "For a region that grows with time and holds the particle with fixed probability, the only refereed bound is the ballistic upper bound on its radius (k-moment); a draft treats a growing square (e-square), and no lower bound on the radius is proved."
support: `k-moment` (b), `nodes/k-moment.tex:17`; `e-square` (draft); "no lower bound is proved" is a statement of absence, checked by search of `dag.md` only
status: refereed (k-moment); draft (e-square); owner's reading (the absence)

## A | have not been read
present: "The results marked as drafts have not been refereed, or were read by the referee only in part. They are ..." (list unchanged)
support: `CLAUDE.md`, definition of `draft`; `dag.md`, row `e-obstructions` ("not refereed (REVIEW line 3 consistent with thresholds)")
status: project record

## B | 17.40 in ... s-rate
present: rail: "the earlier threshold 17.40: s-threshold with the bound of s-rate"
support: `s-threshold` (b) (17.40 suffices for the hypothesis of `s-remainder` (b)); `s-rate` (1), the bound in that range; `s-cesaro` Scope remark ("for instance sigma/J >= 17.40 by s-threshold")
status: refereed, recomputed (s-threshold); refereed (s-rate)

## B | cannot reach
present: rail: "the verification cannot be carried out at sigma/J = 8 with s = 6/7: h-obstruction"
support: `h-obstruction` statement
status: refereed

## B | tau fixed
present: rail: "h -> 0; d and tau fixed; at d = 2 also JT -> infinity with h"
support: `l-axial` (a); `c-log` (f)
status: refereed

## B | closed form evaluated
present: caption of figure 2: "from the top eigenvalue of the height kernel on a grid (computed without disorder; an illustration, not a certified value)"
support: `tools/figdata.py` (power iteration on a midpoint grid); `paper/data/kappa.dat`
status: project record

## B | rate of spatial decay
present: caption of figure 2: "By the sixth statement the lower and upper limits of the rate of spatial decay of the window average at JT = d h^{-tau} are within ell^{-1/64} of -log base + kappa(tau), for ell above the threshold stated there."
support: `t-rate` (a)
status: refereed

## B | first inequality
present: "At d = floor(ell/100) the first term is not small: liminf_{h->0} Q_d(infty)/U_d > 1.0004"
support: `w-correction` statement
status: refereed

## B | rerun by the referee
present: "The certificate is a finite computation in exact arithmetic, which the referee reran (a check recorded in h-certificate); no sampling enters."
support: `h-certificate`, proof and Check remark
status: refereed, recomputed

## B | Pi_xo=O_h(1/d), with the explicit bound
present: "(b) For a site x at distance d = |x-o|_inf from the origin, Pi_xo = O_h(1/d). The explicit bound is in k-plateau; it is proved there under an estimate for the tails of the band, which s-energy supplies at every disorder."
support: `k-plateau` (b), `nodes/k-plateau.tex:13-17`; `s-energy` (c)
status: refereed

## B | "The largest experiment"
present: "The experiment of n-exp1 diagonalised 1,816 independent Gaussian fields ..."
support: `n-exp1` statement (a)
status: sampled

## C | list of references resting
present: the list in the opening paragraph of the Related work now also names `bertolotti2005` and `somoza2007`
support: `paper/references.tex`: every cited key tagged "search result only", "secondary source" or "from memory" is in the list (recomputed by script)
status: project record

## C | pages read
present: unchanged sentence; the bibliography entry now reads "[pages 1 to 8 of 14 read]" and the opening paragraph says so
support: `nodes/in-ko.tex:3` (provenance: pages 1--8 read from the local PDF, pages 9--14 not read)
status: literature (pages 1 to 8 of 14 read)

## C | compared sentence by sentence
present: "... and corrected where it said more than a node says. The corrected prose, and the summary, were then read again by five agents, which wrote the ledger; what they found was corrected in turn."
support: `consolidation/claims/{A,B,C}.md`; `paper/ledger/{A,B,C,C1,D}.md`; `paper/ledger/corrections.md`
status: project record

## D | carried by the eigenvectors
present: R1: "... converges as T -> infinity to a plateau P_R(infty), equal to one minus the weight that the eigenvectors of H give to the sites of the square."
support: `s-series` (a), display (1): P_R(infty) = 1 - sum_{x in B_R} Pi_xo
status: refereed

## D | At distance two
present: R3: "At distance two, whenever h -> 0 and JT -> infinity, the window-averaged escape is asymptotic to (4/sqrt3) h^2 log min{JT, 1/h}."
support: `c-log` (f); `l-two`
status: refereed

## D | R4, "Uniformly
present: R4: "Uniformly for h <= exp(-e^{10000}), 2 <= d <= ell^{1/1000} and 0 <= log(JT)/ell <= d, the half-plane plateau and its window averages agree with explicit expressions up to an error ell^{-1/20} relative to the explicit plateau."
support: `w-window` (1)
status: refereed

## D | R6, "Under a still smaller
present: R6: "Fix 0 < u < v. Under a still smaller threshold on h, which depends on u and v, for every u <= tau <= v the same two limits ... (This tau is log(JT/d)/ell; it differs from the tau of R3 by log d/ell.)"
support: `t-rate` (1), (a)
status: refereed

## D | interference between
present: R7: "the expected absolute value of the interference between the parts of the spectrum below and above a fixed energy, in the window average of a real projection, is at most (w/2T)[2+log(T/w)] for T >= w = M/sigma"
support: `k-cut` (a), display (1)
status: refereed

## D | "The asymptotic results R1 and R3 to R6
present: "R1 and R3 are limits as h -> 0 with no explicit range of h; R4 to R6 hold for h <= exp(-e^{10000}) or smaller, far beyond any disorder that can be simulated."
support: `s-coefficient`, `l-axial` (limits); `w-window`, `b-bracket`, `t-rate` (thresholds)
status: refereed; "far beyond any disorder that can be simulated" is the owner's reading

## D | "R1 and R3 ... hold at disorder
present: see the row above
support: see the row above
status: refereed; owner's reading

## D | decays faster
present: "at the window JT = d h^{-tau} the rate is the same leading term plus an explicit excess kappa(tau) > 0, which decreases as tau grows."
support: `t-rate` (a), (c); `t-kernel` (b) (lambda strictly increasing)
status: refereed

## D | far from sharp
present: "The bounds R7 hold without restriction. They do not narrow the proved interval for the plateau at the benchmark."
support: `k-plateau` Scope remark, `nodes/k-plateau.tex:46` ("no new interval for the benchmark escape plateau")
status: refereed (a remark)

## D | Seven routes
present: "Seven routes are recorded as closed, each with its ground (a refereed result for some; an unrefereed list of obstructions for the first; a rule of the project for the last two): ..."
support: `paper/open.tex`, "Routes that were closed"; `e-obstructions` (draft); `CLAUDE.md` rules 4 and 5
status: project record

## D | "the strong-disorder expansions at the benchmark"
present: see the row "Seven routes"
support: `e-obstructions`
status: draft

## D | LEDGER.md
present: unchanged; the file now exists
support: `paper/LEDGER.md`
status: project record

## D | Fixed disorder. If
present: "If h is fixed and d -> infinity the previous arguments do not apply: the losses of the method grow with d against a fixed gain, and the detours from the straight path multiply."
support: `w-gluing` (b) (i), (iii): limits of the method, not theorems about the model
status: refereed (a statement about the method)

## C1 | obeys a central limit theorem (g-clt)
present: "at energy zero and fixed h the total log-amplitude of its transfer ensemble, before the weight of the path law is applied, obeys a central limit theorem (g-clt)"
support: `g-clt` statement, `nodes/g-clt.tex:5`, `:9`, part (c)
status: refereed

## C1 | they were the starting point" (exactness)
present: "The word expansion, the density of residence times and the resummation into trees are exact; the expansion in powers of 1/(sigma t) holds for fixed words, with a remainder of order (sigma t)^{-2}."
support: `e-cone` (a), (b), (c) display (4); `f-measure`; `e-tree`; `f-expansion`
status: refereed

## C1 | same sentence, "they were the starting point"
present: the clause is deleted
support: none needed
status: project record

## C1 | At strong disorder its leading term is the integral over the pivots
present: "At strong disorder its order is h^d ell^{d-1}, with the four axial landings dominating (s-distance), and its leading coefficient is the integral over the pivots of the straight path described in the introduction (s-coefficient)."
support: `s-distance` statement and `nodes/s-distance.tex:31`; `s-coefficient` (1)
status: refereed

## C1 | Making the statement uniform in d
present: "The statements at fixed distance are not uniform in d. The seventh and ninth reports treat what lies off the straight path."
support: `l-axial` (error O_{d,tau}); provenance lines of the `g-*` nodes (REPORT7) and `w-*` nodes (REPORT9)
status: refereed; project record

## C1 | same (w-crossing)
present: "the plateau and the window average agree with their leading forms up to a relative error ell^{-1/20} (w-window), the time at which a fixed fraction is reached has the limit stated in w-crossing"
support: `w-window` (1); `w-crossing` statement (a limit, no error term)
status: refereed

## C1 | same (t-kernel)
present: dictionary: "The nodes t-rate, t-windows, t-floor, t-chain and t-summation state their window; t-kernel and t-wall are results on the kernel alone."
support: the units lines and statements of the seven `t-*` nodes (ledger part C1)
status: refereed

## C1 | same (t-wall)
present: see the row above
support: see the row above
status: refereed

## C1 | and b-inputs (a)
present: dictionary: "It is the one-site step in the proof of s-remainder (a), with a complex shift. b-inputs (a) uses a one-site bound at real energy with the cruder constant 1+2M/(1-s), and k-weak-tail (a) states one for complex shifts with the constant (2M)^s/(1-s). The bound with the sharp constant c_s is not stated as a separate lemma."
support: `s-remainder` proof of (a); `b-inputs` (a), `nodes/b-inputs.tex:7`; `k-weak-tail` (a)
status: refereed

## C1 | no node states it as a separate lemma
present: see the row above
support: see the row above
status: refereed

## C1 | used without a proof in this project
present: dictionary: "A statement taken from the literature, in the form in which the project uses it. Where a node proves the statement itself, the input says so. Each input says how far its source was checked."
support: Scope remarks of `in-fm` (`nodes/in-fm.tex:21`) and `in-minami` (`:15`)
status: project record

## C1 | a resolvent entry in x-td-numerics
present: dictionary: "an amplitude of the free propagator in x-td-numerics"
support: `nodes/x-td-numerics.tex:7` ("G_y(s) = <y| e^{iJAs} |o>, F = G_o")
status: sampled (the node); project record (the use of the letter)

## C1 | a gap function in the proof of b-bracket
present: dictionary: "a gap function in the remark Check of b-bracket"
support: `nodes/b-bracket.tex:45`
status: project record

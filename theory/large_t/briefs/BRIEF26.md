# BRIEF 26: does the quantum capacity die at a finite time on the infinite lattice?

Read `COMMON3.md` first. Report: `theory/large_t/REPORT26.md`; scratch: `theory/large_t/scratch26/`.

## State (refereed: REVIEW23, all items CORRECT, item 2 after a repair of definitions)
REPORT23 treats the averaged evolution restricted to inputs on a finite set S of sites (n = |S| ≥ 2), output
the whole lattice, as a channel with a fresh field at every use. Read REPORT23 and REVIEW23 in full (the
node files `nodes/j-*.tex` may not exist yet; the two reports are the source), and REPORT17/REVIEW17
(`nodes/d-*.tex`). Established:
- at zero hopping Q = L_n(e^{−σ²t²}) > 0 at every finite time;
- for 0 < h ≤ 1/11.85 on the plane, Q(Φ_t|_S) = O_{h,S}((σt)^{−δ/2}), δ = 1/[16(100·32⁷+10)], and
  O((1+log 2s)^{11}/s) for ordinary windows; the plateau has Q = 0;
- on every fixed finite connected open square box the channel is antidegradable beyond an explicit time
  (C6), which is not uniform in the box;
- on the plane, for every J, σ > 0 and every finite time, the channel is not entanglement-breaking (C7:
  a distant output row witnesses entanglement).
Open (REVIEW23, accepted statement 4, last sentence; REPORT23 section 6): eventual antidegradability, and
the sign of Q at large finite times, on the plane.

## The question
Decide, at fixed small h on ℤ², for S an interior nearest-neighbour pair (then for general finite S):
is there a finite time t₀(h) after which Φ_t|_S is antidegradable (so Q = 0), or is Q(Φ_t|_S) > 0 at every
finite time? Either answer, proved, is the result. The same for ordinary windows.

## Targets
A. The structure of the obstruction. In the finite box the proof of (C6) uses positivity of a three-copy
   extension on a finite-dimensional support. On the plane the output has tails: amplitude that has
   travelled far carries coherence between the two inputs (that is what (C7) detects). Quantify this
   coherence: for output sites at distance r, the size of the off-diagonal block of the Choi operator
   between inputs i and j, as a function of r, t, h (it is at most the square root of the product of the
   populations; is it of that order?). Is the Choi state "tail-entangled but two-extendible"? Construct the
   symmetric extension explicitly on the tail part if it exists (for example: is the far part of the channel,
   conditioned on escape beyond radius r, itself degradable or antidegradable, and how do the parts combine).
B. A proof of eventual antidegradability with an explicit t₀(h), or a proof that Q > 0 at every finite time
   (a code with positive coherent information at time t for every t: candidate, the two-site code together
   with a measurement of the distant rows; note that positive coherent information of one use is what must be
   shown, a non-EB witness is not enough), or a reduction of the question to one explicit inequality between
   named quantities of the record.
C. The rate. Whatever B gives, improve the upper bound on Q at late times if the mechanism allows: is the
   true law a power of t, an exponential in a power of log t, or does the exponent δ/2 reflect only the
   method? A lower bound on Q at late times if Q stays positive.
D. The private capacity and the two-way assisted quantum capacity of Φ_t|_S at late times: are they zero
   where Q is? (A channel that is not entanglement-breaking but has Q = 0 may still have positive two-way
   capacity; (C7) makes this a live question. State what the witness (C7) implies for distillability: is the
   Choi state PPT? Compute the partial transpose on the block that (C7) uses.)

Everything on the infinite lattice unless said otherwise; finite boxes only as lemmas with the dependence on
the box explicit.

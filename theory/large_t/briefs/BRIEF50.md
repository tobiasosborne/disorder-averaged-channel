# BRIEF 50: collective Gaussian modes: rotating and squeezing the field as a disentangler

Read `COMMON4.md` first, then `REPORT43.md` with `REVIEW43.md` (statement 4: adapted local bases), `REPORT45.md`
with `REVIEW45.md` (the item on the frame of one site: `nodes/sp-frame.tex` is its transcription),
`REPORT46.md` with `REVIEW46.md`, `REPORT38.md` with `REVIEW38.md` (the certified curve on a basis of Hermite
orbits) and `nodes/ft-certificate.tex`. Report: `theory/large_t/REPORT50.md`; scratch: `theory/large_t/scratch50/`.
Resources: up to 4 cores at `nice -n 10`, under 3 GB of memory (other jobs share the machine).

## The question
The project's owner asked early on to "adapt the basis for the harmonic oscillator gaussian ancillas; use
hermite or adapt the basis as time passes", and expects a multiscale (MERA-like) structure. So far the basis
was adapted one site at a time (a displacement by the mean dwell and a squeeze: local dimension linear in σt
for the evolved state, REVIEW43 statement 4, `sp-frame`). The product Gaussian measure is invariant under
every orthogonal rotation of the field, v ↦ Ov, and more generally the oscillators admit all Gaussian
(Bogoliubov) unitaries. A rotation that mixes sites is the natural disentangler here. Does the dilated state
live on few collective modes of the field?

## The owner model's sketch (NOT in the record; check it, do not trust it)
(G1) Dilated state Ψ_t(x, v) = ⟨x|e^{−itH(v)}|o⟩ in ℓ²(Λ) ⊗ L²(μ^{⊗Λ}); a_x = ∂_{v_x}. By `sp-frame` (b),
     ∂_{v_x}Ψ = −iσ U_t K_x(t) δ_o with K_x(t) = ∫_0^t U_s^* n_x U_s ds. So the one-body density matrix of the
     oscillators in the evolved state is 𝖦_{xy}(t) = ⟨Ψ, a_x^† a_y Ψ⟩ = σ² E⟨K_x δ_o, K_y δ_o⟩, a positive
     N × N matrix (after subtracting means if a displacement is allowed: the covariance
     σ² E⟨(K_x − s_x)δ_o, (K_y − s_y)δ_o⟩ with s the mean dwell). Its eigenvectors are the collective modes
     u_k = Σ_x O_{kx} v_x and its eigenvalues n_k their mean occupations; Σ_x K_x = t gives one exact relation.
     In the rotated modes the generator is still of degree one in the creation and annihilation operators
     (q_x = Σ_k O_{kx} Q_k), so the exact-residual certificate of `ft-certificate` applies unchanged to a
     basis of Hermite functions of the collective modes.
(G2) If the spectrum of 𝖦(t) decays fast (a few modes with occupation of order (σt)², the rest small), the
     number of basis functions needed at fixed discarded weight is much smaller than in the site basis: the
     count is that of multi-indices over the occupied modes only. The orbit basis of REPORT38 (13,681,815
     orbits at Jt = 4.7) is the site basis reduced by the symmetry of the square; the rotated basis may be
     reduced by the same symmetry (choose modes in irreducible representations of the dihedral group
     around the launch site).
(G3) Squeezing each collective mode (as `sp-frame` (c) does for a site) lowers its occupation from n to
     (√(1+4n) − 1)/2 when the mode is in a state that is close to Gaussian; the full Gaussian part of the
     state is removed by a symplectic transformation determined by 𝖦 and the anomalous matrix
     ⟨Ψ, a_x a_y Ψ⟩. What is left is the non-Gaussian content, which REPORT46 says sits entirely in the
     superposition over histories.
(G4) Multiscale. A fixed hierarchy of modes around the launch site (radial shells and angular harmonics, or
     a wavelet-like basis of blocks at scales 1, 2, 4, …) is a candidate that does not depend on t: the coarse
     modes see the slow spreading and the fine modes near the launch site carry the large dwell. Compare the
     optimal modes of 𝖦(t) with such a fixed hierarchy: how much of the trace does it capture?
(G5) The basis may move in time: O(t) and the squeeze chosen at each time, at the cost of a time-dependent
     quadratic generator (the interaction picture with respect to it). Is there a choice that makes the
     occupation of the remaining modes bounded in time (rather than linear in σt)?

## Targets
1. **The identities.** Prove (G1) with the exact formula for 𝖦(t) and for the anomalous matrix, the
   invariance of the dilation and of the certificate under orthogonal rotations, and the truncation bound in
   collective modes: if the modes k > m are projected to their vacuum, the discarded squared norm is at most
   Σ_{k>m} n_k (prove or correct), and the corresponding statement after displacement and squeezing. State
   what part of this is already `sp-frame`, `tn-bases` and `mm-reached`.
2. **The spectrum at the benchmark** (sampled, labelled; at least 2000 fields per time, with standard errors,
   on a patch adequate for the time: say how you know). The eigenvalues of 𝖦(t), with and without the mean
   displacement, at Jt ∈ {1, 2, 4, 4.7, 6, 8, 16, 32, 64}: how many modes carry 90%, 99%, 99.9% of the trace;
   the same after the optimal Gaussian (symplectic) reduction of (G3); the shape of the leading modes (are
   they shells around the launch site?); the fraction of the trace captured by the fixed hierarchies of (G4).
   Plots as PNG and PDF and the data as CSV.
3. **What it buys.** For discarded weight 10^{-4} and 10^{-6}: an estimate (labelled) of the number of basis
   functions in the collective basis against the number of Hermite orbits of REPORT38 at Jt = 4.7, 6, 8,
   using the measured spectrum and a stated counting rule; and a direct test: run the exact-residual
   evolution of `ft-certificate` (floating point is enough; say so) in a collective basis on a small
   two-dimensional patch for a short time and compare the residual at equal basis size with the site basis.
4. **The moving frame.** (G5): the generator in a time-dependent Gaussian frame, and whether the residual
   occupation can be kept bounded; a theorem or an obstruction.
5. **Verdict.** Does a collective Gaussian basis extend the certified curve beyond Jt = 4.7, and to where at
   what size (estimate, with your odds)? If the spectrum of 𝖦 is flat, say so plainly: that is a result (it
   would say that the field is excited incoherently over many modes and no Gaussian disentangler helps).

## Rules specific to this brief
- Two-dimensional patches only; smaller systems only as checks of code.
- Sampled and floating-point numbers are labelled; they are evidence for choosing a method, not results.
- Theorems with explicit constants. Say plainly where the sketch is wrong.
- Save scripts, seeds, raw outputs and command lines under the scratch directory; no file above 20 MB.

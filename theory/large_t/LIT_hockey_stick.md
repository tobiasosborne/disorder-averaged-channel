# Literature: hockey-stick / layer-cake integral representations and commutator bounds
Compiled 2026-12-04. Verification levels: [abs] abstract page read; [txt] full text (partly) read; [mem] from memory, not verified; [snip] search snippet only.

## ANSWER (colleague's remark)
Most plausible match: A. Stottmeister, "Sharp Quantum Entropy Mixing Rates and the Operator Layer Cake Theorem", arXiv:2609.39814 (30 Sep 2026) [txt, local PDF read].
It proves ||[A, log B]||_1 <= h_2(p) (optimal constant c=1, Mariën-Audenaert-Van Acoleyen-Verstraete conjecture, previous best c=11 via MAVV, c=2 Audenaert for finite dim) for 0<=A<=B, Tr A=p, Tr B=1, via an EXACT integral representation of the commutator coming from the operator layer cake theorem (Cheng-Liu), equivalent to Frenkel's formula, which is the hockey-stick/Hirche-Tomamichel lineage. Strictly the tool is "operator layer cake / Frenkel", not E_gamma itself; same family (projections {rho > t sigma} = support projection of (rho - t sigma)_+ , i.e. the derivative of E_gamma in gamma).
No paper found treating Lieb-Robinson, time evolution, random/disordered Hamiltonians with these tools (besides Stottmeister's entropy-rate application to unitary evolution, deterministic, bounded ||H||).

## 1. Hirche-Tomamichel [abs + html text partly read]
C. Hirche, M. Tomamichel, "Quantum Renyi and f-divergences from integral representations", Commun. Math. Phys. 405, 208 (2024), arXiv:2306.12343 (v3 Aug 2024).
- E_gamma(rho||sigma) = Tr(rho - gamma sigma)_+ , gamma>=1.
- Classical (Sason-Verdu) eq (1.1): D_f(P||Q) = int_1^inf [ f''(g) E_g(P||Q) + g^{-3} f''(1/g) E_g(Q||P) ] dg, f convex, C^2, f(1)=0.
- Quantum Def 2.4 (eq 2.30): same formula with quantum E_g. Using E_g(A||B) = g E_{1/g}(B||A) (eq 2.6) it equals int_0^inf f''(g) E_g(rho||sigma) dg (Lemma 2.5, eq 2.31); gamma<1 part = int_0^1 f''(g) E_g dg. For general positive A,B: E_g(A||B)=Tr(A-gB)_+ - (Tr(A-gB))_+.
- Scalar identity underlying it: not stated separately in the part read (appendix A not read). Standard form (mem, unverified here): for f C^2, f(x) = f(1)+f'(1)(x-1) + int_1^inf f''(g)(x-g)_+ dg + int_0^1 f''(g)(g-x)_+ dg, evaluated at x=P/Q and multiplied by Q.
- Results: KL -> Umegaki; regularised Renyi = Petz (a<1), sandwiched (a>1); contraction coefficients collapse for operator-convex f (Lesniewski-Ruskai); reverse Pinsker. NO commutator bound.

## 2. Frenkel, Jencova
- P. E. Frenkel, "Integral formula for quantum relative entropy implies data processing inequality", Quantum 7, 1102 (2023), arXiv:2208.12194 [abs]. Formula (mem, unverified): D(rho||sigma)=Tr(rho-sigma)+ int_{-inf}^{inf} dt/(|t|(t-1)^2) Tr((1-t)rho + t sigma)_- . Check Thm 6 before quoting.
- Jencova, "Recoverability of quantum channels via hypothesis testing" (2023/24): NOT searched/verified [mem only].
- Cheng-Gour-Lami-Liu, "The operator layer cake theorem is equivalent to Frenkel's integral formula", arXiv:2512.04345 (4 Dec 2025) [abs]. Operator layer cake: D log[S](T) = d/de log(S+eT)|_0 = int_0^inf du {T > uS} (projection onto positive part of T-uS) (as quoted in Stottmeister Prop. 1, finite dim, T>=0,S>0) [txt].

## 3. Papers using the representations
- Liu, Hirche, Cheng, "Layer Cake Representations for Quantum Divergences", arXiv:2507.07065 (Jul 2025) [abs]. Layer-cake definition of Renyi/f-divergences, equals H-T ones; new proof of Frenkel; hypothesis-testing exponents. No commutators in abstract.
- Cheng, Liu, "Error Exponents for Quantum Packing Problems via An Operator Layer Cake Theorem", arXiv:2507.06232 (v4 Jun 2026) [abs]. Source of the operator layer cake theorem (Thm B.1, as cited by Stottmeister; not read directly). Application: channel coding exponents.
- Cheng, Gao, Hirche, Huang, Liu, "Sharp estimates of quantum covering problems via a novel trace inequality", arXiv:2507.07961 [abs]. Trace inequality via operator layer cake; no commutators.
- Gour, "Optimal Trace Inequalities for Single-Shot Quantum Information", arXiv:2604.14617 [abs]. Layer cake lifts scalar inequalities; trace inequalities, no commutators.
- Berta, Lami, Tomamichel, continuity of entropies via integral representations (IEEE TIT 2025) [snip only; title "Continuity via integral representations"]. Continuity (not commutator) bounds from Frenkel + hockey-stick.
- Beigi, Hirche, Tomamichel, "Some properties and applications of the new quantum f-divergences", arXiv:2501.03799 [snip]. (The candidate title "properties of hockey-stick divergence" is this paper.)
- Hirche, Rouze, Franca, "Quantum differential privacy: an information theory perspective", arXiv:2202.10717 (IEEE TIT 2023) [snip]. Hockey-stick for privacy; no commutators.
- Hiai, Mosonyi, Tomamichel(?), "Hockey stick f-divergences", arXiv:2607.08760 [snip only; authors per search summary].
- Correa da Silva, Frob, Lechner, Sangaletti, "Integral representations of f-divergences for general von Neumann algebras", arXiv:2607.05195 [abs]. Araki entropy; no commutators.
- "Measured hockey-stick divergence", arXiv:2501.12359 [snip]. No commutators.
- Contraction coefficients: H-T show collapse for operator convex f [abs]; Warsi-Dasgupta-Hayashi (DP contraction) [snip].

## 4. The commutator result in detail (Stottmeister 2609.39814, [txt])
Theorem 1: A,B trace class, 0<=A<=B, Tr A=p, Tr B=1 => [A, log B] trace class, ||[A, log B]||_1 <= h_2(p) = -p log p - q log q, q=1-p; sharp (family B_eps, A_eps, ratio -> 1 as eps->0).
Mechanism: rho=A/p, sigma=(B-A)/q, B=p rho+q sigma, P_t={rho > t sigma} (spectral projection of rho - t sigma).
 (i) layer cake => log B - log(q sigma) = p int_0^inf dt P_t/(q+pt).
 (ii) exact identity [A, log B] = -pq int_0^inf dt [sigma, P_t]/(q+pt).
 (iii) Lemma 1: ||[tau,T]||_1 <= 2 sqrt(<T^2>_tau - <T>_tau^2) <= ||T|| for T>=0 (state tau). Applied to P_t: ||[sigma,P_t]||_1 <= 1. Since [rho - t sigma, P_t]=0, [rho,P_t]=t[sigma,P_t], giving t||[sigma,P_t]||_1 <= 1. So ||[sigma,P_t]||_1 <= min(1,1/t).
 (iv) triangle inequality: pq int_0^1 dt/(q+pt) + pq int_1^inf dt/(t(q+pt)) = -q log q - p log p. Only inequalities used: Lemma 1 (twice) and triangle inequality.
Consequences: Bravyi small incremental mixing |Lambda| <= 2||H|| h_2(p); entangling rate <= (2 log d + 1)||H||; corrects Lieb-Vershynina conjecture. Infinite dim via approximation.
Prior: MAVV (Marien, Audenaert, Van Acoleyen, Verstraete, "Entanglement rates and the stability of the area law", CMP 2016, arXiv:1411.0680 [snip]) c=11; Van Acoleyen-Marien-Verstraete arXiv:1304.5931 c=9; Audenaert c=2 via skew divergence (arXiv:1304.5935) [from Stottmeister's refs].
Note: transferable idea = commutator with a function f(B)=log B converts to an integral over spectral projections of (rho - t sigma), with [rho - t sigma, P_t]=0 killing half of the commutator. Nothing here is a Lipschitz-type bound ||[f(A),B]|| <= L ||[A,B]||; it needs the operator ordering A<=B and trace normalisation.

## 5. Classical facts (searches only, [snip]/[mem])
- |x| is not operator Lipschitz in operator norm (Kato 1973; McIntosh 1970; Davies). Operator Lipschitz => differentiable everywhere. Estimate also fails in S_p, p=1,infty (Peller; Aleksandrov-Peller survey arXiv:1611.01593 "Operator Lipschitz functions").
- Hilbert-Schmidt: ||f(A)-f(B)||_2 <= Lip(f) ||A-B||_2 for any Lipschitz f and self-adjoint A,B, constant exactly Lip(f) (follows from spectral decomposition: sum_{jk} |f(a_j)-f(b_k)|^2 |<u_j,v_k>|^2 <= L^2 sum |a_j-b_k|^2 |<u_j,v_k>|^2). Search did NOT confirm the statement in print, but proof is elementary [mem/own derivation]. For commutators: take B -> U B U*... [f(A),X] is the f(A)-f(UAU*) difference only infinitesimally; ||[f(A),X]||_2 <= Lip(f)||[A,X]||_2 holds likewise by the same double-sum argument with f(a_j)-f(a_k) (X_{jk}(f(a_j)-f(a_k))), true in HS norm with constant Lip(f) [own derivation, trivial].
- Birman-Solomyak double operator integrals: f(A)-f(B) = int int (f(l)-f(m))/(l-m) dE_A(l) (A-B) dE_B(m); Lipschitz f maps S_2 perturbations to S_2 [snip]. Related: Birman-Solomyak theorem revisited arXiv:2511.11058 [snip].

## Queries used (about 13)
commutator bound hockey-stick divergence integral representation quantum; layer cake Liu Hirche Cheng; commutator estimate hockey-stick OR layer cake [f(A),B] spectral projections; Beigi Hirche Tomamichel; Hirche Rouze Franca; Mariën Audenaert...; operator Lipschitz HS norm; Lieb-Robinson/random Hamiltonian/disordered + layer cake/hockey-stick. Fetches: arXiv abs 2306.12343, 2208.12194, 2512.04345, 2607.05195, 2501.01381 (unrelated Cardenas-Lafleche), 2609.39814 (+PDF), 2507.07961, 2604.14617, 2507.07065, 2507.06232; html 2306.12343v3 (first 100k of 175k chars).
Not done: Jencova paper; full text of Cheng-Liu Thm B.1; Frenkel exact formula check; arXiv:2607.08760 abstract.

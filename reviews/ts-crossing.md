# ts-crossing

## Verdict

REVIEW41 verdict table (line 7), summary item 1, "Physical first crossing and exponent": **CORRECT**: "The strict lower bound holds from the closed-form onset (14). The upper bound and its distance tests come from q-crossing (c)." Detailed verification: proof audit "⟨1⟩5" (lines 75-108), the last paragraphs, including "Audit of the explicit onset" (lines 88-108); accepted statement 1, "Physical lower first crossing" (lines 168-178).

## Repairs

- None required to the strategy. The referee supplies the closed form of the monomial prescription: the constants c_p, c_abs, c_cut, c_B, c_lift, c_den, c_F and p = 7 + 6/epsilon_W + 4/t_0, a = 3 + 3W + c_F (lines 88-101), which the accepted statement 1 invokes ("with a, p as specified at ⟨1⟩5 above"); the node writes them in the statement as display (2) (named a_sharp, p_sharp in the node). The referee also: that the maximizer chosen in q-crossing (a) must be the same for A_d, H_- and H_+ (line 101); H_- >= X^{1/4}/L_0 and H_- <= sqrt(d) (line 103); the Gaussian bound e^{-(K_0+d-4h)^2/2} <= (Lambda/2)^d (line 105); the tests d >= 8[2 + log(2/Lambda)]/beta, d >= 32(p+3)^2/(log 2)^2 and d >= 64 (lines 107-108); and "These bounds establish a persistent lower onset and effective error estimates, with no assertion that (14) also gives the upper onset" (line 108).

## Gaps

- The sharp scale sqrt(d) is not proved (verdict row 6, line 12): the lower bound is 2 H_-, with H_-^2 = d/(1000 k B_nu log A_d), not a constant times sqrt(d); see ts-open.
- The upper onset is not given by (14); the upper bound is q-crossing (c) with its own finite tests.
- The referee's accepted statement 1 keeps the inputs q-gap (1), q-crossing (a), (c) and q-confinement (d), (e) in addition to ts-abel.

## Checked

Referee (lines 145-154): scripts check the cell kernel and the cut constants used in ts-abel; the arithmetic of the onset (14) was audited by hand ("In fact ...", lines 101-108); no script tests the onset or any asymptotic assertion. "These are identity and constant checks. The analytic proofs establish the distance limits."

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- TS1 (steps ⟨1⟩3, ⟨1⟩8): CORRECT. TS3: the matching upper bound 2H_-(d) ≤ 2(1000kB_ν)^{-1/2}√(d/log(d+1)) for d ≥ d_0 is true (from 𝖠_d ≥ d+2) and was added to (c) with its proof line in step ⟨1⟩7, in the referee's words; the Scope remark was reworded accordingly.

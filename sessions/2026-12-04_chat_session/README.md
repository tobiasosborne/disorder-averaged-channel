# Chat session of 3–4 December 2026 (Kurečić–Osborne sequel)

Downloaded by the user as `Anderson_Disorder_Full_Session.zip` and filed here on 2026-12-04. This is a separate
conversation from the one that built `litdb/` and `bench/`; it worked with Gaussian disorder and the return
probability (conventions: `../../theory/REGISTER.md` §1).

- `raw/Anderson_Disorder_Session/` — the archive exactly as received, read-only. All 86 files listed in the archive's own
  `SHA256SUMS.txt` match it.
- **Digest and grading of every result: `../../theory/REGISTER.md`.** Read that first.

## What was asked and what came back

| turn | user request (short) | outcome | where |
|---|---|---|---|
| 1 | Read arXiv:1809.04341; most ambitious way to build on it (analytic first) | Proposal: analytic theory of rare resonances destroying local memory in the random-field XXZ chain; expand in the hopping and integrate the bridge exactly. **Reply only partly recovered** | `chat/01_assessment.md` |
| 2 | Two agents: rigorous proofs of the proposal; full Anderson-model details versus state of the art | Two manuscripts. **Reply only partly recovered** | `output/Interacting_Chain.pdf`, `output/Anderson_Model.pdf` |
| 3 | "I am convinced … there is an exact analytic formula for averaged density matrix channel" in 2D, 3D | Exact convergent series and several equivalent forms; no finite special-function expression | `output/Anderson_Channel_2D_3D.pdf` |
| 4 | Infinite volume / rigorous continuum limit: special-function representation? | Continuum limit exists; all momentum integrals Gaussian; first scattering coefficient in closed form. Chat only, no manuscript | `chat/04_continuum.md` |
| 5 | Actual calculation of time-domain observables; compare with all leading approaches including supersymmetry | Return probability to t = 2.5; fourth-order expansion; control variate; comparison table | `output/Anderson_Time_Domain.pdf`, `time_observables/` |
| 6 | Package the session | This archive | — |

## File map (canonical copies)

| content | canonical file | other copies in the archive |
|---|---|---|
| Transcript | `chat/Conversation.md` | `chat/Conversation.html`; `chat/01…06_*.md` are the same text split by turn |
| Averaged channel, 2D/3D (Theorems 1–4, F, E, K, R, C) | `disorder_work/channel/Anderson_Channel_2D_3D_full.md` | `output/…pdf`, `.tex`; partial drafts `disorder_work/Anderson_Channel_2D_3D.md`, `Anderson_Channel_Faddeeva.md`, `Anderson_Channel_Single_erfcx.md`, `channel/Positive_Channel.md`, `channel/Continued_Fraction.md` |
| Anderson model at strong disorder | `disorder_work/typeset/Anderson_Model_full.md` | `output/Anderson_Model.pdf`, `typeset/Anderson_Model.tex`; partial drafts `disorder_work/Anderson_Model.md`, `typeset/Finite_Volume_Anderson.md`, `typeset/Polynomial_Window.md`, `Dressed_Observable.md` = `typeset/Dressed_Window.md` |
| Interacting chain | `disorder_work/typeset/Interacting_Chain_full.md` | `output/Interacting_Chain.pdf`, `.tex`; partial drafts `disorder_work/Interacting_Chain.md`, `typeset/Typical_XXZ.md`, `typeset/Variance_Crossover.md` |
| Time-domain report | `time_observables/Anderson_Time_Domain.tex` | `output/Anderson_Time_Domain.pdf` |
| Time-domain code and data | `time_observables/` (`calculate.py`, `fourth.py`, `control.py`, `strong.py`, CSVs, logs, `README.md`) | `output/Anderson_Time_Domain_Calculations.zip` (same files) |
| TeX sources of the two proof manuscripts | `disorder_work/typeset/*.tex` | `output/Disorder_Proofs_LaTeX.zip` |
| The 2018 paper | `references/Kurecic_Osborne_1809.04341.pdf` | also `../../refs/` |

The partial drafts are contained in the `_full.md` files (checked line by line: 75–95% of their lines occur verbatim;
the rest are headings and joins). The code in `time_observables/` has not been re-run here.

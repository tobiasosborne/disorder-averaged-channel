# mp-hopping

## Verdict

REVIEW57 section 3, "5F (fixed hopping time): correct." (line 118); section 2.1 row 2f (line 31): "(5.10), (5.11): field term at fixed hopping time | CORRECT"; section 1 item 1 (line 13) lists "the expansion at fixed hopping time (§5F)" among the "self-contained new proofs, checked step by step and found correct". Section 7, statement A7 (line 222), "Fixed hopping time; §5F", is the final wording that the node follows; its line "Nodes used: none (the dwell expansion of A2)".

## Repairs

None. The repairs R1 to R6 of REVIEW57 section 4 (lines 166 to 178) concern other statements (R1 the frame of the coherent separation, R2 the remainder of the launch current, R3 the order of limits in 7A, R4 the statement of 4A, R5 the wording of section 9, R6 the labels PROVED). The node follows the referee's final wording A7, which is the report's summary item 2 (last sentence) and 5F with the supports with more sites bounded by the displayed constant and the order of limits stated.

## Gaps

The referee names no gap in 5F. The following are limits of what was checked, in his words or by inspection of his section 3. (i) The deterministic check was on one plaquette (three-dimensional trapezoid rule at $h=.1,.05,.025$, extrapolated; first Taylor term compared to within a relative correction of order $a^2$); no check on a longer landing. (ii) Step $\langle1\rangle2$ refers to the count of the sites outside the square "as in 5E" (REPORT57 line 463, to 5E step $\langle1\rangle6$, lines 423 to 424); the referee marks that counting ($b_1=4$, $b_{d>1}=8$) as correct (line 124) but section 5E is "refereed in part" (line 124). (iii) The statement of which landings are "allowed" for the escape is not written out in 5F (a reading of the transcriber, marked in the node). (iv) The sentence of the report that the coefficient integrated over $[0,a]$ and divided by $a$ serves for an ordinary window is not in A7 and was not recorded.

## Checked

Line 118: (5.10) as the $h\downarrow0$ limit of the dwell integral on supports of exactly $k=b+1$ sites; the Gram determinant of the $k-1$ difference coordinates is $k$; the binomial product from the simplex integrals; minimal supports as stated (a cycle needs a doubled internal layer, impossible on an axis, where the bypass costs two more hops and two more sites). (5.11): the two unmatched signs have correlation $-1/(k-1)$ and the orthant probability is $1/4+\arcsin(\cdot)/(2\pi)$. The bound for larger supports, $2\cdot4^{b+1}(2\pi)^{(b+1)/2}(b+2)e^{8a}h^{b+1}$, was rederived. Deterministic check (`fixed_time_check.py`, one plaquette, three-dimensional trapezoid rule): at $\phi=\pi/2$, $\Delta p_t(c)/h^3$ for $h=.1,.05,.025$ is $-0.312,-0.603,-0.761$ at $a=.2$ (extrapolated $-0.926$; first Taylor term $-0.958$) and $-1.082,-1.347,-1.476$ at $a=.4$ (extrapolated $-1.603$; first Taylor term $-1.916$); ratios $0.967$ and $0.837$. At the axial neighbour the extrapolated values are $+0.586$ and $+0.960$ against first Taylor terms $+0.617$, $+1.234$; ratios $0.950$ and $0.778$. Values at $\phi=\pi$ are twice those at $\pi/2$. The convergence in $h$ is linear. Line 164 (section 10 item 2): the return sum rule $16(1/8-3\arcsin(1/3)/(4\pi))=0.70192=-2[4p_+(4)-8p_-(4)]$ (`formula_checks.py` [E]). Rerun: from the project root, `UV_CACHE_DIR=$PWD/.uv-cache uv run --quiet --with numpy --with scipy --with sympy --with mpmath python theory/large_t/review57_scratch/fixed_time_check.py` (REVIEW57 section 5, line 192). These are checks of the formula on the minimal support, not statements about the lattice.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

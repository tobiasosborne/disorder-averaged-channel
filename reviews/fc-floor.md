# fc-floor

## Verdict

REVIEW38 verdict row 6 (line 16), "**CORRECT**" ("Coherent lower bounds $10^{-61}$ and $10^{-928}$"); section 3 steps 1 to 3 (lines 74 to 87). Statement for the record 4 (line 212): "**Checked, coherent floor.** For all $4\le z\le6$, $10^{-61}\le P_{10}(t)\le0.198652972$. For all $6\le z\le16$, $10^{-928}\le P_{10}(t)\le0.999944565749$. For all $z\ge6$ the additional lower function of section 3 with $\lambda=8z+12$ holds. The lower proof is the bounded-hopping expansion and Gaussian test in section 3 itself, with `ft-certificate` (a) supplying the infinite-space representation. The first upper endpoint is entry 1 and the later upper endpoint uses `z-retention` (f), also stated in `z-table`."

## Repairs

None required. The referee's wording of the bracket with $132=d_*(d_*+1)$ and $11=d_*$ (line 84) agrees with the report's with $d_*=11$.

## Gaps

The amplitude $193209\cdot10^{-21}$ (the signed-polynomial evaluation of lines 78 to 80: the Gaussian grid on $[4,6]$) was replayed as submitted, not recomputed independently; the referee's independent computation starts from the displayed certified amplitude (line 166). The counting recursions (`floor38.py`) were replayed. The argument that all paths of the same $(n,k)$ use the same bounding exponential (Dirichlet parameters, Jensen and Cauchy-Schwarz, lines 78) was read.

## Checked

Line 80: "Independently using rational exponential bounds I checked that this displayed lower amplitude gives $4(193209\cdot10^{-21})^2e^{-19^2/w^2}\ge10^{-61}$. The factor four counts four disjoint sites by reflection and coordinate interchange." Line 87: "Independently with rational positive exponential series and geometric tails I get $b(6,16,104)>35852/10^6$ and probability at least $10^{-928}$. For $a=T=z\ge6$, $\lambda=8z+12$, the rational comparison with $\lambda\ge60$, $z/\lambda\le1/8$, $z\ge6$ gives $b>1/40$." The script is `independent_aux.py`; its output prints "closed floor 35852 >= 1e-928", "later-time bracket >= 1/40" and "rounded amplitude 193209e-21 suffices for 1e-61". Line 153: the scalar replay passed "both main coherent floors"; "I also ran the smaller $\lambda=21$ grid, matching $10^{-68}$ on $[4,6]$." Line 87: the upper endpoint 0.999944565749 comes from accepted `z-retention` (f), tabulated in `z-table`.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

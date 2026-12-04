# Kurečić–Osborne disorder research session

3–4 December 2026. Start with the [offline conversation](chat/Conversation.html) or the [Markdown transcript](chat/Conversation.md). The transcript includes every user request through the archive request, recovered public progress updates and the research replies. For the first two assistant replies, it preserves recovered passages and marks the gaps and editorial summaries. The later three technical replies are included in full, with portable citations and local artifact links.

## Reports

| File | Subject |
|---|---|
| [Original 2018 paper](references/Kurecic_Osborne_1809.04341.pdf) | Stochastic integral representation for disordered dynamics |
| [Interacting chain](output/Interacting_Chain.pdf) | Local spin memory, rare resonances and fluctuations in the random-field XXZ chain |
| [Gaussian Anderson model](output/Anderson_Model.pdf) | Strong-disorder return and transfer, trace observables and comparisons |
| [Averaged channel in two and three dimensions](output/Anderson_Channel_2D_3D.pdf) | Exact series, Bessel representation, two-frequency formula, Kraus expansion and block continued fraction |
| [Time-domain calculations](output/Anderson_Time_Domain.pdf) | Measured return probabilities, method comparison including supersymmetry, and the control-variate benchmark |

The [continuum discussion](chat/04_continuum.md) contains the white-noise limit, Gaussian momentum integrals and the first scattering coefficient.

## Calculations and source material

- [Benchmark data](time_observables/benchmark.csv) and [return curves](time_observables/return_curves.pdf).
- [Reproduction commands and data dictionary](time_observables/README.md). Code, seeds, quadrature refinements, strong-disorder data and timing logs are beside it.
- [Proof manuscripts and appendices](disorder_work/) in Markdown, with TeX sources, build scripts and validation files under the original directories. The typesetting scripts reflect the original execution environment. The final TeX sources are available for local compilation.
- [Original deliverables](output/), including both previously distributed source/calculation ZIPs.
- [Integrity manifest](SHA256SUMS.txt) covers all other files. From the extracted archive root, run sha256sum -c SHA256SUMS.txt.

# Weather and climate of a charged particle

A film and an interactive page of the lattice particle in a magnetic field with Gaussian disorder,
`H = −A_φ + σ diag(v) − F·y` (J = 1; Landau gauge, flux φ = 2πα per plaquette). Everything here is
sampled on finite open patches. None of it is a theorem and none of it supports a row of `dag.md`.

| what | where |
|---|---|
| the film, 70 s, 1920×1080 | `out/magnetic.mp4` (master), `out/magnetic_small.mp4` |
| the page, one self-contained file | `page/index.html` |
| the design record | `DESIGN-BRIEF.md` |

## Rebuilding

    ./run_mag.sh                          # the launches and one kept potential each, into data/ (not in git)
    python test_mag.py                    # checks of the simulator
    python chan.py --check                # the compiled kernel against the simulator; its Gaussian generator
    ./run_chan.sh                         # the disorder average of the four launches, into data/<run>_ch/
    W=8 python film_mag.py render         # frames, into frames/
    python film_mag.py encode             # out/magnetic.mp4
    node page/test_sim.js                 # checks of the page's simulator against the Python one
    python page/build.py                  # page/index.html from template.html, sim.js, app.js, data/, fonts
    page/shots.sh <dir>                   # screenshots of seven states of the page

Python needs numpy, scipy, matplotlib; `page/build.py` also fonttools and brotli.

## The runs

| run | patch | flux | disorder | launch | potentials |
|---|---|---|---|---|---|
| `hall` | 161×161 | 1/16 | 0.5 | lowest Landau level at (−40, 0), force 0.05 up the page | 192 (one kept) |
| `hallm` | 161×161 | −1/16 | 0.5 | the same at (40, 0) | 96 |
| `orbit2` | 81×81 | 1/64 | 0.2 | Gaussian packet with a kick of 0.5 | 96 |
| `ring` | 81×81 | 1/16 | 0.3 | at the wall, energy window in the gap above the lowest Landau level | 192 |
| `still` | 29×29 | 1/8 | 3 | one site; long-time state by exact diagonalisation | 4000 |

## The disorder average

The lower and right-hand panels of the film and part II of the page show the output of the averaged channel
for each launch. There is no closed form for the Gaussian average on these patches (an integral over 6,561 or
25,921 site energies), so it is estimated: `chan.c` propagates antithetic pairs of potentials (v and −v, both
with the Gaussian law) and keeps, at every site of a window and every recorded time, the mean and the
standard error over pairs of the probability and of the site current. `mag.Chan` reads it and sets the current
to zero where it is not resolved, that is where (Jx/se)² + (Jy/se)² < 9. First pass, 12 December 2026:

| run | potentials | probability, median relative standard error | currents above the wind-map floor resolved |
|---|---|---|---|
| `hall_ch`, `hallm_ch` | 4,000 each | 3.2 % | 98 % and 99 % (floor 10⁻⁷) |
| `orbit2_ch` | 12,000 | 1.0 % | 99 % (floor 10⁻⁶) |
| `ring_ch` | 12,000 | 1.5 % | 99 % (floor 10⁻⁶) |

Rerunning `run_chan.sh` adds pairs to what is there. Checks: the kernel reproduces `sim_mag.py` on one potential
to the single precision that program stores (differences below 5·10⁻⁹); the generator's moments and tails on
40 million draws are within 1.5 standard errors of the Gaussian values; the old means of 96 or 192 independent
potentials agree with the new averages within their spread. The first version of the film, with means of 192
potentials, is kept in `out/v1/`.

## What was looked for and not found

The mean current of a site launch does not settle into a circulation. On the bipartite lattice with a
symmetric disorder law the mean long-time current of a site launch vanishes (the staggered gauge change
maps `H(v)` to `−H(−v)`); `still` shows none beyond 2.4 standard errors. The derivation is the owner
model's and is unrefereed; REPORT57, also unrefereed, states the same.

## A link can name a state of the page

`index.html#preset=orbit&style=wind&t=150&scene=coast&cstyle=chart&k=40&hold`
(`preset`: hall, orbit, coast; `style`, `cstyle`: chart, wind; `t`: time to run to; `scene`: hall, hallm,
orbit, coast; `k`: recorded frame; `sign`: field reversed; `hold`: paused).

Fonts: Old Standard TT and Abril Fatface (SIL Open Font Licence, `fonts/`), Cutive Mono (`../fonts`).
Credits: U.S. Weather Bureau surface analyses, 1940; Fernanda Viégas and Martin Wattenberg, *Wind Map*, 2012.

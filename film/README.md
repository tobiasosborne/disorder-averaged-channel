# The film

`film.mp4`: 86 seconds, 1920 × 1080, 24 frames a second, with sound and without narration. It shows
the disorder-averaged probability of finding a particle at each site of a lattice, in one, two and three
dimensions, for H = −J·A + σ·diag(v) with independent standard Gaussian v.

**Everything in it is sampled.** Each mark is an average over a finite number of potentials on a finite
patch. The film shows what those samples did. It is not a result of the project in the sense of `dag.md`,
it proves nothing, and no statement of the paper rests on it. Every frame carries the words "sampled, not a
theorem".

## The seven shots

| shot | seconds | what is drawn |
|---|---|---|
| overture | 5.5 | the first sampled potential on 129 × 129 sites: a dot for each site, filled above zero, open below, its size the magnitude |
| one potential | 9.4 | isolines of \|ψ\|² for that one potential, one line for each factor of ten, at σ = 2.309 J |
| the average | 9.5 | left, the same single potential at J t = 64; right, the plain mean over the first N potentials as N grows from 1 to 480 |
| plate I | 15.8 | one dimension, σ = 0.5 J, 1 J, 2.309 J: isolines in space (across) and time (up), and the section at the present instant |
| plate II | 16.3 | two dimensions, σ = 2.309 J: isolines on 193 × 193 sites, the section through the origin, the probability outside the square of radius 10 (the project's benchmark observable), and the same instant at σ = 1 J and 6 J |
| plate III | 15.5 | three dimensions, σ = 2.309 J and 8 J: horizontal sections at six heights, and the root mean square distance |
| finale | 14.0 | the root mean square distance against time at σ = 2.309 J in one, two and three dimensions |

Blue is always the same particle with no disorder (its front at 2 J t sites, or its exact curve). Rose is
the average, green one potential. The clock t(s) = τ(e^{κs} − 1) runs evenly at first and then by factors.

## The runs

| run | lattice | σ/J | patch | potentials | to J t | arithmetic |
|---|---|---|---|---|---|---|
| d1_s0500 | chain | 0.5 | 1401 sites | 3000 | 1000 | double |
| d1_s1000 | chain | 1 | 801 | 6000 | 1000 | double |
| d1_s2309 | chain | 2.309 | 401 | 12000 | 1000 | double |
| d2_s1000 | square | 1 | 385 × 385 | 120 | 1000 | double |
| d2_s2309 | square | 2.309 | 257 × 257 | 480 | 1000 | double |
| d2_s6000 | square | 6 | 97 × 97 | 1500 | 1000 | double |
| d3_s2309 | cubic | 2.309 | 101³ | 96 | 150 | single |
| d3_s8000 | cubic | 8 | 65³ | 144 | 150 | single |

Each potential is propagated from one stored instant to the next by a Chebyshev expansion of the propagator
(`sim.py`), which is exact to rounding on the finite patch. The seed is 20261204. The plates average each
mean over the symmetries of the lattice (reflection; the eight symmetries of the square; the 48 of the cube);
the shot "the average" uses no symmetry.

What the reader should know before trusting a frame:

- **Finite patches.** The patches have open edges. In three dimensions at σ = 2.309 J the root mean square
  distance reaches 25.6 sites at J t = 150 on a cube of half-width 50, so the outer isolines of the last
  seconds of plate III have met the edge. The three-dimensional runs stop at J t = 150 because of cost; the
  finale says so.
- **Few potentials in three dimensions.** 96 and 144, against 480 to 12000 elsewhere. The outer isolines of
  plate III are rougher for that reason, and the lowest decade shown there is 10⁻⁶, not 10⁻⁷.
- **What the film does not say.** That the particle has "stopped" in two dimensions: at J t = 1000 the root
  mean square distance is 17.5 sites and still growing. Nor in three dimensions at σ = 8 J: it is 3.6 sites at
  J t = 150 and still growing slowly. The captions say "still creeping" in both places.
- **Root mean square distance is not extent.** In one dimension it stops near 2.5 sites while the isoline of
  10⁻⁷ lies hundreds of sites out at weak disorder.

## Checks (`test_sim.py`)

Output of `uv run --with numpy --with scipy --with numba python test_sim.py` on 5 December 2026:

    free 2D, t=12: max abs error 2.4e-15                         (against the product of Bessel functions)
    disordered 9x9 patch, t=500: max abs amplitude error 2.3e-13 (against exact diagonalisation; a check of code)
    3D 21^3, t=150: max abs density difference single vs double 5.5e-09
    compiled kernels against the plain ones: 1.9e-15, 4.4e-16, 1.8e-07 (single precision) in dimension 1, 2, 3

The 9 × 9 patch is a check of the code and nothing else.

## Sound (`sound.py`)

One rule. For a distribution p let L_j be the radius beyond which the particle is found with probability
10⁻ʲ, j = 1, …, 6 (the escape probability read backwards). Voice j has the pitch of a string of length
r0 + L_j: f_j = 880 Hz / (1 + L_j / r0), r0 = 40 sites. At time zero the six voices are in unison; as the
distribution spreads they sink and part; where it stops they hold and ring down to a quiet chord. A thin tone
follows the front with no disorder until it leaves the sheet. A tick marks J t = 1, 10, 100, 1000, at
2640 Hz in one dimension, 3300 Hz in two and 3960 Hz in three. There is no music.

## Reproducing

    cd film
    uv run --with numpy --with scipy --with numba python sim.py --dim 2 --R 128 --sigma 2.309 \
        --tmax 1000 --kappa 7 --frames 320 --samples 480 --workers 6 --out data/d2_s2309   # one run; see the table
    uv run --with numpy --with scipy --with matplotlib python render.py frames plate2 8     # one shot
    ffmpeg -framerate 24 -i frames/plate2/%05d.png -c:v libx264 -crf 18 -pix_fmt yuv420p out/plate2.mp4
    uv run --with numpy --with scipy --with matplotlib python sound.py                      # sound.wav

The data (1.6 GB), the frames and the intermediate videos are not in the repository; the scripts regenerate
them. `render.py list` prints the shots and their lengths.

## Design

`DESIGN-BRIEF.md` records the claim, the directions that were considered, the one chosen and why. The plates
follow the isoline charts of Heinrich Berghaus' *Physikalischer Atlas* (Gotha, Justus Perthes): a cream
sheet, a double rule, spaced capitals, one hue washed in steps with ink lines, labels riding on the lines,
and sections beside the map. A first cut was shown to a reader who had not seen it being made; the caption of
plate III, the labels of its chart, the header of the third shot, the size of the small type and the missing
axis titles were changed after that reading.

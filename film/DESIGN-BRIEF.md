# Design brief: the film of the disorder-averaged dynamics

medium: motion-video (with sound)
ambition: a film of about 86 seconds, 1920 × 1080, 24 frames a second, with no narration, in which
every mark and every tone is computed from the simulation. Constraint: the owner was away, so the
direction was chosen without them.

## Claim
Averaged over a Gaussian potential of strength σ = 2.309 J, a particle that starts on one lattice site
is stopped within a few sites in one dimension, is still creeping outward at J t = 1000 in two, and has
not stopped by the end of the run in three; drawn as isolines of probability, one line per factor of ten,
the first two freeze and the third does not.

## Material
- The averaged probability E|⟨x|e^{−itH}|0⟩|² at every site and at 201 to 321 times per run, from
  Chebyshev propagation of sampled potentials (`sim.py`): chains of 401, 801 and 1401 sites, a square of
  257 × 257, cubes of 101³ and 65³; 96 to 12000 potentials per run.
- One potential by itself, and the evolution in it; 480 snapshots at one instant for the shot in which
  the average is built up.
- The closed form with no disorder (products of Bessel functions), which gives the blue front.
- The project's observable, the escape probability, which gives the sound.
- The project's typefaces and paper (`paper/fonts`, ink #1C1B1A on #F3F1EB).

## Situation
A physicist opening the repository, on a laptop, once or twice, with or without sound. It must read
without sound, and a paused frame must be a finished chart.

## Directions offered
1. inspiration: Heinrich Berghaus, Physikalischer Atlas (Gotha, Justus Perthes; the meteorological
   plates of the 1880s edition)  tone: patient, exact, wistful
   translation: the density is a map. Isolines at every decade of probability, a hairline at every
   half decade, a flat wash between lines, a neatline with lattice ticks, insets and sections on the same
   sheet. Time moves the lines; where the particle is localised the map stops changing.
2. inspiration: Akira Tonomura's single-electron build-up of an interference pattern (Hitachi, 1989)
   tone: sparse, cumulative, astonished
   translation: the average assembled one potential at a time, each sample a scatter of detection
   events. Kept as one shot (the average over N potentials), not as the grammar of the whole.
3. inspiration: Ryoji Ikeda's data films (datamatics, test pattern)
   tone: cold, dense, relentless
   translation: the lattice as a raster of cells, black and white, strobing with the phase.
   Rejected: it shows the single unitary evolution well and the average badly, and its tone is wrong for a
   result about things coming to rest.

## Choice
chosen: Berghaus
why: (mine; the owner was away) the subject is a scalar field on a lattice that spreads and stops, over
seven decades of magnitude. An isoline map shows seven decades at once, shows stopping as stillness, and
a paused frame is a chart one can read numbers from.
rejected: Tonomura as a grammar (one shot kept); Ikeda (above).

## Grammar
- isolines, one per decade, in ink; the half decade as a hairline; no gradient
- stepped washes of one hue between the lines, darker towards the summit
- labels ride on the lines themselves (10⁻¹ … 10⁻⁶ on the upward axis)
- a neatline with ticks every 4 and 16 sites; a faint graticule
- a section through the origin under the map, and insets at other disorders, on the same sheet
- plate headers in spaced capitals with a double rule; a footer that says what was sampled
- three dimensions as a stack of floors (horizontal cuts at heights 0, 8, …, 40), drawn in axonometry
- one dimension as a space-time chart: space across, time up
- time runs linearly at first and exponentially later, t(s) = τ(e^{κs} − 1), and the clock says so
colour: rose = the averaged probability; cyan = the same particle with no disorder; green = one potential
  alone; ink and paper from the project's paper. Nothing else is coloured.
type: Jost (plate titles and labels, spaced capitals), Commissioner (text), Cutive Mono (numbers).
idea: a quantum channel drawn as an atlas plate that slows to a stop.

## Sound
One rule (`sound.py`): voice j has the pitch of a string of length r0 + L_j, where L_j is the radius
beyond which the particle is found with probability 10⁻ʲ. All six voices start in unison, sink and part as
the distribution spreads, and ring down to a quiet held chord when it stops. An exponentially localised
profile gives a piece of an undertone series. A thin tone follows the front with no disorder until it
leaves the sheet; a tick marks each decade of time. No music is added.

## Checks
(completed in the section "Checks" of README.md in this directory)

## Critique and changes
A reader who had not seen the piece being made (a Sonnet subagent with the critic's brief) read the first
cut. Changed after it: the caption of plate III said the particle "has stopped" at σ = 8 J while its curve
was still rising, and now says it has moved less than four sites and still creeps; the labels of that chart
no longer collide; the third shot has its own header; small type raised from 12.5 to 14.5 px; axis titles
(sites from the start, J t) added; the string length r0 raised from 20 to 40 sites so that the lowest voices
stay above 100 Hz; the decade tick has a different pitch in each dimension. Not changed: the slow opening
seconds of each plate (the clock is the data's own), and the density of the three-dimensional sheets.

## Taste notes
The owner asked for "a gorgeous video of the dynamics in 1d, 2d and 3d using the best methods that you
can". Nothing else was said about taste for this piece.

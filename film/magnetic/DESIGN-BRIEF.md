# Design brief: Weather and climate of a charged particle

medium: motion-video, web
ambition: a 70-second film without narration, and a page that solves the lattice Schrödinger equation
while the reader watches and replays the recorded mean over the sampled potentials. No sound yet.

## Claim
On the square lattice with flux 1/16 per plaquette and Gaussian disorder 0.5 J, a packet of the lowest
Landau level pushed up the page with force 0.05 J per site goes across the page instead: the mean of 192
potentials moves from (−40, 0) to (21, 4) in 500 units of time, where the clean drift F/φ would reach 24;
turning the field over reverses the drift. Sampled, not a theorem.

## Material
Sampled runs in `data/` (written by `sim_mag.py`): `hall`, `hallm` (field reversed), `orbit2` (a kicked
packet at flux 1/64), `ring` (a launch at the wall, in the gap between the two lowest Landau levels),
`still` (exact-diagonalisation plateau, 4,000 potentials). Per run: mean probability and mean bond
currents at every recorded time, one kept potential with its fields, the track of the centre in every
potential. The smoothed energy landscape (potential averaged over the packet, less the work of the force).
The same simulator in JavaScript (`page/sim.js`), checked against the Python one.

## Situation
A physicist and their collaborators, at a desk, on a large screen; the film in a talk or a repository,
the page opened from the repository.

## Directions offered
1. inspiration: U.S. Weather Bureau daily surface analyses, 1940   tone: exact, busy, official
   translation: the landscape is the pressure field (isobars with fat numerals, H and L), the probability
   current is the wind (barbs, a feather per decade), the probability of one potential is a green wash.
2. inspiration: bubble-chamber plates and their line-drawing readings, Berkeley 1959   tone: dark, sparse, forensic
   translation: tracks of the centre in each sampled potential as curled tracks on a plate, with a reading beside it.
3. inspiration: Fernanda Viégas and Martin Wattenberg, Wind Map, 2012   tone: quiet, flowing, nocturnal
   translation: chalk streaks on slate carried by the mean current; rose lines of equal mean probability.

## Choice
chosen: 1 and 3 together, as the two halves of one idea
why: the user: "actually they are all good. I do like C and A a bit more though"; and of the medium:
"the final piece should be both a film and an interactive page. in both a and c style".
rejected: 2, not disliked; liked a little less.

## Grammar
idea: weather is one potential (the chart); climate is the mean over potentials (the wind map).
- isobars every fixed step of the smoothed landscape, in hundredths of J, numerals in Abril Fatface on a paper patch
- H and L at the extrema of the landscape
- wind barbs pointing with the current, circle at the head; a full feather per decade above the floor, a short one per half decade
- a brown base map: a dot per site, a line every ten sites
- wash of one tone per decade of probability
- wind map: streaks advected by the mean current, speed on a scale of decades, born where the current is, fading trails
- the track of the centre, marked every 100 units of time
- every plate carries its parameters in typewriter type, and "SAMPLED, NOT A THEOREM"
colour: green = one potential; rose = the mean over potentials; ink #161514; paper #EDF1EE; slate #20252B (wind-map ground); brown #A8644A (base map, rules of controls)
type: Old Standard TT (text, titles), Abril Fatface (isobar numerals), Cutive Mono (parameters)

## Checks
- Simulator: norm drift 6·10⁻⁸; continuity residual 2.5·10⁻⁵; clean drift 3.07 against 3.056 expected.
  JavaScript simulator: identical clean drift, forward–back error 3·10⁻¹⁴, Bessel values to 12 digits.
- Removed from the first plan, because the data do not show it: a settled mean circulation of a site
  launch. The mean plateau current of a site launch is zero by the staggered symmetry of the lattice, and
  4,000 sampled potentials show none beyond 2.4 standard errors. The circulation shown is that of the
  drifting packet, of the orbit, and the one-way flow at the wall.
- The wall launch from the lowest Landau level stuck at the wall; the launch in the gap goes round.
- Page: seven states screenshotted in headless Chrome at 1280 px and the default state at 390 px; no script
  errors. Found and fixed: live wind map brightest where streaks converged, not where the current was
  (streaks are now born where the current is, floor raised to that of the barbs); isobars too dense at the
  wall launch; the centre track of a ring is meaningless and is not drawn there; reversing the field now
  mirrors the launch point.
- 12 Dec 2026, second version: the climate panels now show the disorder average estimated from 4,000 to
  12,000 potentials with a standard error at every site (chan.c), in place of means of 96 or 192; streaks and
  barbs are drawn only where the current exceeds three standard errors. The braided streams of the first
  version were sampling noise and are gone.
- Not done: a critic with fresh eyes; sound.

## Taste notes
- 12 Dec 2026, of the first film and page: "wow, yeah that is pretty cool"; then, of the means of 192
  potentials: "I would rather the full disorder averaged channel be computed then the current, and probability
  plots as before." A mean of a couple of hundred draws is not the object; show the average itself, converged.
- 12 Dec 2026, of the three studies: "actually they are all good. I do like C and A a bit more though".
- 12 Dec 2026: "the final piece should be both a film and an interactive page. in both a and c style".

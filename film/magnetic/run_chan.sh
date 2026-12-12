#!/bin/bash
# The disorder average for the four launches of the film and the page, from antithetic pairs of potentials
# (chan.py, chan.c). Rerunning adds pairs to what is there. SAMPLED, with a standard error at every site.
cd "$(dirname "$0")"; mkdir -p logs
export UV_CACHE_DIR=../../.uv-cache
T=${T:-9}; PY="nice -n 5 uv run --quiet --with numpy --with scipy python chan.py --threads $T"
$PY --like hall   --crop -62 62 -20 20 --pairs ${HALL:-2000}  >> logs/hall_ch.log 2>&1
$PY --like ring                        --pairs ${RING:-6000}  >> logs/ring_ch.log 2>&1
$PY --like orbit2                      --pairs ${ORBIT:-6000} >> logs/orbit2_ch.log 2>&1
$PY --like hallm  --crop -62 62 -20 20 --pairs ${HALL:-2000}  >> logs/hallm_ch.log 2>&1
echo ALL DONE >> logs/hallm_ch.log

#!/bin/bash
set -e
p=theory/large_t/scratch32
case "$1" in
    benchmark) physics=(--h 0.43308791684711995 --s 1.308637871050 --kappa .22611) ;;
    strong) physics=(--h .0625 --s 3.3765064448847295 --kappa .9) ;;
    *) exit 2 ;;
esac
case "$2" in
    coarse) mesh=(--step .25 --radius 10 --lead 64 --tail 1e-10) ;;
    fine) mesh=(--step .125 --radius 12 --lead 96 --tail 1e-12 --compress) ;;
    *) exit 2 ;;
esac
shift 2
exec bash "$p/runenv.sh" "$p/riccati32.py" "${physics[@]}" "${mesh[@]}" --order 8 "$@"

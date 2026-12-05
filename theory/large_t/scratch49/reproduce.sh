#!/usr/bin/env bash
# Run from scratch49. All commands are single-threaded and sequential.
set -eu
source limits.sh
free -g
p=$(realpath ../exp2/raw/.venv/bin)/python
go() { nice -n 10 "$p" "$@"; }
nice -n 10 g++ -O3 -std=c++17 -fPIC -shared cheb.cpp -o libcheb49.so
nice -n 10 g++ -O3 -std=c++17 -fPIC -shared moments32.cpp -o moments32.so
go exact.py > exact.log
go checks.py > checks.log
for j in 0 1; do go fasted.py "$j" evd > "fulltime$j.log"; done
for j in 2 3 9; do go time_ed.py "$j" > "timed$j.log"; done
go angular.py B 12 .25 8 4 8 > angularB.log
go angular.py C 16 .25 8 4 8 16 > angularC.log
go stable.py F 20 .25 8 8 16 > stableF.log
go later.py C 16 .25 > laterC.log
go later.py F 20 .25 > laterF.log
go high.py C 16 .25 > highC.log
go high.py F 20 .25 > highF.log
go charge.py C > chargeC.log
go charge.py F > chargeF.log
go controls.py > controls.log
go cheb.py > cheb.log
go large.py > large.log
go tables.py radial > radial_tables.log
MPLCONFIGDIR="$PWD/.mpl49" go figure.py
for n in 4 8 16; do go envtree.py 16 "$n" .3 .1 .03 > "env$n.log"; done
go safeguard.py 16 4,8 .3 .1 .03 > safe48.log
go safeguard.py 16 16 .3 .1 .03 > safe16.log
go repeat.py 4 > repeat4.log
go repeat.py 8 > repeat8.log
go tables.py tree > tree_tables.log
go ref32.py > ref32.log
go grid32.py check > gridcheck.log
go fastprobes.py > fastprobes.log
go fast32.py check > fast32check.log
go grid32.py 8 600 > grid8.log
go grid32.py 16 1800 > grid16.log
go safeguard.py 32 4 .3 > safe32b3.log
go safeguard.py 32 4 .1 .03 > safe32low.log
go safeguard.py 32 8 .3 > safe32n8b3.log
go -c "from safeguard import run_safe; run_safe(32,16,.3,'response')" > safe32n16resp.log
go fast32.py 16 .3 bulk surface > fast32n16b3.log
go fast32.py 16 .1 bulk surface response > fast32n16b1.log
go fast32.py 16 .03 bulk surface response > fast32n16b03.log
for b in .1 .03; do go fast32.py 8 "$b" bulk surface response; done > fast32n8.log
for i in 9 0 1 2 3; do go ref32cv.py "$i"; done
go bigtable.py > bigtable.log
go replay.py > replay.log
go edges.py C > edgesC.log
go edges.py F > edgesF.log
go tie.py C > tieC.log
go tie.py F > tieF.log

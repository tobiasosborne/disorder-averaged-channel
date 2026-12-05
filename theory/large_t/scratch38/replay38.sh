#!/usr/bin/env bash
# From any directory. The caller can set niceness for the whole replay.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=3 REPLAY=1
unset R38_TAG R38_CLOSURE R38_LARGE R38_TINY
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
if [[ "${1:-}" == --full ]]; then
    python3 -S packed.py 36 2>"$tmp/degree36" | cmp - taylor36.out
    python3 -S packed.py 38 2>"$tmp/degree38" | cmp - taylor38.out
    head -n 8 taylor38.out | cmp - taylor36.out
    for checker in groups large closure; do
        g++ -std=c++17 -O3 -fopenmp -ftrapv "$checker.cpp" -o "$tmp/$checker"
    done
    RMS_EXEC="$tmp/large" python3 -S ../scratch30/independent.py > "$tmp/small"
    python3 -S smallclosure.py "$tmp/closure" "$tmp/large" >> "$tmp/small"
    cmp "$tmp/small" small.out
    gzip -dc ../scratch30/refined.txt.gz | "$tmp/groups" /dev/stdin 16 10 30 ../scratch30/refined.weights | cmp - groups.out
    gzip -dc enlarged.txt.gz | "$tmp/large" /dev/stdin 8 12 16 ../scratch30/refined.weights | cmp - large.out
    gzip -dc ../scratch30/refined.txt.gz | "$tmp/closure" /dev/stdin 8 12 17 ../scratch30/refined.weights | cmp - closure.out
    gzip -dc enlarged.txt.gz | "$tmp/closure" /dev/stdin 8 12 17 wide.weights | cmp - wide.out
fi
python3 -S current.py verify | cmp - current.out
python3 -S sinc38.py | cmp - sinc.out
python3 -S shape.py | cmp - shape.out
python3 -S prefix.py
python3 -S large_prefix.py
R38_CLOSURE=1 python3 -S large_prefix.py
R38_TAG=wide python3 -S large_prefix.py
python3 -S taylor.py 34 2>"$tmp/taylor.counts" | cmp - taylor34.out
cmp "$tmp/taylor.counts" taylor34.log
python3 -S remainder.py | cmp - remainder.out
python3 -S remainder.py 38 | cmp - remainder38.out
python3 -S signedtail.py | cmp - signedtail.out
python3 -S taylor_rows.py | cmp - taylor_rows.out
python3 -S shortrows.py | cmp - shortrows.out
python3 -S obstruction.py | cmp - obstruction.out
python3 -S floor38.py check 4 6 19 2048 35 | cmp - floor19.out
python3 -S farloop.py | cmp - farloop.out
python3 -S virgin.py | cmp - virgin.out
python3 -S lift.py check lift_111_18_6.json.gz | cmp - lift6.out
python3 -S tables.py | cmp - table.out
echo 'PASS report 38'

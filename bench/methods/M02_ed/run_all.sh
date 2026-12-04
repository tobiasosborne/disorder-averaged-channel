#!/usr/bin/env bash
# Runs each group in its own bounded subprocess. Set M02_RESUME=1 to keep completed groups.
set -euo pipefail
cd "$(dirname "$0")"

group() {
    local disorder=$1 half_width=$2 boundary=$3 samples=$4
    local status=0
    local resume=()
    if [[ "${M02_RESUME:-0}" == 1 ]]; then
        resume=(--resume)
    fi
    while true; do
        ./run.sh group --W "$disorder" --L "$half_width" --boundary "$boundary" --samples "$samples" "${resume[@]}" && return
        status=$?
        if [[ $status != 75 ]]; then
            return "$status"
        fi
        resume=(--resume)
    done
}

./run.sh tiny --radius 1
./run.sh tiny --radius 2
./run.sh partial
for disorder in 1 2 4 8 16; do
    for boundary in dirichlet periodic; do
        small=256
        if [[ $disorder == 8 || $disorder == 16 ]]; then
            small=768
        fi
        group "$disorder" 8 "$boundary" "$small"
        group "$disorder" 12 "$boundary" 96
        group "$disorder" 16 "$boundary" 40
    done
done
for disorder in 8 16 1 2 4; do
    large=8
    if [[ $disorder == 8 || $disorder == 16 ]]; then
        large=24
    fi
    for boundary in dirichlet periodic; do
        group "$disorder" 24 "$boundary" "$large"
    done
done
./run.sh summarize

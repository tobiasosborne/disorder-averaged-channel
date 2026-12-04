#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p data
available() {
    [[ "${M21_RESUME:-0}" == 1 && -s "$1" ]]
}
case "$1" in
molecule)
    ./run.sh molecule.py --cell 1 --power 8 --nk 256 --eta 1e-8 --out data/molecule_cpa.csv
    for cell in 1 2 3 4; do
        ./run.sh molecule.py --cell "$cell" --spectrum --out "data/molecule_c${cell}.csv"
        if ((cell > 1)); then
            ./run.sh molecule.py --cell "$cell" --power 10 --nk 24 --out "data/molecule_fine_c${cell}.csv"
        else
            ./run.sh molecule.py --cell 1 --power 8 --nk 128 --out data/molecule_fine_c1.csv
        fi
    done
    ;;
dynamics)
    for w in 8 16 4 2 1; do
        case "$w" in
            1) width=82; samples=64 ;;
            2) width=72; samples=64 ;;
            4) width=58; samples=64 ;;
            8) width=46; samples=128 ;;
            16) width=38; samples=128 ;;
        esac
        for cell in 1 2 3 4; do
            out="data/core_w${w}_c${cell}.csv"
            if [[ "${M21_RESUME:-0}" == 1 && -s "$out" ]]; then continue; fi
            batch="$samples"
            if ((w == 4 && cell == 1)); then batch=96; fi
            ./run.sh dynamics.py --w "$w" --cell "$cell" --halfwidth "$width" --tmax 64 \
                --samples "$batch" --out "$out"
        done
    done
    for w in 8 16; do
        case "$w" in
            8) width=78 ;;
            16) width=60 ;;
        esac
        out="data/long_w${w}_c4.csv"
        if [[ "${M21_RESUME:-0}" == 1 && -s "$out" ]]; then continue; fi
        ./run.sh dynamics.py --w "$w" --cell 4 --halfwidth "$width" --tmin 128 --tmax 256 \
            --samples 24 --out "$out"
    done
    ;;
checks)
    if ! available data/validation.json; then ./run.sh validate.py; fi
    if ! available data/scalar_w8.csv; then
        ./run.sh dynamics.py --w 8 --cell 1 --orbitals 1 --halfwidth 64 --tmin 128 --tmax 256 \
            --samples 96 --seed 6210 --out data/scalar_w8.csv
    fi
    if ! available data/scalardomain_w8.csv; then
        ./run.sh dynamics.py --w 8 --cell 1 --orbitals 1 --halfwidth 84 --tmin 128 --tmax 256 \
            --samples 24 --seed 6210 --out data/scalardomain_w8.csv
    fi
    for w in 1 2 4 8 16; do
        case "$w" in
            1) width=103 ;;
            2) width=93 ;;
            4) width=77 ;;
            8) width=68 ;;
            16) width=54 ;;
        esac
        out="data/domain_w${w}_c4.csv"
        if ! available "$out"; then
            ./run.sh dynamics.py --w "$w" --cell 4 --halfwidth "$width" --tmin 32 --tmax 64 \
                --samples 12 --out "$out"
        fi
    done
    for w in 8 16; do
        case "$w" in
            8) width=99; orbital_width=42 ;;
            16) width=79; orbital_width=33 ;;
        esac
        out="data/longdomain_w${w}_c4.csv"
        if ! available "$out"; then
            ./run.sh dynamics.py --w "$w" --cell 4 --halfwidth "$width" --tmin 128 --tmax 256 \
                --samples 6 --out "$out"
        fi
        for cell in 1 4; do
            for m in 4 8 16; do
                samples=32
                if ((m == 16)); then samples=24; fi
                out="data/orbits_w${w}_c${cell}_m${m}.csv"
                if available "$out"; then continue; fi
                ./run.sh dynamics.py --w "$w" --cell "$cell" --orbitals "$m" \
                    --halfwidth "$orbital_width" --tmax 32 --samples "$samples" --out "$out"
            done
        done
    done
    ;;
typical)
    for w in 4 8 16; do
        for cell in 1 2; do
            ./run.sh typical.py --w "$w" --cell "$cell" --eta .08 --out "data/typ_w${w}_c${cell}.csv"
        done
    done
    for cell in 1 2; do
        ./run.sh typical.py --w 16 --cell "$cell" --eta .04 --energies 2048 --out "data/typ_refine_w16_c${cell}.csv"
    done
    ;;
*) exit 2 ;;
esac

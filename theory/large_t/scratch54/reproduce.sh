#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
exec nice -n 10 bash -c '
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_THREAD_LIMIT=3 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 modify_prefix.py
g++ -std=c++17 -O3 -fopenmp -ftrapv -I../scratch30 prefix.cpp -o prefix
g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared time.cpp -o time.so
free -g
/usr/bin/time -v bash -c "gzip -dc ../scratch30/refined.txt.gz | ./prefix /dev/stdin 8 12 30 ../scratch30/refined.weights > prefix_table.out" 2> prefix.time
python3 finite.py prefix_table.out > finite.csv 2> budget.txt
python3 constants.py > constants.out
python3 sample.py 1 800 54100 > rate1.csv
python3 sample.py .3 800 54030 > rate03.csv
python3 sample.py .1 600 54010 > rate01.csv
python3 sample.py .03 360 54004 > rate003.csv
python3 fields.py > fields_final.csv
python3 strong.py > strong.out
python3 stats.py rate1.csv rate03.csv rate01.csv rate003.csv > stats.out
python3 chart.py
python3 verify.py > verify.out
for part in finite samples fields; do
    python3 tables.py "$part" > "$part.md"
done
'

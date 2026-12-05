#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
fast=/home/tobias/.cache/uv/archive-v0/ec9Y4js2cmKs_VJn/lib/python3.12/site-packages
if [[ -f "$fast/numpy/__init__.py" ]]; then export PYTHONPATH="$fast${PYTHONPATH:+:$PYTHONPATH}"; fi
exec nice -n 10 python3 "$@"

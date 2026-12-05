#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
source ../scratch49/limits.sh
p="$(realpath ../exp2/raw/.venv/bin)/python"
nice -n 10 "$p" rerun_radial.py > rerun_radial.log
nice -n 10 "$p" exact_checks.py > exact_checks.log
nice -n 10 "$p" ../scratch49/checks.py > report_checks.log
nice -n 10 "$p" -u audit_data.py > audit_data.log
nice -n 10 "$p" rerun_repeat.py > rerun_repeat.log

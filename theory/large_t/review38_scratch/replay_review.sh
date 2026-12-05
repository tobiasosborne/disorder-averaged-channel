#!/usr/bin/env bash
# Stage the author script, including its generated prefix files, under review scratch.
set -euo pipefail
review_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
project_theory="$(dirname "$review_dir")"
stage_dir="$(mktemp -d "$review_dir/stage.XXXXXX")"
trap 'rm -rf -- "$stage_dir"' EXIT
cp -a -- "$project_theory/scratch38" "$stage_dir/scratch38"
ln -s -- "$project_theory/scratch30" "$stage_dir/scratch30"
ln -s -- "$project_theory/review30_scratch" "$stage_dir/review30_scratch"
cd "$stage_dir/scratch38"
export TMPDIR="$stage_dir"
nice -n 10 bash replay38.sh "$@"

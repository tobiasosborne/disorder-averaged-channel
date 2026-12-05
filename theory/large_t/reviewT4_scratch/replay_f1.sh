#!/usr/bin/env bash
# Stage the frozen inputs so no author files receive working outputs.
set -euo pipefail
scratch_dir=$(cd "$(dirname "$0")" && pwd)
source_dir=$(cd "$scratch_dir/../scratch30" && pwd)
stage_dir=$(mktemp -d "$scratch_dir/.f1-replay.XXXXXXXX")
trap 'rm -rf -- "$stage_dir"' EXIT
cp "$source_dir/reproduce.sh" "$source_dir/final.sha256" "$stage_dir/"
while read -r hash file; do
  if [[ ! -e "$stage_dir/$file" ]]; then
    mkdir -p "$stage_dir/$(dirname "$file")"
    ln -s "$source_dir/$file" "$stage_dir/$file"
  fi
done < "$source_dir/final.sha256"
for file in independent3.out floor.out currentpoly.out gram.out costs.out taylorcost.out final.horizons final.cert; do
  if [[ ! -e "$stage_dir/$file" ]]; then
    ln -s "$source_dir/$file" "$stage_dir/$file"
  fi
done
exec_cpus=${T4_CPUS:-4-7}
taskset -c "$exec_cpus" nice -n 10 bash "$stage_dir/reproduce.sh" "$@"

#!/usr/bin/env bash
# Stage the author's unmodified replay so its temporary files stay here.
set -euo pipefail
cd "$(dirname "$0")"
source_dir="$(realpath ../scratch30)"
stage="$(mktemp -d .report30-replay.XXXXXXXX)"
trap 'rm -rf -- "$stage"' EXIT
cp "$source_dir/reproduce.sh" "$source_dir/final.sha256" "$stage/"
while read -r hash file; do
    if [[ "$file" != reproduce.sh ]]; then
        mkdir -p "$stage/$(dirname "$file")"
        ln -s "$source_dir/$file" "$stage/$file"
    fi
done < "$source_dir/final.sha256"
for file in independent3.out floor.out currentpoly.out gram.out costs.out taylorcost.out; do
    ln -s "$source_dir/$file" "$stage/$file"
done
cpus=${REVIEW_CPUS:-0-2}
nice -n 10 taskset -c "$cpus" bash "$stage/reproduce.sh" "$@"

# Run from the repository root. Each Python job uses one core at nice level 10.
set -eu
p=theory/large_t/scratch32
r=theory/large_t/review32_scratch
bash "$p/run_profiles.sh" benchmark coarse --fast --d 1000 --xi .8 > "$r/rerun1000.txt"
for distance in 48 192; do
    bash "$p/runenv.sh" "$r/independent.py" "$distance" .20 9 > "$r/ind${distance}a.txt"
    bash "$p/runenv.sh" "$r/independent.py" "$distance" .125 12 > "$r/ind${distance}b.txt"
done
bash "$p/runenv.sh" "$r/gamma_check.py" > "$r/gamma.txt"
bash "$p/runenv.sh" "$r/scale.py" > "$r/scale.txt"
bash "$p/runenv.sh" "$p/bessel32.py" > "$r/bessel_rerun.txt"
bash "$p/runenv.sh" "$p/check32.py" > "$r/terminal_check.txt"
bash "$p/runenv.sh" "$p/cutoff32.py" > "$r/cutoff.txt"
bash "$p/runenv.sh" "$p/analyze.py" --c-strong .323 > "$r/tables.txt"
bash "$p/runenv.sh" "$p/constant_fit.py" "$p"/boundary-{coarse,fine,strong-coarse,strong-fine}.txt > "$r/constant-fits.txt"
bash "$p/runenv.sh" "$r/exact.py" > "$r/exact.txt"
bash "$p/runenv.sh" "$r/independent.py" 48 .20 9 grouped > "$r/ind48group.txt"
bash "$p/runenv.sh" "$p/boundary.py" --step .25 --radius 12 --depth 260 --lead 96 --dirichlet --delta .001 --hmax 4096 --dist > "$r/deeper.txt"
bash "$p/runenv.sh" "$p/constant_fit.py" "$r/deeper.txt" > "$r/deeper-fits.txt"

#!/bin/bash
# big.sh: U_g in the strict per-dot form on the killer trees (two spares on dot 0) and on random trees of 30 and 50 dots
cd "$(dirname "$0")"; python3 - <<'P'
import subprocess
with open('out/kill2.txt', 'w') as f:
    for l in subprocess.run(["python3", "../mine/universal.py", "70"], capture_output=True, text=True).stdout.splitlines():
        k, n, t = l.split('\t'); n = int(n)
        if n <= 35: f.write("0 1 %s 0-%d 0-%d\n" % (t, n, n+1))
P
python3 ../whyend/rgen.py random 30 12 91 last 2 > out/r30.txt; python3 ../whyend/rgen.py random 50 4 17 last 2 > out/r50.txt
TAIL=14 SW=30 STALE=25 out/climbbig 150 5 40 < out/kill2.txt > out/kill2.res; TAIL=14 SW=30 STALE=25 out/climbbig 150 14 40 < out/r30.txt > out/r30.res; TAIL=30 SW=40 STALE=200 out/climbbig 150 50 30 < out/r50.txt > out/r50.res
for x in kill2 r30 r50; do echo "$x: $(grep -c UNIVERSAL out/$x.res) of $(wc -l < out/$x.txt)"; python3 ../laststep/chkuniv.py out/$x.txt out/$x.res; done

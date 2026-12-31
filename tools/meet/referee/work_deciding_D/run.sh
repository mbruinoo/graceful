# Deciding read of Statement D. sh run.sh DIR   (4 threads; about 40 minutes in all, parts of about a minute)
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/decD}; mkdir -p $D; g++ -O2 -march=native -o $D/dd dd.cpp
for n in 22 23; do seq 0 39 | xargs -P4 -I{} sh -c "$D/dd all $n {} 40 > $D/a$n.{}"; done
seq 1 200 | xargs -P4 -I{} sh -c "$D/dd rand 54 60 1 {} 0 3000000 > $D/r0.{}"
seq 1 60  | xargs -P4 -I{} sh -c "$D/dd rand 54 61 1 {} 1 3000000 > $D/r1.{}; $D/dd rand 54 61 1 {} 2 3000000 > $D/r2.{}"
seq 1 150 | xargs -P4 -I{} sh -c "for k in 0 1 2; do $D/dd rand 24 53 2 1{} \$k 3000000 > $D/b\$k.{}; done"
seq 0 2 | xargs -P3 -I{} sh -c "$D/dd twoend 22 {} 3 45 > $D/t.{}"; $D/dd exact 313101313 > $D/e25; $D/dd refute 22 0 1 40 > $D/ref
for g in a22 a23 r0 r1 r2 b0 b1 b2 t; do cat $D/$g.* | awk -v g=$g '/pairs/{i=0;while($(++i)!="pairs");w+=$(i-1);p+=$(i+1);x+=$(i+3);f+=$(i+5);n+=$(i+7);l+=$(i+9)}END{print g": words "w" pairs "p" excluded "x" labelled "f" impossible "n" not decided "l}'; done
cat $D/e25 $D/ref; python3 second.py

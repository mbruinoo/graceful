# Reader B, INNER: my part of section 8 of inner_25dec.md.   sh run.sh DIR     (LONG=1: Lemma 2 for t = 13 to 15 too, about 40 minutes more)
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/inner}; mkdir -p $D; G="g++ -O3 -march=native -fopenmp"
$G -o $D/lemma1 lemma1.cpp; $G -o $D/lemma2 lemma2.cpp; $G -DFULLN=14 -o $D/lemma3 lemma3.cpp; $G -DFULLN=13 -o $D/follow follow.cpp; $G -o $D/tb test_build.cpp
python3 bounds.py
$D/lemma1 20 600 | tail -2                                             # Lemma 1, 1 to 2 minutes
$D/lemma2 big 28 24 600 | cut -c1-400                                  # Lemma 2, t >= 28
for c in 2 3 4 5 6 7; do $D/lemma2 big $c 24 600 | cut -c1-400; done   # t = 17 to 27
T16=1 $D/lemma2 big 2 24 600 | cut -c1-400                              # t = 16
LM=6 $D/lemma2 0 12 30 1200 | cut -c1-600; if [ -n "$LONG" ]; then LM=6 $D/lemma2 13 15 36 7000 | cut -c1-600; fi
$D/lemma3 0 48 14 60                                                   # Lemma 3
sh certs.sh $D; python3 verify.py $D/*.gz; python3 tamper.py $D/2000.gz                          # section 6
python3 test_table.py 1 40; python3 parity_text.py 1 30                # tests
python3 words.py 14000 17000 160 101 | $D/follow 1; python3 words.py 14000 40000 400 102 | $D/follow 0
python3 words.py 14000 15000 120 301 > $D/w; for m in 1 2 4 8 16 32 64 128 256 512 1024; do ONLY=$m $D/follow 1 < $D/w | grep -v LEFT; done       # every layout once, built

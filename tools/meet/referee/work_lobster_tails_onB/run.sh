# Referee on reader B, lobster tails.   sh run.sh DIR   (needs SCRATCH_URL for referee A's labellings; about 70 seconds on 4 cores)
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/tails_onB}; mkdir -p $D/o; g++ -O2 -march=native -w -o $D/paste paste.cpp
for f in lob_tails_refA_blocks lob_tails_refA_blocks59; do [ -f $D/$f ] || { python3 ../../../scratch/scratch.py get lobster/$f.gz $D/$f.gz; gunzip -f $D/$f.gz; }; done
python3 logic.py > $D/logic.txt &
{ for k in $(seq 0 23); do echo "$D/lob_tails_refA_blocks $k 24 73"; done; for k in $(seq 0 31); do echo "$D/lob_tails_refA_blocks59 $k 32 59"; done; } | xargs -P3 -L1 sh -c "$D/paste \$0 \$1 \$2 > $D/o/\$3_\$1"
wait; cat $D/logic.txt; python3 total.py $D/o/*
for f in lob_tails_refA_blocks lob_tails_refA_blocks59; do $D/paste $D/$f 0 1 4; done

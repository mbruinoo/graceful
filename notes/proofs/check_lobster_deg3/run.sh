# Reader B, Statement D: the check of lobster_deg3_27dec.md.   sh run.sh DIR     (needs SCRATCH_URL for the two lists)
# step n >= 54: about 40 s on 4 cores; base 41 to 53: about 4 minutes; exceptions: 0.1 s.   TESTS=1: the tests of section 7 too
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/deg3_B}; mkdir -p $D; S=../../../tools/scratch/scratch.py
for f in check tests lone; do g++ -O3 -march=native -std=c++17 -pthread -w -o $D/$f $f.cpp; done
[ -f $D/CERT ] || { python3 $S get deg3/certificate.gz $D/c.gz; gunzip -c $D/c.gz > $D/CERT; python3 $S get deg3/readerB_labels.gz $D/l.gz; gunzip -c $D/l.gz > $D/LABELS; }
$D/check $D/CERT $D/LABELS step 54; $D/check $D/CERT $D/LABELS base 41 53; $D/lone          # each must end with "0 open"; lone: exactly three pairs impossible
[ -z "$TESTS" ] || { cd $D; ./tests CERT 1; ./tests CERT 2; ./tests CERT whole LABELS 1 | tail -2
  awk '$1=="C"||NR%400!=0' CERT > fewer; ./check fewer LABELS step 54 | tail -2 || true          # one block in 400 left out: must not be complete
  awk '$1=="B"&&$11!=$12{t=$11;$11=$12;$12=t;print}' CERT > swapped; ./tests swapped spoil; }    # two places exchanged in each block: how many are refused

# referee on reader B, Statement D:  sh run.sh DIR   (needs SCRATCH_URL). step: 5 min on 4 cores; one base size: 2 min and more
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/deg3_onB}; mkdir -p $D; S=../../../scratch/scratch.py
for f in load smalltab stepB buildB exc exc2 solve1; do g++ -O3 -march=native -std=c++17 -pthread -w -o $D/$f $f.cpp; done
[ -f $D/CERT ] || { python3 $S get deg3/certificate.gz $D/c.gz; gunzip -c $D/c.gz > $D/CERT; python3 $S get deg3/readerB_labels.gz $D/l.gz; gunzip -c $D/l.gz > $D/LAB; }
$D/load $D; $D/smalltab $D 16                       # every piece tested from the definition; my own complete tables to 16 nodes
$D/stepB $D step 54                                 # must end with "jobs open 0"
$D/stepB $D close 21                                # my tables at 17 to 21 nodes, closed under joining and blocks (4 min, 2 GB)
for n in ${SIZES:-53 52 51 50 49 48 47 46 45 44}; do $D/stepB $D base $n $D/left$n; done    # left<n>: pairs that need a labelling of their own
$D/exc2; python3 sidemin.py                         # the three impossible pairs; smallest side = ceil(n/3)
$D/buildB $D step 4000 3; LO=41 HI=53 $D/buildB $D step 2500 11; for m in 26 25 22; do $D/buildB $D cut 1000 5 $m; done   # "not built": feed to buildB DIR again 0 0

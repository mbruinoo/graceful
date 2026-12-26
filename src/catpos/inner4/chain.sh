#!/bin/sh
# chain.sh N OUT T1 T2 ... : certificates for every tree with n >= N nodes and t in [T1,T2), [T2,T3), ... : in [T,T') the hypothesis n >= (N/T') t may be used. The last one, t >= the last T, has no hypothesis.
export OPENBLAS_NUM_THREADS=1; N=$1; O=$2; shift 2
while [ $# -gt 1 ]; do T0=$1 NU=$(python3 -c "import math;print(math.floor(1000*$N/$2)/1000)") python3 "$(dirname $0)/sizes.py" 900 320 > $O.$1; tail -1 $O.$1; shift; done
if [ -n "$LAST" ]; then T0=$1 python3 "$(dirname $0)/sizes.py" 900 320 > $O.$1 && tail -1 $O.$1; fi

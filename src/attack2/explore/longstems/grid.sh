#!/bin/bash
# grid.sh A CAP : opening search for K=2..6, M=1..6
A=$1; CAP=${2:-200000000}
for K in 2 3 4 5 6; do for M in 1 2 3 4 5 6; do echo "$K $M"; done; done | xargs -P 4 -n 2 sh -c "timeout 600 ./stemsearch \$0 $A \$1 open $CAP" 

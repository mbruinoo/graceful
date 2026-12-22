#!/bin/bash
# exactstep.sh < TREES: goes through ALL P lines of each tree; prints TREE P-lines lines-with-a-step (0 = the one-step claim fails there, exhaustively)
out/lines | grep FOUND | ${CK:-out/stepchk} | awk '{n[$1]++; if($3>0) g[$1]++} END{for(t in n) print t, n[t], g[t]+0}'

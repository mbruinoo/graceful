#!/bin/bash
# additions + bracket jumps (no removals), pieces <= 2, on the spiders still unbuilt by up-and-down (27..30 vertices)
sp(){ python3 -c "
a=[$1,$2,$3];e=[];v=1
for L in a:
    p=0
    for i in range(L): e+= [p,v]; p=v; v+=1
print(*e)"; }
for t in "3 4 19" "4 4 18" "3 5 19" "4 4 19" "4 8 15" "5 7 15" "6 6 15" "4 4 20" "4 12 12" "5 7 16" "6 6 16" "3 13 13" "4 8 17" "4 12 13" "5 10 14" "6 6 17"; do
  echo -n "S($t) add+jumps: "; JUMP=1 TARGET="$(sp $t)" timeout 1500 ./treeud 2 0 40000000 | cut -c1-75 || echo "TIMEOUT"; done

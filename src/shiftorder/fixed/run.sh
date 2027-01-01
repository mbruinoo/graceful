#!/bin/sh
# sh run.sh DIR : builds in DIR (outside the repository) and runs every check of notes/one_number_fixed.md; about 5 minutes, one thread.
set -e
D=${1:?give a build folder outside the repository}; H=$(cd "$(dirname "$0")" && pwd); mkdir -p "$D"
for p in spfix zero check roots; do g++ -O2 -std=c++17 -o "$D/$p" "$H/$p.cpp"; done
sed 's/if(K>N)bad++;/if(K>N){bad++;int o1=0,o2=0;for(auto\&z:g)o1+=z.size()\&1;for(auto\&z:h)o2+=z.size()\&1;printf("F %.0f %.0f odd %d %d\\n",N,K,o1,o2);}/' "$H/../merge.cpp" > "$D/merge_list.cpp"; g++ -O2 -std=c++17 -o "$D/merge_list" "$D/merge_list.cpp"
echo "first program: every spider, every joining"; for n in 7 8 9 10 11 12 13 14 15 16; do "$D/spfix" $n | grep -E "^n=|A longest \| (y first|c centre|e end)|every node: A longest \|.*(of B|another leg|together)"; done
echo "second program"; for n in 7 8 9 10 11 12 13; do "$D/check" $n; done
echo "0 on the centre, to 17 nodes"; "$D/zero" 17
echo "0 on a chosen root, all trees"; for n in 6 7 8 9 10 11; do "$D/roots" $n; done
echo "end-of-leg lemma"; PYTHONDONTWRITEBYTECODE=1 python3 "$H/endofleg.py"
echo "parity"; python3 "$H/parity.py" "$D/merge_list"

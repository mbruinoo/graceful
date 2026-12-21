#!/bin/bash
# hyb.sh N: PD on N dots (pairs in out/pdN.txt from pd.sh / maxroot.py): random search 0.05 s a pair, then 0.5 s, then the full listing for what is left; every line checked by pchk.py
n=$1; cp out/pd$n.txt out/hy.left; : > out/hy$n.ok
for s in 0.05 0.5; do SHOW=1 SPARES=1 FIRST=1 SEC=$s ./rug < out/hy.left > out/hy.r; python3 tochk.py < out/hy.r >> out/hy$n.ok; grep -v ' missing 0 ' out/hy.r | cut -d' ' -f1 > out/hy.l2; mv out/hy.l2 out/hy.left; echo "after $s s: left $(wc -l < out/hy.left)"; done
SHOW=1 SPARES=1 FIRST=1 ./ug < out/hy.left > out/hy.r; python3 tochk.py < out/hy.r >> out/hy$n.ok; echo "pairs $(wc -l < out/pd$n.txt) without P: $(grep -vc ' missing 0 ' out/hy.r) $(grep -v ' missing 0 ' out/hy.r | head -5)"
split -n l/4 out/hy$n.ok out/hyp.; for f in out/hyp.??; do python3 pchk.py $f & done; wait

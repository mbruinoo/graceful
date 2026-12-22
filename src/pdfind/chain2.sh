#!/bin/bash
# chain2.sh N: every tree on N nodes at every node of largest degree (list out/dN), in 40 pieces; pieces already done are kept, so it can be restarted
n=$1; ls out/d$n.p?? >/dev/null 2>&1 || split -n l/40 -d out/d$n out/d$n.p
for p in out/d$n.p??; do [ -f $p.res ] && [ $(wc -l < $p.res) = $(wc -l < $p) ] || { ./beam 5 1 < $p > $p.tmp && mv $p.tmp $p.res; }; done
cat out/d$n.p??.res > out/d$n.r; grep OPEN out/d$n.r | cut -d' ' -f1 > out/d${n}b; [ -s out/d${n}b ] && ./rounds.sh out/d${n}b 20 100 > out/d${n}b.log 2>&1
ls out/d$n.p??.res | xargs -P 4 -I{} sh -c "python3 check.py < {} > {}.chk"
awk '{l+=$1;b+=$4}END{print l,"lines checked,",b,"bad"}' out/d$n.p??.res.chk > out/d$n.done

"""Hunting a canonical realisation for the Robin Hood step.  For a rule canon(c) picking one realisation of each
sorted c, test: every non-threshold sorted graphical b has an up-neighbour c (b = c - e_i + e_j, i<j) such that
canon(c) is one rod exchange (one rod +1, one rod -1) from a realisation of b.  Counts failures per rule.
python3 canon.py M"""
import sys
from explore import realised, eg
from upstep import ups
rules={'lexmax':lambda T:max(T),'lexmin':lambda T:min(T),
 'revlexmax':lambda T:max(T,key=lambda t:t[::-1]),'revlexmin':lambda T:min(T,key=lambda t:t[::-1]),
 'min_sum_d*t':lambda T:min(T,key=lambda t:(sum((d+1)*x for d,x in enumerate(t)),t)),
 'max_sum_d*t':lambda T:max(T,key=lambda t:(sum((d+1)*x for d,x in enumerate(t)),t)),
 'min_sum_t2':lambda T:min(T,key=lambda t:(sum(x*x for x in t),t)),
 'max_sum_t2':lambda T:max(T,key=lambda t:(sum(x*x for x in t),t))}
for M in range(4,int(sys.argv[1])+1):
    R=realised(M); out=[]
    for name,rule in rules.items():
        bad=0; ex=None
        for b in R:
            if not all(b[k]>=b[k+1] for k in range(M-1)): continue
            U=list(ups(b))
            if not U: continue
            if not any(sum(abs(x-y) for x,y in zip(rule(R[c]),tp))==2 for c in U for tp in R[b]):
                bad+=1; ex=ex or b
        out.append('%s:%d%s'%(name,bad,'' if not ex else str(ex)))
    print(M,' '.join(out))

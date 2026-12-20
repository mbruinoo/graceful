"""Which Erdos-Gallai inequality catches the even-charge insert failures?  Usage: python3 ineq.py N
For every graceful line on N dots, dot v, gap g (failed insert, sum of b even, EG fails) print the charge e,
the smallest k whose EG inequality fails, and a tally of (e, k)."""
import sys, collections
sys.path.insert(0, '../stuckwhy')
from lines import lines
def bvec(d): return [sum(x-1 for x in d[j+1:]) for j in range(len(d)-1)]
def egk(b):
    s=sorted(b,reverse=True); n=len(s)
    for k in range(1,n+1):
        if sum(s[:k])>k*(k-1)+sum(min(x,k) for x in s[k:]): return k
    return 0
N=int(sys.argv[1]); T=collections.Counter(); ex={}
for L in lines(N):
    for v in range(N):
        for g in range(N+1):
            sh=lambda p: p if p<g else p+1
            NL=[(sh(a),sh(b)) for a,b in L]; pv=sh(v); NL.append((min(g,pv),max(g,pv)))
            lens=sorted(b-a for a,b in NL)
            if lens==list(range(1,N+1)): continue
            d=[0]*(N+1)
            for a,b in NL: d[a]+=1; d[b]+=1
            b=bvec(d)
            if sum(b)%2: continue
            k=egk(b)
            if not k: continue
            kk=sum(1 for a,bb in L if a<g<=bb); e=kk+abs(pv-g)-N
            T[(e,k)]+=1; ex.setdefault((e,k),(L,v,g,d,b))
for key in sorted(T): print("e=%d k=%d count %d   e.g. line %s dot %d gap %d degrees %s b %s"%(key+(T[key],)+ex[key]))

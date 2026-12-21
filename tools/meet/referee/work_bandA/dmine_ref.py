# Referee check of src/dmine/WRITEUP.md section 2 (run-count formula, essential = T5b condition)
import sys
from lines import graceful_lines
from collections import Counter
def remove(edges, n, xs):
    xs=sorted(xs); keep=[]
    for (a,b) in edges:
        if a in xs or b in xs: continue
        f=lambda s: s-sum(1 for x in xs if x<s)
        keep.append((f(a),f(b)))
    return keep
def over(e,x): a,b=min(e),max(e); return a<x<b
N=int(sys.argv[1]); tot=Counter()
for n in range(4,N+1):
    for E in graceful_lines(n):
        deg=Counter(); 
        for a,b in E: deg[a]+=1; deg[b]+=1
        leaves=[s for s in range(n) if deg[s]==1]
        br={s:[e for e in E if s in e][0] for s in leaves}
        for i in range(len(leaves)):
            for j in range(i+1,len(leaves)):
                p,q=leaves[i],leaves[j]
                dp=abs(br[p][0]-br[p][1]); dq=abs(br[q][0]-br[q][1])
                if dp<dq: x1,x2,d1,d2=p,q,dp,dq
                else: x1,x2,d1,d2=q,p,dq,dp
                R=remove(E,n,[x1,x2])
                if sorted(abs(a-b) for a,b in R)!=list(range(1,n-2)): continue
                tot['D']+=1
                bylen={abs(a-b):(a,b) for a,b in E}
                k={v:over(bylen[v],x1)+over(bylen[v],x2) for v in bylen}
                # parse middle word into s,l,B
                word=[]; v=d1+1
                while v<d2:
                    if k[v]==1: word.append('s' if over(bylen[v],x1) else 'l'); v+=1
                    else:
                        assert k[v]==0 and k[v+1]==2; word.append('B'); v+=2
                J=int(over(bylen[d1],x2)); I=int(over(bylen[d2],x1))
                sA=str(J)+''.join({'s':'0','l':'1','B':'01'}[c] for c in word)
                sB=''.join({'s':'1','l':'0','B':'01'}[c] for c in word)+str(I)
                runs=lambda s,ch: sum(1 for t in range(len(s)) if s[t]==ch and (t==0 or s[t-1]!=ch))
                dA=runs(sA,'1'); dB=runs(sB,'0')
                for keep_short,dpred in ((True,dA),(False,dB)):
                    Rr=remove(E,n,[x2] if keep_short else [x1])
                    c=Counter(abs(a-b) for a,b in Rr)
                    miss=[v for v in range(1,n-1) if c[v]==0]; dbl=[v for v in c if c[v]==2]
                    if any(c[v]>2 for v in c) or any(v<1 or v>n-2 for v in c) or len(miss)!=len(dbl) or len(miss)!=dpred:
                        tot['bad_count']+=1
                    # band direction: pair runs: down band = doubled < missing
                    ms,ds=sorted(miss),sorted(dbl)
                    if ms:
                        if all(ds[i]<ms[i] for i in range(len(ms))) and all(i+1>=len(ms) or ms[i]<ds[i+1] for i in range(len(ms))): kind='all down bands'
                        elif all(ms[i]<ds[i] for i in range(len(ms))) and all(i+1>=len(ms) or ds[i]<ms[i+1] for i in range(len(ms))): kind='all up bands'
                        else: kind='mixed'
                        tot[('keep short' if keep_short else 'keep long',kind)]+=1
                t=word.count('l')+word.count('B')
                ess = dA>=1 and dB>=1
                t5b = t>=1 or (t==0 and I==0 and J==1)
                if ess!=t5b: tot['bad_ess']+=1
                tot['ess']+=ess
    print(n, dict(tot)); sys.stdout.flush()

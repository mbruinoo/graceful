# check_block.py N file.. : checks the tables from the definitions; uses none of the search code.
# An entry: t, K0, T, zones z, windows (ranges of lower ends i), tip, legs [x,y].  Claim: for every K = K0 + T n, n >= 0, block (K,t) is filled by the patch
# legs and by the nested pairs i, s-i (s = 2K+2t+1, the even one next to q) with i outside the windows.  When n grows by 1, s grows by 2T, a slot in the
# window of zone z moves by 2z and its mirror image by 2(T-z).
# (1) class check, all n: a number is (z, value at n = 0), standing for value + 2zn.  The lengths of the patch, as such pairs, must be exactly: the lengths the
#     removed nested pairs had, minus those above 2K, plus the lengths the bare nest misses, minus those it has twice.  Then nothing changes when n grows.
# (2) plain check for n = 0..N-1: every slot, every length, K legs, the tip rule.
import json,sys
from collections import Counter
N=int(sys.argv[1]); bad=0; seen={}
for fn in sys.argv[2:]:
  for l in open(fn):
    r=json.loads(l); t,K0,T=r['t'],r['K'],r['T']
    if 'fail' in r: print('no entry: t',t,'K mod',T,'=',K0%T); continue
    s=2*K0+2*t+1; W=[tuple(w) for w in r['windows']]; Z=r['zones']; zone={}
    for (a,b),z in zip(W,Z):
        for i in range(a,b+1): zone[i]=z; zone[s-i]=T-z
    ok=len(zone)==2*sum(b-a+1 for a,b in W) and all(W[i][1]<W[i+1][0] for i in range(len(W)-1)) and all(z*2!=T or b==s//2 for (a,b),z in zip(W,Z)) and (Z[0]!=0 or W[0][0]==t+1)
    ok&=all(z in Z for z in (0,) if t>0) and (t<2 or W[0][1]>=2*t)      # every nested pair that misbehaves for t > 0 lies in the low window
    first=lambda i,S:i if i%2==0 else S-i
    old=Counter()
    for i in [i for a,b in W for i in range(a,b+1)]:
        x=first(i,s); old[zone[x],x]+=1; old[T-2*zone[i],s-2*i]+=1
    new=Counter()
    for x,y in r['legs']:
        big,small=max(x,y),min(x,y); new[zone[x],x]+=1; new[zone[big]-zone[small],big-small]+=1
        ok&=zone[big]>=zone[small]
    nest=Counter()
    for i in range(t+1,t+K0+1): nest[first(i,s)]+=1; nest[s-2*i]+=1
    want=Counter(old)
    for L,c in nest.items():
        if L>2*K0: want[T,L]-=c                         # a slot above 2K is no length: it stays above 2K for all n
        elif c==2: want[0,L]-=1                         # odd lengths t < L <= 2t, at both ends of the nest: do not move
    for L in range(1,t+1):
        if nest[L]==0: want[0,L]+=1
    ok&= {k:v for k,v in want.items() if v}==dict(new) and set(new.values())=={1}
    ok&= sorted(v for p in r['legs'] for v in p)==sorted(zone)
    for n in range(N):
        K=K0+T*n; S=s+2*T*n; win=[(a+2*z*n,b+2*z*n) for (a,b),z in zip(W,Z)]
        leg=[(first(i,S),S-first(i,S)) for i in range(t+1,t+K+1) if not any(a<=i<=b for a,b in win)]+[(x+2*zone[x]*n,y+2*zone[y]*n) for x,y in r['legs']]
        ok&= len(leg)==K and sorted(v for p in leg for v in p)==list(range(t+1,t+2*K+1)) and sorted([x for x,y in leg]+[abs(x-y) for x,y in leg])==list(range(1,2*K+1))
        if r['tip']:
            y0,d=r['tip']; m=2*zone[y0]*n; y1=y0+m; d1=d+(2*(zone[y0+d]-zone[y0]))*n
            ok&=(y1+d1,y1) in leg
            for x,y in leg:
                if (x,y)!=(y1+d1,y1): ok&=(abs(x-y)>d1)==(min(x,y)<y1<max(x,y))
                ok&=(x>d1)==(x>y1)
    bad+=not ok; seen.setdefault((T,bool(r['tip']),t),{})[K0%T]=(K0,ok)
for k in sorted(seen): print('grid %d, tip %s, t=%d:'%k,'residues of K covered %d/%d, largest first K'%(sum(v[1] for v in seen[k].values()),k[0]),max(v[0] for v in seen[k].values()))
print('entries',sum(map(len,seen.values())),'wrong',bad)

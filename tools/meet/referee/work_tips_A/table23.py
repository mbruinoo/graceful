# table23.py tips-dir tmax Kmax : own check that the block (K,t) is filled for every K from table.jsonl + small.txt.  Affine numbers (value, slope) in n, K = K0 + T n.
import json,sys
from collections import Counter
from defs import filling_ok
D,tm,KM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
R=[json.loads(l) for l in open(D+'/table.jsonl')]; SM={(a,b):c for a,b,c in map(json.loads,open(D+'/small.txt')) if isinstance(c,list)}
def pair(i,s): return (i,s-i) if i%2==0 else (s-i,i)
for t in range(2,tm+1):
    cov={}; bad=0; ent=[r for r in R if r['t']==t and 'fail' not in r]
    for r in ent:
        K,T=r['K'],r['T']; s=2*K+2*t+1; W=r['windows']; Z=r['zones']; sl={}
        for (a,b),z in zip(W,Z):
            for i in range(a,b+1): sl[i]=2*z; sl[s-i]=2*(T-z)
        ok=all(2*z%2==0 for z in Z) and T%2==0 and W[0][0]>=t+1 and W[-1][1]<=s//2
        ok&=all(W[i][1]<W[i+1][0] and Z[i]<=Z[i+1] for i in range(len(W)-1))          # windows stay apart as n grows
        ok&=Z[0]==0 if W[0][0]>=t+1 else False                                        # low window stands still, never below t+1
        ok&=(Z[-1]*2<T) or (Z[-1]*2==T and W[-1][1]<=s//2)
        ok&=sorted(x for l in r['legs'] for x in l)==sorted(sl)                        # patch uses exactly the slots of the removed pairs, each moving with its window
        aff=lambda x,y:(abs(x-y),(sl[x]-sl[y])*(1 if x>y else -1))
        new=Counter(); old=Counter()
        for x,y in r['legs']: new[x,sl[x]]+=1; new[aff(x,y)]+=1
        for a,b in W:
            for i in range(a,b+1): x,y=pair(i,s); old[x,sl[x]]+=1; old[aff(x,y)]+=1
        ok&=all(g>=0 for _,g in new)                                                    # no length changes sign
        for e in range(2*K+2,2*K+t+1,2): old[e,2*T]-=1                                 # even slots above 2K are not lengths
        for e in range(2,t+1,2): old[e,0]+=1                                           # the small even lengths the nest misses
        ok&=min(old.values())>=0 and +old==new and max(new.values())==1
        bad+=not ok
        if ok: cov.setdefault((T,K%T),K)
    def get(K):
        if (t,K) in SM: return SM[t,K]
        for r in ent:
            n,m=divmod(K-r['K'],r['T'])
            if m or n<0: continue
            s0=2*r['K']+2*t+1; s=2*K+2*t+1; mv={}; out=set()
            for (a,b),z in zip(r['windows'],r['zones']):
                for i in range(a,b+1): mv[i]=i+2*z*n; mv[s0-i]=s0-i+2*(r['T']-z)*n; out.add(i+2*z*n)
            return [pair(i,s) for i in range(t+1,s//2+1) if i not in out]+[(mv[x],mv[y]) for x,y in r['legs']]
    miss=[]; wrong=0
    for K in range(1,KM+1):
        B=get(K)
        if not B: miss.append(K); continue
        wrong+=not(filling_ok(B,t) and len(B)==K and all(len(l)==2 for l in B))
    k24=[c for c in range(24) if not any(c%T==k for T,k in cov)]
    print('t',t,'entries',len(ent),'argument for all n fails in',bad,'| classes mod 24 not covered',k24,'| patches start at most at K',max(cov.values()),'| K up to',KM,'missing',miss,'wrong',wrong)

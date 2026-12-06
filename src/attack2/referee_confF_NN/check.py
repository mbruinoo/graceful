import sys
from collections import Counter
from tables import FAM
N=int(sys.argv[1]) if len(sys.argv)>1 else 200
def target(p,q):
    return Counter(list(range(1,2*q,2))*2+list(range(2,2*p+1,2))*2)
def build(blocks,n):
    """returns (tau, mark) or error string. Uses ONLY source/target/mode/mark."""
    tau={};mark={}
    for nm,m,(a,b),(c,d),mode,rng in blocks:
        L=b-a+1
        if L<0 or d-c+1!=L: return "badlen "+nm
        for t in range(L):
            x=a+t
            if x in tau: return "src overlap "+nm
            tau[x]=(d-t) if mode=='rev' else (c+t)
            mark[x]=m
    if sorted(tau)!=list(range(1,n+1)): return "src not partition"
    if sorted(tau.values())!=list(range(1,n+1)): return "tgt not partition"
    return tau,mark
def fold(tau,mark,n):
    rho=[0]*(2*n+2)
    for x in range(1,n+1):
        rho[x]=tau[x] if mark[x]=='D' else 2*n+1-tau[x]
        rho[2*n+1-x]=2*n+1-rho[x]
    return rho
def jumps(rho,D): return Counter(rho[x]-x for x in range(1,D+1))
def Fms(p,q):
    return Counter([s*v for v in range(2,2*p+1,2) for s in(1,-1)]+[s*v for v in range(1,2*q,2) for s in(1,-1)])
def lemma_vals(mark,mode,u,w,l,n):
    if l==0: return []
    if mode=='rev' and mark=='D': return [(w-u)+(l-1)-2*t for t in range(l)]
    if mode=='trans' and mark=='A': return [2*n+1-(u+w)-2*t for t in range(l)]
    raise Exception("lemma not applicable")
stats={f:dict(inrange=0,ok=0,valid_outside=0,lenok_all=0,fail=[]) for f in FAM}
cover=Counter()
for f,(fn,rg) in FAM.items():
    S=stats[f]
    for p in range(1,N+1):
        for q in range(1,N+1):
            n=p+q
            try: bl=fn(p,q)
            except Exception as e: bl=None
            inr=rg(p,q)
            if not inr:
                # test validity outside: only count if parity matches family
                if bl is None: continue
                if (f in 'AB')!=(p%2==1): continue
                if any(b[2][1]-b[2][0]+1<0 for b in bl): continue
                res=build(bl,n)
                if isinstance(res,str): continue
                rho=fold(*res,n)
                if sorted(rho[1:2*n+1])==list(range(1,2*n+1)) and jumps(rho,2*n)==Fms(p,q):
                    S['valid_outside']+=1; S.setdefault('vo_list',[]).append((p,q))
                continue
            S['inrange']+=1
            # (iv) lengths
            if any(b[2][1]-b[2][0]+1<0 for b in bl): S['fail'].append((p,q,'neglen'));continue
            res=build(bl,n)
            if isinstance(res,str): S['fail'].append((p,q,res));continue
            tau,mark=res
            # (iii) claimed ranges vs lemma
            ev=Counter();od=Counter()
            bad=False
            for nm,m,(a,b),(c,d),mode,(lo,hi) in bl:
                l=b-a+1
                vals=lemma_vals(m,mode,a,c,l,n)
                # tau-derived values must agree with lemma
                real=[ (tau[x]-x) if m=='D' else 2*n+1-tau[x]-x for x in range(a,b+1)]
                if sorted(real)!=sorted(vals): bad=True
                av=sorted(abs(v) for v in vals)
                claimed=list(range(lo,hi+1,2)) if hi>=lo else []
                if av!=claimed: bad=True; S['fail'].append((p,q,'range '+nm,av,claimed))
                for v in av: (od if v%2 else ev)[v]+=1
            if bad: S['fail'].append((p,q,'lemma/claims'));continue
            if od!=Counter(range(1,2*q,2)) or ev!=Counter(range(2,2*p+1,2)): S['fail'].append((p,q,'values not exact'));continue
            rho=fold(tau,mark,n)
            if sorted(rho[1:2*n+1])!=list(range(1,2*n+1)) or jumps(rho,2*n)!=Fms(p,q):
                S['fail'].append((p,q,'jump multiset'));continue
            S['ok']+=1; cover[(p,q)]+=1
for f,S in stats.items():
    print(f,'inrange',S['inrange'],'ok',S['ok'],'fails',len(S['fail']),S['fail'][:5],'valid_outside_range',S['valid_outside'],S.get('vo_list',[])[:12])
# (v) coverage of theorem ranges
t1=[(p,q) for p in range(1,N+1) for q in range(1,N+1) if p%2==1 and p>=2*q-1]
t2=[(p,q) for p in range(1,N+1) for q in range(1,N+1) if p%2==0 and (p>=6*q-2 or (2*q<=p and 3*p<=8*q-8))]
print('Thm1 pts',len(t1),'uncovered',[x for x in t1 if cover[x]==0][:10])
print('Thm2 pts',len(t2),'uncovered',[x for x in t2 if cover[x]==0][:10])
# no extra points covered outside theorem statements (information)
extra=[x for x in cover if x not in set(t1) and x not in set(t2)]
print('covered but outside theorem statements',len(extra),sorted(extra)[:10])
# overlaps
print('multi-covered',Counter(cover.values()))

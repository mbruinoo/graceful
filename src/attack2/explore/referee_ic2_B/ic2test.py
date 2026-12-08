import sys, random, re
from collections import Counter
# placement: tuple pos[d]=(lo) for d=1..m  (bracket (lo, lo+d)); tree = acyclic (m edges on m+1 labels)
def acyclic_ok(edges, n):
    par=list(range(n))
    def f(x):
        while par[x]!=x:
            par[x]=par[par[x]]; x=par[x]
        return x
    for a,b in edges:
        ra,rb=f(a),f(b)
        if ra==rb: return False
        par[ra]=rb
    return True
def all_placements(m):
    out=[]
    par=list(range(m+1))
    def find(x):
        while par[x]!=x: x=par[x]
        return x
    cur={}
    def rec(d):
        if d==0: out.append(dict(cur)); return
        for a in range(m-d+1):
            ra,rb=find(a),find(a+d)
            if ra==rb: continue
            par[ra]=rb; cur[d]=a; rec(d-1); par[ra]=ra
        cur.pop(d,None)
    rec(m); return out
def rand_placement(m):
    while True:
        par=list(range(m+1))
        def find(x):
            while par[x]!=x: x=par[x]
            return x
        cur={}; ok=True
        for d in range(m,0,-1):
            opts=[a for a in range(m-d+1) if find(a)!=find(a+d)]
            if not opts: ok=False;break
            a=random.choice(opts); par[find(a)]=find(a+d); cur[d]=a
        if ok: return cur
FORM=re.compile(r'^0*(?:1|20)*2*$')
def shift(z,gs): return z+sum(1 for g in gs if z>=g)
def check(pl,m,stats,full):
    E=[(pl[d],pl[d]+d) for d in range(1,m+1)]
    for g1 in range(m+2):
        for g2 in range(g1,m+2):
            gs=[g1,g2]
            word=[]
            for d in range(1,m+1):
                a,b=pl[d],pl[d]+d
                word.append(sum(1 for g in gs if a<g<=b))
            st=[d+w for d,w in zip(range(1,m+1),word)]
            distinct=len(set(st))==m
            w=''.join(map(str,word))
            mt=FORM.match(w) is not None
            stats['pairs']+=1
            if distinct!=mt: stats['crit_bad']+=1; print('CRIT MISMATCH',pl,gs,w,distinct,mt)
            if distinct:
                free=sorted(set(range(1,m+3))-set(st))
                a=len(w)-len(w.lstrip('0')); b=len(w)-len(w.rstrip('2'))
                if len(free)!=2: stats['free_bad']+=1;print('FREE size',pl,gs)
                if free!=[a+1,m-b+2]: stats['free_formula_bad']+=1; print('FREEFORM',pl,gs,w,free,a,b)
                stats['distinct']+=1
            if not full: continue
            # actual D moves: two leaves on old vertices t1,t2 (new points at new positions p1=g1, p2=g2+1)
            p1,p2=g1,g2+1
            base=[(shift(a,gs),shift(b,gs)) for a,b in E]
            for t1 in range(m+1):
                for t2 in range(m+1):
                    e=base+[(shift(t1,gs),p1),(shift(t2,gs),p2)]
                    ls=[abs(a-b) for a,b in e]
                    if sorted(ls)==list(range(1,m+3)):
                        stats['Dmoves']+=1
                        if not distinct: stats['D_without_distinct']+=1; print('D but not distinct',pl,gs)
                        else:
                            l1=abs(shift(t1,gs)-p1); l2=abs(shift(t2,gs)-p2)
                            fr=sorted(set(range(1,m+3))-set(st))
                            if sorted([l1,l2])!=fr: stats['Dlen_bad']+=1
                            # which gets which when g1==g2
                            if g1==g2: stats['same_gap_small_on_left' if l1<l2 else 'same_gap_small_on_right']+=1
                            else: stats['diff_gap_small_on_left' if l1<l2 else 'diff_gap_small_on_right']+=1
            # D possible for distinct word? count distinct words with no realizable D
            if distinct:
                pass
if __name__=='__main__':
    stats=Counter()
    for m in range(1,8):
        for pl in all_placements(m): check(pl,m,stats,True)
        print('m',m,dict(stats))
    random.seed(1)
    st2=Counter()
    for m in range(8,13):
        for _ in range(300 if m<12 else 150): check(rand_placement(m),m,st2,m<=10)
        print('m',m,dict(st2))

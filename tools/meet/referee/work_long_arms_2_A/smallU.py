# Lead (referee's own): in order II replace the long start by u + the first 1..3 letters.
# For each prefix find an alpha-labelling of U = u + prefix with u on place c (c >= w1+1, c in {1,4}), any x.
# Colour u = 0. places per colour; edge sums 0..n-2 once each. Exhaustive backtracking, own code.
import itertools
def tree(prefix):
    col=[0]; E=[]; prev=0; side=1
    for ch in prefix:
        v=len(col); col.append(side); E.append((prev,v)); prev=v
        l=int(ch)
        if l:
            m=len(col); col.append(1-side); E.append((v,m))
            if l==2: col.append(side); E.append((m,len(col)-1))
            if l==3:
                for _ in range(2): col.append(side); E.append((m,len(col)-1))
        side^=1
    return col,E,prev
def find(col,E,c):
    n=len(col); size=[col.count(0),col.count(1)]
    if c>=size[0]: return None
    pl=[None]*n; used=[set(),set()]; sums=set()
    order=[0]; seen={0}; par={}
    for v in order:
        for a,b in E:
            for p,q in ((a,b),(b,a)):
                if p==v and q not in seen: seen.add(q); order.append(q); par[q]=v
    def rec(i):
        if i==n: return True
        v=order[i]; k=col[v]
        for p in ([c] if v==0 else range(size[k])):
            if p in used[k]: continue
            s=None
            if v: 
                s=p+pl[par[v]]
                if s>n-2 or s in sums: continue
                sums.add(s)
            pl[v]=p; used[k].add(p)
            if rec(i+1): return True
            used[k].discard(p)
            if s is not None: sums.discard(s)
        return False
    return pl if rec(0) else None
def check(col,E,pl):
    n=len(col)
    for k in (0,1): assert sorted(pl[v] for v in range(n) if col[v]==k)==list(range(col.count(k)))
    assert sorted(pl[a]+pl[b] for a,b in E)==list(range(n-1))
def w1(ch): return 0 if ch=='0' else 1
res={}; fail=[]
def words(m): return [''.join(t) for t in itertools.product('0123',repeat=m) if '000' not in ''.join(t)]
CS=(1,4)
for m in range(1,9):
    for p in words(m):
        col,E,x=tree(p)
        if any(p[:k] in res for k in range(1,len(p))): continue
        for c in CS:
            if c<w1(p[0])+1: continue
            pl=find(col,E,c)
            if pl:
                check(col,E,pl); xd=col.count(col[x])-1-pl[x]; res[p]=(c,xd,pl); break
# cover: every arm (first three letters) must have a usable prefix
todo=[t for t in words(8)]
for p in todo:
    got=[p[:m] for m in range(1,9) if p[:m] in res]
    if not got: fail.append(p)
print("prefixes of 8 letters:",len(todo),"without a usable prefix:",len(fail),fail)
from collections import Counter
print("prefixes used, by length:",sorted(Counter(map(len,res)).items()),"places used:",sorted(Counter(v[0] for v in res.values()).items()),"max x depth",max(v[1] for v in res.values()))

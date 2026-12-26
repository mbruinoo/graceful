# independent count of all alpha-labellings of every class word with n nodes (plain backtracking node by node), to compare with tab.cpp's "labellings listed"
import sys
def words(n,p=""):
    if n==0: yield p; return
    if n>=1 and not p.endswith("00"): yield from words(n-1,p+"0")
    if n>=2: yield from words(n-2,p+"1")
def incl(w):
    if "000" in w: return False
    for o in (0,1):
        if all(sum((1 if i%2==o else -1) for i in range(a,b) if w[i]=="0")<=2 for a in range(1,len(w)) for b in range(a+1,len(w))): return True
    return False
def count(w):
    nodes=[];par=[];side=[];last=None
    for i,c in enumerate(w):
        nodes.append(i);par.append(last);side.append(i%2);last=len(nodes)-1
        if c=="1": nodes.append(i);par.append(last);side.append(1-i%2)
    m=[side.count(0),side.count(1)];n=len(nodes);pl=[0]*n;occ=[set(),set()];sums=set()
    def rec(k):
        if k==n: return 1
        r=0
        for p in range(m[side[k]]):
            if p in occ[side[k]]: continue
            s=None if par[k] is None else p+pl[par[k]]
            if s in sums: continue
            occ[side[k]].add(p);pl[k]=p
            if s is not None: sums.add(s)
            r+=rec(k+1);occ[side[k]].discard(p)
            if s is not None: sums.discard(s)
        return r
    return rec(0)
for n in range(2,int(sys.argv[1])+1):
    W=[w for w in words(n) if w<=w[::-1] and incl(w)]
    print(n,len(W),sum(count(w) for w in W),flush=True)

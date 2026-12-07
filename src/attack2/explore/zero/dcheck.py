# Check every failing (tree, vertex) pair found by zero.cpp against the description
#   "v is the far end of a pendant path (L >= 0 edges) from the centre w of D(a,b), and D(a,b)'s centre cannot carry 0",
# where D(a,b) = w joined to the centres of stars K_{1,a}, K_{1,b}, and the centre test is the divisor rule of REPORT.md §2:
#   w carries 0  <=>  some d | m, d <= m/2, and a or b equals m/d - 2 + j, 0 <= j <= d-1, j even when d is odd  (m = a+b+2).
# Also counts, for each n, how many pairs the rule predicts, to compare with the search's totals.
import sys, re, glob
from collections import defaultdict
def centre_ok(a,b):
    m=a+b+2
    for d in range(1,m//2+1):
        if m%d: continue
        for j in range(0,d):
            if d%2==1 and j%2: continue
            q=m//d-2+j
            if q in (a,b): return True
    return False
def predicted(n):   # number of failing pairs on n vertices predicted by the rule (a>=b>=1, L>=0, n=a+b+3+L)
    c=0
    for L in range(0,n):
        s=n-3-L
        for b in range(1,s//2+1):
            if not centre_ok(s-b,b): c+=1
    return c
def classify(n,v,edges):
    adj=defaultdict(set)
    for x,y in edges: adj[x].add(y); adj[y].add(x)
    # walk the pendant path from v
    L=0; prev=None; cur=v
    if len(adj[v])==1:
        while True:
            nxt=[u for u in adj[cur] if u!=prev]
            if len(adj[cur])==1 and prev is not None: return None
            if prev is None or len(adj[cur])==2:
                if prev is not None and len(adj[cur])!=2: break
                prev,cur=cur,nxt[0]; L+=1
                if len(adj[cur])!=2: break
            else: break
    w=cur
    others=[u for u in adj[w] if u!=prev]
    if len(others)!=2: return None
    sizes=[]
    for c in others:
        leaves=[u for u in adj[c] if u!=w]
        if not leaves or any(len(adj[u])!=1 for u in leaves): return None
        sizes.append(len(leaves))
    a,b=max(sizes),min(sizes)
    if a+b+3+L!=n: return None
    return a,b,L
if __name__=='__main__':
    fails=defaultdict(list)
    for f in sorted(glob.glob('zero_*.out')):
        for line in open(f):
            mm=re.match(r'FAIL n=(\d+) v=(\d+) deg=\d+ edges:(.*?)   rooted',line)
            if not mm: continue
            n=int(mm.group(1)); v=int(mm.group(2)); E=[tuple(map(int,e.split('-'))) for e in mm.group(3).split()]
            fails[n].append(classify(n,v,E))
    for n in sorted(fails):
        got=fails[n]; bad=[g for g in got if g is None or centre_ok(g[0],g[1])]
        print(f"n={n}: failing pairs {len(got)}, all of form D'(a,b,L) with D-centre failing the rule: {not bad}; rule predicts {predicted(n)}")
        print("   (a,b,L):", sorted(got))
    print("rule, failing D-centres (a>=b>=1) by n = a+b+3:", [(n, predicted(n)-predicted(n-1)) for n in range(6,26)])

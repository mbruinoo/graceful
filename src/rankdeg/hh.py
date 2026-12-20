"""Is the Havel-Hakimi realization (vertex 0 joined to the b_0 next vertices of largest residual degree,
ties broken toward the LARGEST index, so the residual stays nonincreasing in the labels) always shift-closed,
i.e. (i,j) an edge with i>=1 implies (i-1,j-1) an edge?  If so, every graphical b is the T1-profile of a bracket
vector, with a_d = number of edges of difference d.
Usage: python3 hh.py M   (checks every nonincreasing graphical b on M vertices, M = 2..M)"""
import sys
from itertools import combinations_with_replacement
def eg(b):
    s=sorted(b,reverse=True)
    if sum(s)%2: return False
    n=len(s)
    for k in range(1,n+1):
        if sum(s[:k])>k*(k-1)+sum(min(x,k) for x in s[k:]): return False
    return True
def hh(b):
    M=len(b); r=list(b); E=set()
    for v in range(M):
        need=r[v]; r[v]=0
        if need==0: continue
        rest=list(range(v+1,M))
        # largest residual first; among equal residual, largest index first
        rest.sort(key=lambda j:(-r[j],-j))
        ch=rest[:need]
        if len(ch)<need or any(r[j]==0 for j in ch): return None
        for j in ch: r[j]-=1; E.add((v,j))
        # check residual still nonincreasing on v+1..
        tail=r[v+1:]
        if any(tail[i]<tail[i+1] for i in range(len(tail)-1)): return 'unsorted'
    return E
M=int(sys.argv[1])
for m in range(2,M+1):
    tot=ok=uns=0; bad=None
    for c in combinations_with_replacement(range(m-1,-1,-1),m):
        b=list(c)  # nonincreasing
        if not eg(b): continue
        tot+=1; E=hh(b)
        if E=='unsorted': uns+=1; continue
        if E is None: bad=b; continue
        if all((i-1,j-1) in E for (i,j) in E if i>=1): ok+=1
        elif bad is None: bad=b
    print(f"M={m}: graphical {tot}, HH realization shift-closed {ok}, residual unsorted {uns}, first failure {bad}")

# xcheck.py N : the trees with a line by src/count/rows.cpp (all lines) against exact.cpp on every rooted tree of n nodes, n = 5..N.  Also: rows gives the number of lines, so the hardest trees.
import subprocess,sys
from functools import lru_cache
@lru_cache(None)
def forests(n,k): # multisets of trees, total n, each of size <= k ; own generator, not trees.h
    if n==0: return [()]
    r=[]
    for s in range(min(n,k),0,-1):
        for t in trees(s):
            for f in forests(n-s,s):
                if not f or (len(t),t)>=(len(f[0]),f[0]): r.append((t,)+f)
    return r
@lru_cache(None)
def trees(n): return ["("+"".join(sorted(f))+")" for f in forests(n-1,n-1)]
for n in range(5,int(sys.argv[1])+1):
    T=sorted(set(trees(n)))
    have={l.split()[0] for l in subprocess.run(["out/rows",str(n)],capture_output=True,text=True).stdout.splitlines()}
    out=subprocess.run(["out/exact","2000000000"],input="\n".join(T),capture_output=True,text=True).stdout.split("\n")
    no={l.split()[0] for l in out if " NONE" in l}; bad=[l for l in out if "OPEN" in l or "WRONG" in l]
    print(n,"rooted trees",len(T),"no line by rows",len(set(T)-have),"by exact",len(no),"same" if no==set(T)-have else "DIFFERENT",bad[:3],flush=True)

# every rooted tree with p*k edges: has it a labelling with the detached-piece rule (root residue 0)?
# python3 rooted.py k p
import sys, functools
from brute import search, parse
@functools.lru_cache(None)
def forests(m):  # multisets of planted trees, m edges in all, as sorted tuples of codes
    if m == 0: return ((),)
    out=set()
    for s in range(1,m+1):
        for t in forests(s-1):
            c='('+''.join(t)+')'
            for r in forests(m-s): out.add(tuple(sorted(r+(c,))))
    return tuple(sorted(out))
for k in ([int(sys.argv[1])]):
    p=int(sys.argv[2]); fs=forests(p*k)
    bad=[''.join(f) for f in fs if not search(k,[(parse(''.join(f)),0,0)])]
    print(f"k={k} p={p}: rooted trees {len(fs)}, without labelling {len(bad)}: {bad[:6]}")

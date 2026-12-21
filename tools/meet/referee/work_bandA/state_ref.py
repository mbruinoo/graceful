# partition is a sufficient state (and, as a bonus, minimal) -- brute force, signatures computed per node
import sys, hashlib
from collections import defaultdict
def canon(comp):
    mp={}; return tuple(mp.setdefault(c,len(mp)) for c in comp)
CNT=[0]
def run(m):
    groups=defaultdict(set)   # (k, partition) -> set of signatures
    def sig(k, col, comp):
        # node in row k with colour col; returns hash of coloured subtree below (excluding own colour)
        CNT[0]+=1
        if k==m-1: return ""
        j=k+1; d=m-j; parts=[]
        for a in range(j):
            if col!='G': c2,cc='K',comp
            else:
                x,y=comp[a],comp[a+d]
                if x==y: c2,cc='R',comp
                else: c2,cc='G',tuple(x if z==y else z for z in comp)
            parts.append(c2+'('+sig(j,c2,cc)+')')
        s=hashlib.md5(''.join(parts).encode()).hexdigest()
        if col=='G': groups[(k,canon(comp))].add(s)
        return s
    sig(0,'G',tuple(range(m)))
    bad=sum(1 for v in groups.values() if len(v)>1)
    # minimality: distinct partitions per row with distinct signatures
    byrow=defaultdict(lambda: defaultdict(set))
    for (k,p),v in groups.items(): byrow[k][next(iter(v))].add(p)
    nonmin=sum(1 for k in byrow for s,ps in byrow[k].items() if len(ps)>1)
    from collections import Counter as C_; print(sorted(C_(k for k,p in groups).items()),end=" "); print(f"m={m}: (row,partition) groups {len(groups)}, groups with >1 signature {bad}, signatures shared by >1 partition {nonmin}")
for m in range(4,int(sys.argv[1])+1): run(m)

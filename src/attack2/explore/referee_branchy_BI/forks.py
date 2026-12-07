import sys
sys.setrecursionlimit(10000)
def fork_block(m,k):
    """leafless: k forks, labels = lengths = [m+1,m+3k]; fork (r;c1,c2) lengths r,|r-c1|,|r-c2|"""
    N=3*k; lo,hi=m+1,m+N
    # label set == length set; process smallest unused label as needed: it must be a label AND a length.
    def rec(used,forks):
        if forks==k: return True
        # smallest label not yet used as a vertex label
        l=min(x for x in range(lo,hi+1) if x not in used)
        # l is a child or root of some fork; try placements: l as child c1 (smaller child) of root r with other child c2
        for r in range(l+1,hi+1):
            if r in used: continue
            for c2 in range(l+1,hi+1):
                if c2 in used or c2==r: continue
                # l smallest unused so l=min(children): also r might be below l? r>l assumed here; handle r<l separately below
                new={r,l,c2}; 
                if new&used: continue
                L={r,abs(r-l),abs(r-c2)}
                if len(L)<3: continue
                if rec(used|new,forks+1): return True
        return False
    # lengths check at end is required: do a full search keeping length set
    best=[False]
    def rec2(used,lens,forks):
        if forks==k: return used==lens
        l=min(x for x in range(lo,hi+1) if x not in used)
        # fork containing l: l is root, or child. choose root r and children set containing l (if r!=l)
        opts=[]
        for r in range(lo,hi+1):
            if r in used: continue
            if r==l:
                for c1 in range(lo,hi+1):
                    for c2 in range(c1+1,hi+1):
                        if len({r,c1,c2})==3 and not({c1,c2}&used): opts.append((r,c1,c2))
            else:
                for c2 in range(lo,hi+1):
                    if c2 not in (r,l) and c2 not in used: opts.append((r,l,c2))
        for r,c1,c2 in opts:
            L=[r,abs(r-c1),abs(r-c2)]
            if len(set(L))<3 or set(L)&lens or min(L)<lo or max(L)>hi: continue
            if rec2(used|{r,c1,c2},lens|set(L),forks+1): return True
        return False
    return rec2(frozenset(),frozenset(),0)
if __name__=="__main__":
    for m in range(0,3):
        for k in range(1,6):
            if 3*k>15: continue
            ok=fork_block(m,k)
            # predicted
            if k%2: pred = (k>=2*m+1)
            else: pred = (k>=2*m+2)
            print("m",m,"k",k,"a=0 exists",ok,"pred(Q1)",pred, "" if ok==pred else "<-- differs")

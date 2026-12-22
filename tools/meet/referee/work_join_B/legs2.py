# legs2.py N : number of trees (unrooted) on n <= N nodes, not paths, in which every leaf hangs on a node of degree 2; how many of them are spiders.  Checks the table of WRITEUP sec 3.
import sys
sys.path.insert(0,'.'); from check import rooted
def key(t):                          # canonical form of the unrooted tree: rooted at centroid(s)
    ad=[]
    def b(s,p):
        i=len(ad); ad.append([]); 
        if p>=0: ad[i].append(p); ad[p].append(i)
        for c in s: b(c,i)
    b(t,-1); n=len(ad)
    def sz(u,p): return 1+sum(sz(w,u) for w in ad[u] if w!=p)
    ce=[u for u in range(n) if all(2*sz(w,u)<=n for w in ad[u])]
    def c(u,p): return '('+''.join(sorted(c(w,u) for w in ad[u] if w!=p))+')'
    return max(c(u,-1) for u in ce),ad
for n in range(7,int(sys.argv[1])+1):
    S={}
    for t in rooted(n):
        if any(c==() for c in t): continue
        if len(t)<2: continue
        k,ad=key(t)
        if k in S: continue
        if max(map(len,ad))>2 and all(len(ad[ad[u][0]])==2 for u in range(n) if len(ad[u])==1): S[k]=sum(len(a)>2 for a in ad)
    print(n,'trees',len(S),'of them spiders',sum(v==1 for v in S.values()))

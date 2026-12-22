# reach.py N KINDS: how far up one PD line reaches. For each pair (T', v) on m nodes: the pairs on m+1 (m+2) nodes one move above it (T' = T minus a leaf, or two leaves), and the share a PD line of T' reaches
import sys
from collections import defaultdict
N=int(sys.argv[1]);K=sys.argv[2]
def parse(s):
    st=[];P=[]
    for c in s:
        if c=='(':P.append(st[-1] if st else -1);st.append(len(P)-1)
        else: st.pop()
    return P
def enc(P,drop):
    n=len(P);C=[[] for _ in P]
    for i in range(1,n):
        if i not in drop: C[P[i]].append(i)
    def f(x):
        k=sorted((f(y) for y in C[x]),key=lambda a:(len(a),a));return '('+''.join(k)+')'
    return f(0)
tr={m:[l.split() for l in open(f'out/t{m}.txt')] for m in range(4,N+1)}
ix={m:{t[0]:i for i,t in enumerate(tr[m])} for m in tr}
tl={}
for m in range(4,N+1): tl[m]=[int(l.split(' ',1)[0]) for l in open(f'out/g{m}.txt')]
for gap in (1,2):
    print('gap',gap,'(trees one leaf up)' if gap==1 else '(trees two leaves up, one move)')
    for m in range(6,N+1-gap):
        up=defaultdict(set)
        for i,(s,D) in enumerate(t[:2] for t in tr[m+gap]):
            if int(D)==2: continue
            P=parse(s);lf=[x for x in range(1,len(P)) if x not in P]
            sets=[{x} for x in lf] if gap==1 else [{x,y} for x in lf for y in lf if x<y]
            for S in sets:
                j=ix[m].get(enc(P,S))
                if j is not None: up[j].add(i)
        hit=defaultdict(set)
        for l in open(f'out/g{m+gap}.txt'):
            w=l.split();i=int(w[0])
            for e in w[2:]:
                a,b,k=e.split(':')
                if int(a)==m and k in K: hit[int(b)].add(i)
        by=defaultdict(list)
        for r,t in enumerate(tl[m]): by[t].append(len(hit.get(r,())))
        tot=sum(len(up[t]) for t in by);mean=sum(sum(v)/len(v) for t,v in by.items());best=sum(max(v) for v in by.values())
        un=sum(len(set().union(*[hit.get(r,set()) for r in rs])) for rs in [[r for r,t in enumerate(tl[m]) if t==q] for q in (by if m<9 else [])]) if m<9 else 0
        print(f'  m {m} pairs {len(by)} trees above, mean {tot/len(by):.2f}  reached by a mean line {mean/len(by):.2f} ({mean/tot:.2f})  by its best line {best/len(by):.2f} ({best/tot:.2f}); a tree above has {tot/len(tr[m+gap]):.2f} trees below, so mean lines give {mean/len(tr[m+gap]):.2f} chances each')

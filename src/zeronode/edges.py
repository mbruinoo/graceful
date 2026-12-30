"""Which edges can be the longest? Reads the output of all.cpp (every tree, every node v, every neighbour y). python3 edges.py DIR N
Parity law: n even, exactly two nodes of even degree and they are the ends of the edge -> the edge cannot be the longest."""
import sys,glob
from collections import defaultdict
S=sys.argv[1]
def ch(s):
    r=[];d=0;b=0
    for i,c in enumerate(s):
        d+=1 if c=='(' else -1
        if d==0: r.append(s[b:i+1]); b=i+1
    return r
def even(s,top=True): # nodes of even degree in a branch hanging from a parent
    c=ch(s[1:-1]); return (len(c)%2==1)+sum(even(x) for x in c)
def adj(k): # the tree, edge between nodes 0 and r
    a=[]
    def add(s,p):
        i=len(a); a.append([] if p is None else [p])
        if p is not None: a[p].append(i)
        for c in ch(s[1:-1]): add(c,i)
        return i
    add(k[0],None); r=add(k[1],None); a[0].append(r); a[r].append(0); return a,r
def kind(k):
    a,r=adj(k); d=[len(x) for x in a]; big=[v for v in range(len(a)) if sum(d[w]==1 for w in a[v])>=1 and d[v]>=2] # nodes with leaves
    core=[v for v in range(len(a)) if d[v]>1]; inner={v:sum(d[w]>1 for w in a[v]) for v in core}
    # A: two stars joined by a bare path (all inner nodes on one path, leaves only at its two ends)
    if max(inner.values())<=2 and all(inner[v]==1 for v in big): return 'A two stars and a path'
    # B: A with one bare tail on the path, the edge is the leaf edge at the tail's end
    if d[0]==1 or d[r]==1:
        v=0 if d[0]==1 else r; p=None; seen=[v]; w=a[v][0]
        while d[w]==2: seen.append(w); w=[x for x in a[w] if x not in seen][0]
        s=set(seen); core2=[x for x in core if x not in s]; dd={x:[y for y in a[x] if y not in s] for x in range(len(a)) if x not in s}
        big2=[x for x in dd if len(dd[x])>1 and any(len(dd[y])==1 for y in dd[x])]; inn={x:sum(len(dd[y])>1 for y in dd[x]) for x in dd if len(dd[x])>1}
        if inn and max(inn.values())<=2 and all(inn[x]==1 for x in big2): return 'B two stars, a path and a tail, end of the tail'
    if '((())(()))' in k: 
        o=k[1] if k[0]=='((())(()))' else k[0]
        if o=='('+'()'*(len(o)//2-1)+')': return 'C a star against two legs of 2'
    return 'other'
print('n | edges (up to symmetry) | cannot be longest | parity law | rest | parity law contradicted')
for n in range(4,int(sys.argv[2])+1):
    E={}
    for f in glob.glob(f'{S}/q{n}.a*.o'):
        for l in open(f):
            b=[x.split(':') for x in l.split()[1:]]
            for i,x in enumerate(b):
                rest='('+''.join(sorted(y[1] for j,y in enumerate(b) if j!=i))+')'; k=tuple(sorted((rest,x[1]))); o=int(x[2]); assert E.get(k,o)==o; E[k]=o
    bad=[k for k in E if not E[k]]; law=lambda k: n%2==0 and even(k[0])+even(k[1])==2 and all((len(ch(z[1:-1])))%2==1 for z in k)
    if not E: continue
    P=[k for k in bad if law(k)]; R=[k for k in bad if not law(k)]
    print(n,len(E),len(bad),len(P),len(R),sum(1 for k in E if E[k] and law(k)),sep=' | ')
    kinds=defaultdict(list)
    for k in R: kinds[kind(k)].append(k)
    print('      ',{a:len(b) for a,b in kinds.items()},*kinds['other'])

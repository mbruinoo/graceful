# tricert.py : certificate for the skeleton (()()[()]) at leaf numbers (odd, odd, even): picks few cones that cover, writes cert/tri.txt.  Each line: leaf numbers | line | directions, each a list of clean sets (slots of the leaves)
import sys; sys.path.insert(0,'src/ready'); from tri import *
def sets(x,want):   # clean sets with given halved directions: search by size
    w=x.split();X=[int(a.split(':')[0]) for a in w[:-1]];L=[[int(q) for q in a.split(':')[1].split(',')] if a[-1]!=':' else [] for a in w[:-1]];y=int(w[-1])
    E=[(X[u],X[v]) for u in range(5) for v in K[u]]+[(X[u],q) for u in range(5) for q in L[u]]+[(X[p],y)]
    def clean(D):
        own=[abs(a-b) for a,b in E if a in D or b in D]
        return all(sum(min(e)<q<max(e) for q in D)==sum(l<abs(e[0]-e[1]) for l in own) for e in E)
    def find(d):
        for D in itertools.product(*[itertools.combinations(L[u],k) for u,k in zip(free,d)]):
            D=sum(D,())
            if clean(D): return D
    memo={}
    def F(d):
        if d not in memo: memo[d]=find(d) if sum(d)<=6 else None
        return memo[d]
    out=[]
    for g in want:
        t=tuple(2*q for q in g); r=None
        if F(t): r=[F(t)]
        elif F(g): r=[F(g),F(g)]
        else:
            for a in itertools.product(*[range(q+1) for q in t]):
                b=tuple(q-s for q,s in zip(t,a))
                if 0<sum(a)<=sum(b)<=6 and F(a) and F(b): r=[F(a),F(b)]; break
        assert r,(x,g); out.append(r)
    return out
T=Tri()
for f in ['src/ready/out/skel5.txt',W,'src/ready/out/tri2.txt']:
    for l in open(f):
        c,x=l.rstrip().split(' |')
        if re.sub(r'\d','',c)==code: T.add(x)
TOP=48
print('cones',len(T.C)); n=(TOP+2)//2; ax=np.indices((n,n,n)); by=[]
for c in T.C:
    g=np.ones((n,n,n),bool)
    for t in T.conds(c,ax): g&=t
    by.append(np.packbits(g))
left=np.packbits(np.ones((n,n,n),bool)); pc=lambda a:int(np.bitwise_count(a).sum()); pick=[]; rank=sorted(range(len(by)),key=lambda i:-pc(by[i]))
import heapq; hq=[(-pc(by[i]),i) for i in rank]; heapq.heapify(hq)
while pc(left):
    while hq:
        s,i=heapq.heappop(hq); k=pc(by[i]&left)
        if hq and k<-hq[0][0]: heapq.heappush(hq,(-k,i)); continue
        break
    if not k: print('grid not covered'); sys.exit(1)
    pick.append(i); left&=~by[i]
print('picked',len(pick)); R=Tri(); R.C=[T.C[i] for i in pick]
for it in range(200):
    r=R.hole()
    if r[1] is None: break
    q=[(v-u)//2 for v,u in zip(r[1],U0)]; c=[c for c in T.C if all(bool(t) for t in T.conds(c,q))]
    if not c: print('not covered',r[1]); sys.exit(1)
    R.C.append(max(c,key=lambda c:c[1]))
print('z3',r[0],len(R.C)); done=set(); out=[]
for b,I,k,g,x in R.C:
    a=tuple(len([q for q in w.split(':')[1].split(',') if q]) for w in x.split()[:-1]); a=(a[1],a[2],a[4]); h=tuple(g) if a==b else tuple((q[1],q[0],q[2]) for q in g)
    if (x,h) in done: continue
    done.add((x,h)); out.append(f'(0({a[0]})({a[1]})[0({a[2]})]) |{x} | '+' ; '.join('+'.join(','.join(map(str,D)) for D in r) for r in sets(x,h)))
open('src/ready/cert/tri.txt','w').write('\n'.join(out)+'\n'); print('lines written',len(out))

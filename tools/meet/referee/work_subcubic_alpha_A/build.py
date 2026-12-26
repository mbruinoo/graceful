"""Build whole labellings by the wrapping argument and test them from the definition of an alpha-labelling.
python3 build.py part nrandom rows... ; part = short | hard:<file> | random:<seed> | adv:<seed> | near"""
import sys,random,itertools,re
import closure as K
def labels(w,k,f):
    n,E=K.tree(w,k in'SW',k in'FW');return n,E,K.colour(n,E)
def build(w,E,S,F,W,rng,M):
    n=len(w)
    if w in W and n<=6 and rng.random()<.5:
        nn,ed,s=labels(w,'W',None);f=W[w];d=s.count(1);return nn,ed,[d+f[v] if s[v]==0 else d-1-f[v] for v in range(nn)],1
    # reach[i][p] = list of (l, p0) moves
    R=[{} for _ in range(n+1)];
    for i in range(1,n+1):
        for l in range(1,min(M,i)+1):
            u=w[i-l:i]
            if i==l:
                for (_,b) in S.get(u,{}):R[i].setdefault(b,[]).append((l,None))
            else:
                for (a,b) in E.get(u,{}):
                    if a in R[i-l]:R[i].setdefault(b,[]).append((l,a))
    ends=[]
    if 0 in R[n]:ends.append(('cap',0,0))
    for l in range(1,min(M,n-1)+1):
        for (a,_) in F.get(w[n-l:],{}):
            if a in R[n-l]:ends.append(('F',l,a))
    if not ends:
        if w in W:
            nn,ed,s=labels(w,'W',None);f=W[w];d=s.count(1);return nn,ed,[d+f[v] if s[v]==0 else d-1-f[v] for v in range(nn)],1
        return None
    kind,l,a=rng.choice(ends);chain=[]
    if kind=='F':chain.append((w[n-l:],'F',a,None));i,p=n-l,a
    else:i,p=n,0
    while i:
        l,a=rng.choice(R[i][p]);chain.append((w[i-l:i],'S' if a is None else 'E',a,p));i-=l;p=a
    chain.reverse()
    lab=[];edges=[];low=0;t=None   # low = number of nodes below the gap
    for u,k,a,b in chain:
        nn,ed,s=labels(u,k,None);f={'E':E,'S':S,'F':F}[k][u][(a,b)];off=len(lab)
        if k=='S':
            d=s.count(1);lab=[d+f[v] if s[v]==0 else d-1-f[v] for v in range(nn)];low=d;edges=list(ed);t=len(u)-1;continue
        I=len(lab)
        if lab[t]>=low:lab=[I-1-x for x in lab];low=I-low      # turned by SIDE of the gap
        assert lab[t]==a
        k0=s.count(1)
        lab=[x+k0 for x in lab]+[k0+I+f[v] if s[v]==0 else k0-1-f[v] for v in range(nn)]
        edges+=[(x+off,y+off) for x,y in ed]+[(t,off)];low+=k0;t=off+len(u)-1
    if kind=='cap':
        I=len(lab)
        if lab[t]>=low:lab=[I-1-x for x in lab];low=I-low
        assert lab[t]==0
        edges.append((t,I));lab.append(I)
    return len(lab),edges,lab,len(chain)
def spec(w):  # the tree of w, node degrees along the spine: independent re-reading of the built tree
    return 2+sum({'0':1,'L':2,'P':3,'C':4}[c] for c in w)
def shape(n,ed):
    g=[[] for _ in range(n)]
    for a,b in ed:g[a].append(b);g[b].append(a)
    q=list(range(n));d=[len(x) for x in g];rm=[0]*n;lay=[v for v in q if d[v]<=1];left=n
    while left>2:
        nx=[]
        for v in lay:
            rm[v]=1;left-=1
            for u in g[v]:
                if not rm[u]:
                    d[u]-=1
                    if d[u]==1:nx.append(u)
        lay=nx
    ids={}
    def code(r,p0):
        st=[(r,p0)];o=[]
        for v,p in st:
            o.append((v,p));st+=[(u,v) for u in g[v] if u!=p]
        c={}
        for v,p in reversed(o):
            key=tuple(sorted(c[u] for u in g[v] if u!=p));c[v]=ids.setdefault(key,len(ids))
        return ids,c[r]
    return g,code,[v for v in range(n) if not rm[v]]
def same(n1,e1,n2,e2):
    ids={}
    def codes(n,ed):
        g,_,ce=shape(n,ed);r=[]
        for x in ce:
            st=[(x,-1)]
            for v,p in st:st+=[(u,v) for u in g[v] if u!=p]
            c={}
            for v,p in reversed(st):c[v]=ids.setdefault(tuple(sorted(c[u] for u in g[v] if u!=p)),len(ids))
            r.append(c[x])
        return sorted(r)
    return codes(n1,e1)==codes(n2,e2)
def check(w,n,ed,lab):
    assert n==spec(w) and len(ed)==n-1 and sorted(lab)==list(range(n))
    assert sorted(abs(lab[a]-lab[b]) for a,b in ed)==list(range(1,n))
    lo=max(min(lab[a],lab[b]) for a,b in ed);hi=min(max(lab[a],lab[b]) for a,b in ed);assert lo<hi
    n2,e2=K.tree(w,1,1);assert same(n,ed,n2,e2)
BAD=set('0PL LP0 LPL 0C0 0CL LC0 LCL 00CL LC00 0PCL LCP0'.split())
def bad(w):return w in BAD or bool(re.fullmatch('0P(0P0P)*0',w))
if __name__=='__main__':
    part,N=sys.argv[1],int(sys.argv[2]);E,S,F,W=K.load(sys.argv[3:]);M=9
    kind,_,arg=part.partition(':');rng=random.Random(arg or 0)
    if kind=='short':ws=[''.join(x) for m in range(1,8) for x in itertools.product('0LPC',repeat=m)]
    elif kind=='hard':ws=open(arg).read().split()
    elif kind=='near':
        ws=[]
        for k in range(1,40):
            b='0P'*k+'0';ws+=[b,b[1:],b[1:-1],'0'+b,'L'+b,'0C'+b,'0L'+b,'00P0'+b,b+'000',b+'P000P'+b,b+'C0',b+'L']
            for i in {0,1,len(b)//2,len(b)//2+1,len(b)-2}:
                for c in '0LPC':ws.append(b[:i]+c+b[i+1:])
    elif kind=='random':
        ws=[]
        for _i in range(N):
            wt=[rng.random()**3+.01 for _ in range(4)];tot=rng.randint(30,2000) if _i%4==0 else rng.randint(30,300);w=''
            while spec(w)<tot:w+=rng.choices('0LPC',wt)[0]*(rng.randint(5,40) if rng.random()<.03 else 1)
            ws.append(w)
    else: # greedy walk that keeps the set of exit ports as small as it can
        ws=[]
        def nxt(w,R):
            i=len(w);r=0
            for l in range(1,min(6,i)+1):
                u=w[i-l:]
                if i==l:r|=sum(1<<b for _,b in S.get(u,{}))
                else:
                    for (a,b) in E.get(u,{}):
                        if R[i-l]>>a&1:r|=1<<b
            return r
        for _i in range(N):
            w='';R=[0];eps=rng.choice([0,.05,.2]);tot=rng.randint(30,200)
            while spec(w)<tot:
                o=[(bin(nxt(w+c,R)).count('1'),rng.random(),c) for c in '0LPC'];c=min(o)[2] if rng.random()>eps else rng.choice('0LPC')
                R.append(nxt(w+c,R));w+=c
            ws.append(w)
    ok=0;fail=[];mx=0
    for w in ws:
        r=build(w,E,S,F,W,rng,M)
        if r is None:fail.append(w);continue
        check(w,*r[:3]);ok+=1;mx=max(mx,r[0]);assert not bad(w)
    print(part,'words',len(ws),'built and checked',ok,'largest',mx,'nodes; not built',len(fail),'of which listed exceptions',sum(map(bad,fail)),'others:',' '.join(w for w in fail if not bad(w))[:600])

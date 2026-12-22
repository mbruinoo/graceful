"""Independent check of the certificates and of the towers they give. Nothing here is a search.
usage: check.py cert cert/tN.txt ..            check each certificate as a core tower X -> .. -> ring + X
       check.py grow cert/tN.txt b SIZE [leaf]  whole lines: legs a,b (b = 2t or 2t+1), a growing for ever by the certificate, up to SIZE nodes;
                                                'leaf' adds a leaf on v (legs a,b,1)
       check.py hang SIZE TREES SEED            the leg hung on a random node of a random tree with a throat
       check.py start starts.txt SIZE          the leg hung on the end of the short leg of each start line
A line is a dict node -> slot; every line is tested from the definition; an insert is undone by taking the leaf off and closing the slot."""
import sys
def load(f):
    L=open(f).read().split('\n');h=L[0].split();t=int(h[2]);T=[(l[0],list(map(int,l.split()[1:]))) for l in L[1:] if l.strip()]
    return t,T
def ring(x,t,ty):
    m=len(x)+2*t+1+ty;M=m-1;w=[]
    for i in range(t+1):
        w.append(t-i)
        if ty: w.append(M-t+i)
        elif i<t: w.append(M-t+1+i)
    return w+([t+1+z for z in x] if ty else [M-t-z for z in x])
def core_ok(w,t): m=len(w);return w[0]==t and sorted(w)==list(range(m)) and sorted(abs(a-b) for a,b in zip(w,w[1:]))==list(range(1,m))
def pos(w): return {abs(a-b):min(a,b) for a,b in zip(w,w[1:])}
def cert(f):
    t,T=load(f);assert T[0][0]=='s'
    assert core_ok(T[0][1],t);n3=0;where=[]
    for (o,x),(p,y) in zip(T,T[1:]):
        assert core_ok(y,t)
        if p=='3': assert len(x)==len(y);a,b=pos(x),pos(y);d=sum(a[l]!=b[l] for l in a);assert 1<=d<=3;n3+=1;where.append(len(y))
        else: assert p=='i' and len(y)==len(x)+1;g=y[-1];assert g>t and [z-(z>g) for z in y[:-1]]==x
    X=T[0][1];Y=T[-1][1];ty=len(Y)-len(X)-2*t-1;assert ty in(0,1) and Y==ring(X,t,ty)
    print(f"{f}: t={t} core {len(X)} leaves {len(Y)-len(X)} 3-steps {n3}: ok");return t,T,ty
def line_ok(L,E):
    n=len(L);return L[0]==0 and sorted(L.values())==list(range(n)) and len(E)==n-1 and sorted(abs(L[a]-L[b]) for a,b in E)==list(range(1,n))
def grow(f,b,size,leaf):
    t,T,ty=cert(f);assert b//2==t
    # nodes: 0=v, ('b',i), ('a',i), 'z' = leaf on v
    def whole(core): # outside: zigzag on leg b (inside the leaf on v, if any); then the core
        m=len(core);n=1+b+leaf+m;N=n-1;L={0:0};hi=N
        if leaf: L['z']=N;hi-=1
        lo=1
        for i in range(1,b+1):
            if i%2: L['b',i]=hi;hi-=1
            else: L['b',i]=lo;lo+=1
        # free slots lo..hi ; label k of the core is slot hi-k (the first node hangs on v by a bracket of length m)
        for i,z in enumerate(core,1): L['a',i]=hi-z
        return L
    def edges(m): return ([(0,'z')] if leaf else [])+[(0,('b',1))]+[(('b',i),('b',i+1)) for i in range(1,b)]+[(0,('a',1))]+[(('a',i),('a',i+1)) for i in range(1,m)]
    outer=[] # stack of rings
    prev=None;cnt=0;steps=0;gaps=[];last=None
    turn=0
    while True:
        for k,(o,w) in enumerate(T):
            if turn and k==0: continue
            c=w
            for _ in range(turn): c=ring(c,t,ty)
            m=len(c);L=whole(c);E=edges(m);assert line_ok(L,E),(turn,k);cnt+=1
            br=lambda L,E:{abs(L[a]-L[b]):min(L[a],L[b]) for a,b in E}
            if prev:
                P,PE=prev
                if o=='3': A,B=br(P,PE),br(L,E);assert len(P)==len(L) and sum(A[l]!=B[l] for l in A)<=3;steps+=1
                else:
                    g=L['a',m];Q={x:s-(s>g) for x,s in L.items() if x!=('a',m)};assert Q==P
            prev=(L,E)
            if len(L)>=size: print(f"  legs {m},{b}{',1' if leaf else ''}: {len(L)} nodes reached, {cnt} lines checked, {steps} 3-steps, {turn} full turns");return
        turn+=1
def growon(r,p,E,w,t,T,ty,size):
    # tree on slots 0..r-1 with brackets E, throat between p-1 and p; the leg grows on w, t slots from the throat
    assert all(a<p<=b for a,b in E);prev=None;turn=0;lines=0
    while True:
        for k,(o,c) in enumerate(T):
            if turn and k==0: continue
            for _ in range(turn): c=ring(c,t,ty)
            m=len(c);L={('r',s):s+(m if s>=p else 0) for s in range(r)}
            for i,z in enumerate(c,1): L['a',i]=p+m-1-z if w<p else p+z
            ed=[(('r',a),('r',b)) for a,b in E]+[(('r',w),('a',1))]+[(('a',i),('a',i+1)) for i in range(1,m)]
            assert sorted(L.values())==list(range(r+m)) and sorted(abs(L[a]-L[b]) for a,b in ed)==list(range(1,r+m)) and L['r',0]==0
            B={abs(L[a]-L[b]):min(L[a],L[b]) for a,b in ed};lines+=1
            if prev:
                if o=='3': assert sum(B[l]!=prev[1][l] for l in B)<=3
                else: g=L['a',m];assert {x:s-(s>g) for x,s in L.items() if x!=('a',m)}==prev[0]
            prev=(L,B)
            if r+m>=size: return lines
        turn+=1
def start(f,size):
    # lines 'b=.. : leg a | leg b' with a throat, v on 0; the leg grows on the end of leg a
    for l in open(f):
        A,B=[list(map(int,x.split())) for x in l.split(' : ')[1].split('|')];r=1+len(A)+len(B);E=[]
        for W in (A,B):
            q=0
            for z in W: E.append((min(q,z),max(q,z)));q=z
        p=max(a for a,_ in E)+1;w=A[-1];t=p-1-w if w<p else w-p;_,T=load(f'cert/t{t}.txt')
        k=growon(r,p,E,w,t,T,len(T[-1][1])-len(T[0][1])-2*t-1,size);print(f'legs {size-1-len(B)},{len(B)}: depth {t}, from leg a = {len(A)+len(T[0][1])} on, {k} lines checked, 0 wrong')
def hang(size,tries,seed):
    # R: random tree with a throat (every bracket passes over one gap), any node w of it at depth t = 1..8 from the throat; the leg grows on w
    import random,glob;rd=random.Random(seed);C={}
    for f in glob.glob('cert/t*.txt'): t,T=load(f);C[t]=(T,len(T[-1][1])-len(T[0][1])-2*t-1)
    lines=0;done=0;ds={}
    while done<tries:
        r=rd.randint(6,24);p=rd.randint(2,r-1);uf=list(range(r));E=[]
        def fd(x):
            while uf[x]!=x:x=uf[x]
            return x
        ok=True
        for l in range(r-1,0,-1):
            o=[i for i in range(max(0,p-l),min(p,r-l)) if fd(i)!=fd(i+l)]
            if not o: ok=False;break
            i=rd.choice(o);uf[fd(i)]=fd(i+l);E.append((i,i+l))
        if not ok: continue
        w=rd.randrange(r);t=p-1-w if w<p else w-p
        if t not in C: continue
        T,ty=C[t];done+=1;ds[t]=ds.get(t,0)+1;lines+=growon(r,p,E,w,t,T,ty,size)
    print(f'{done} random trees with a throat, leg hung at depth',dict(sorted(ds.items())),f'grown to {size} nodes: {lines} lines checked, 0 wrong')
if __name__=='__main__':
    if sys.argv[1]=='cert':
        for f in sys.argv[2:]: cert(f)
    elif sys.argv[1]=='start': start(sys.argv[2],int(sys.argv[3]))
    elif sys.argv[1]=='hang': hang(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
    else: grow(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),1 if len(sys.argv)>5 else 0)

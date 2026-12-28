# excluded => no labelling (complete SAT); and the long labeller on random words
import lob,random,time
rng=random.Random(1); ex=0; bad=0; met=0; unmet=0; t=time.time(); tried=0
while ex<600 and time.time()-t<150:
    L=rng.randint(6,9)
    kind=rng.choice([[1,3],[1,3],[0,2],[0,1,2,3]])
    w=[rng.choice(kind) if 0<i<L-1 else rng.randrange(4) for i in range(L)]
    if not lob.classD(w) or lob.nn(w)>26: continue
    T=lob.Tree(w); ns=T.nodes(0,L); sz=lob.sides(T,ns)
    c=(L-1)&1
    p=rng.choice([0,1,2,3,4,sz[0]-1]); q=rng.randrange(sz[c]); tried+=1
    E=lob.excluded(w,p,False,q,False)
    if E or rng.random()<0.03:
        r=lob.sat_label(T.col,T.edges,[(T.sp[0],p),(T.sp[-1],q)],sz,len(ns)-1,budget=10**6)
        if E: ex+=1; bad+= r is not None
        else: met+= r is not None; unmet+= r is None
print("tried",tried,"excluded",ex,"labelled although excluded",bad,"| control, not excluded: labelled",met,"not",unmet,flush=True)
S=lob.Labeller(); t=time.time(); n=0; good=0
while n<12:
    L=rng.randint(60,120); w=[rng.choice([0,1,2,3]) for _ in range(L)]
    if not lob.classD(w): continue
    n+=1
    T=lob.Tree(w); ns=T.nodes(0,L); sz=lob.sides(T,ns); c=(L-1)&1
    p=rng.randrange(5); q=rng.randrange(5,sz[c])
    r=S.solve(T,0,L,(p,False),(q,False))
    ok= r is not None and lob.verify(T,r) and r[T.sp[0]]==p and r[T.sp[-1]]==q
    good+=ok
    print(len(ns),p,q,ok,S.calls,round(time.time()-t,1),flush=True)

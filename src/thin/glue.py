# glue.py ROUNDS SEED: checks the gluing lemma on random pairs (L, H): L a random graceful line with a throat, H any random graceful line. Lines are lists of brackets (a, b) on slots.
# Compared: which leaves come off alone, which pairs of the same part are true pairs, before and after gluing. Also how often a pair with one leaf in each part comes off.
import sys,random
R=random.Random(int(sys.argv[2]))
def rline(m,throat):
    # random graceful line on m dots (every bracket length once, a tree), by random longest-first placement with restarts; throat: all brackets pass over one gap
    while True:
        g=R.randint(1,m-1);p=list(range(m))
        def f(x):
            while p[x]!=x:x=p[x]
            return x
        E=[];ok=True
        for d in range(m-1,0,-1):
            c=[a for a in range(m-d) if f(a)!=f(a+d) and (not throat or a<g<=a+d)]
            if not c: ok=False;break
            a=R.choice(c);p[f(a)]=f(a+d);E.append((a,a+d))
        if ok:return E,g
def off(E,m,S):
    f=lambda s:s-sum(x<s for x in S)
    return sorted(f(b)-f(a) for a,b in E if a not in S and b not in S)==list(range(1,m-len(S)))
def state(E,m):
    dg=[0]*m
    for a,b in E:dg[a]+=1;dg[b]+=1
    lf=[x for x in range(m) if dg[x]==1];one={x for x in lf if off(E,m,(x,))}
    pr={(x,y) for x in lf for y in lf if x<y and x not in one and y not in one and off(E,m,(x,y))}
    return lf,one,pr
bad=n=cross=crosspairs=ones=pairs=0
for _ in range(int(sys.argv[1])):
    a=R.randint(3,11);b=R.randint(2,10);L,g=rline(a,True);H,_=rline(b,False);side=R.randint(0,1)
    w=g-1 if side==0 else g; r=b-1
    # new slot of L's slots: right side shifts by r. H's dot at distance t from w: w on the left: the free slots are g..g+r-1, distance t -> slot w+t; mirror otherwise. H's far end is then next to the old right side
    lm=lambda s:s if s<g else s+r
    if side==0: hm=lambda t:g-1+t
    else: hm=lambda t:g+r-t
    G=[tuple(sorted((lm(x),lm(y)))) for x,y in L]+[tuple(sorted((hm(x),hm(y)))) for x,y in H]; m=a+r
    assert sorted(y-x for x,y in G)==list(range(1,m)),(L,H,G)
    lf,one,pr=state(L,a);lh,oh,ph=state(H,b);lG,oG,pG=state(G,m);W=lm(w)
    exp1={lm(x) for x in one if x!=w}|{hm(x) for x in oh if x!=0}
    s2=lambda x,y:tuple(sorted((x,y)))
    PL={lm(s) for s in range(a) if s!=w};PH={hm(t) for t in range(1,b)}
    # true pairs of the parts that avoid w
    expp={s2(lm(x),lm(y)) for x,y in pr if w not in (x,y)}|{s2(hm(x),hm(y)) for x,y in ph if 0 not in (x,y)}
    got={q for q in pG if (q[0] in PL)==(q[1] in PL)}
    n+=1;ones+=len(oG);pairs+=len(got);bad+= oG!=exp1 or got!=expp;crosspairs+=len(pG)-len(got)
print('glued',n,'violations',bad,'single peels',ones,'true pairs inside a part',pairs,'true pairs across',crosspairs)

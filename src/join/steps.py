# steps.py RULE KIND SEED COUNT NMIN NMAX : whole building orders of random trees, as steps T with the new leaf y marked [], for ../w3/out/w3beam.  A step is written once.
# RULE legs : backwards, take an inner leaf (its node has another branch) if there is one, else a tip.   RULE near : take a deepest leaf if it is at distance 4 or more, else as before.
# KIND: a family of ../w3/adv.py, or rnd (random recursive), long (path-like), legsonly (every leaf not on v on a node of degree 2)
import sys,random,subprocess; sys.path.insert(0,'../w3'); from plant import parse
rule,kind,seed,c,a,b=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]); R=random.Random(rule+kind+str(seed)); S={}
def code(ch,u,y): return '[]' if u==y else '('+''.join(sorted(code(ch,w,y) for w in ch[u]))+')'
def rand():
    n=R.randint(a,b); ch=[[] for _ in range(n)]; w={'rnd':0,'long':4,'legsonly':6}[kind]
    for i in range(1,n):
        u=0 if i<=3 else R.randrange(1,i) if not w or R.random()<.15 else R.randrange(max(1,i-w),i)
        ch[u].append(i)
    if kind=='legsonly':
        for u in range(n-1,0,-1):
            l=[x for x in ch[u] if not ch[x]]
            if l and len(ch[u])>1:
                q=l[0]
                for x in l[1:]: ch[u].remove(x); ch[q].append(x); q=x
                if len(l)==1: ch.append([]); ch[q].append(len(ch)-1)
    return code(ch,0,-1)
T=[rand() for _ in range(c)] if kind in('rnd','long','legsonly') else subprocess.run([sys.executable,'../w3/adv.py',kind,str(seed),str(c),str(a),str(b)],capture_output=True,text=True).stdout.split()
for t in T:
    ch=parse(t); m=len(ch); par=[-1]*m; dep=[0]*m
    for u in range(m):
        for w in ch[u]: par[w]=u
    st=[0]
    while st:
        u=st.pop()
        for w in ch[u]: dep[w]=dep[u]+1; st.append(w)
    alive=set(range(1,m))
    while 1:
        Y=[y for y in alive if not ch[y] and par[y]]
        if not Y: break
        inner=[y for y in Y if len(ch[par[y]])>1]; far=[y for y in Y if dep[y]>=4]
        if rule=='near' and far: d=max(dep[y] for y in far); y=R.choice([y for y in far if dep[y]==d])
        else: y=R.choice(inner or Y)
        S[code(ch,0,y)]=('tip' if len(ch[par[y]])==1 else 'inner'); alive.discard(y); ch[par[y]].remove(y)
for s in S: print(s)

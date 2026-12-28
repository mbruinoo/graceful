# Proposition 3 and section 7 by complete search on small words; the 191-node word by hand count
import lob,itertools,random,time
def places(w,k,part):
    """places of the chosen node of spine letter k (part: index in the letter) that some alpha-labelling gives it (complete SAT)"""
    T=lob.Tree(w); v=T.let[k][part]; ns=list(range(len(T.col))); sz=lob.sides(T,ns)
    n=sz[T.col[v]]; got=[]
    for p in range(n):
        r=lob.sat_label(T.col,T.edges,[(v,p)],sz,len(ns)-1,budget=10**7)
        if r is not None: got.append(p)
    return got,n,(sz[0]-1)*(sz[1]-1)%2
def words13(m): return [list(x) for x in itertools.product([1,3],repeat=m)]
t=time.time(); done=0; bad=0; full=0; empty=0; cases=[]
rng=random.Random(1)
for mid,part,name in ((0,0,"bare v"),(2,1,"middle of the leg")):
    cnt=0; t1=time.time()
    pool=[(a,b) for i in range(0,4) for j in range(0,4) for a in words13(i) for b in words13(j)]
    rng.shuffle(pool)
    for a,b in pool:
        w=[0]+a+[mid]+b+[0]; k=1+len(a)
        if lob.nn(w)>18 or not lob.classD(w): continue
        got,n,par=places(w,k,part); cnt+=1
        if any(p%2!=par for p in got): bad+=1; print("COUNTEREXAMPLE",w,got,par)
        if len(got)==len([p for p in range(n) if p%2==par]): full+=1
        if not got: empty+=1
        if time.time()-t1>100: break
    print(name,": words",cnt,"wrong parity found",bad,"| all places of the right parity taken:",full,"| no labelling at all:",empty,flush=True)
# kind II example: 1 2 (0 2)^a 1 (2 0)^b 2 1
for a,b in ((0,0),(1,0),(0,1)):
    w=[1,2]+[0,2]*a+[1]+[2,0]*b+[2,1]; k=2+2*a
    if lob.nn(w)>24: continue
    got,n,par=places(w,k,0)
    print("kind II",w,"places of v",got,"of",n,"count parity",par,flush=True)
w=[0]+[3,1]*23+[0]+[1]*25+[0]; k=1+46; T=lob.Tree(w); v=T.sp[k]
R=T.col.count(T.col[v]); A=T.col.count(0); C=T.col.count(1)
two=[u for u in range(len(T.col)) if sum(u in e for e in T.edges)==2]
print("191 word: nodes",len(T.col),"R",R,"two-nodes",two==[v],"(A-1)(C-1) mod 2 =",(A-1)*(C-1)%2,"59 mod 2 = 1; parts",lob.nn(w[:k]),lob.nn(w[k+1:]))
# smallest in the family 0 (31)^a 0 1^b 0 with R>=119, parts >=50, range [59,R-60] non-empty
best=None
for a in range(0,80):
    for b in range(0,200):
        w=[0]+[3,1]*a+[0]+[1]*b+[0]; n=lob.nn(w)
        if best and n>=best[0]: break
        k=1+2*a
        if lob.nn(w[:k])<50 or lob.nn(w[k+1:])<50: continue
        R=sum(lob.Tree(w).col.count(c) for c in [lob.Tree(w).col[lob.Tree(w).sp[k]]])
        if R>=119: best=(n,a,b,R); break
print("smallest in the family: nodes, a, b, R =",best)

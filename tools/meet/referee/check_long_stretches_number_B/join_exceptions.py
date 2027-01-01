# Reader B, section 7 from end to end for a tree that is GIVEN FIRST, with two exceptions in the inner opening.
# The tree: a hub with three legs of prescribed lengths. k=8, p=15, v=5. Hub and two leaves in the outer opening (5 auxiliary
# paths), the third leaf in the inner one (7 auxiliary paths, two of them with an edge inside one list, lengths 1 and 2).
# Passes: shifts, and Lemma 2 (exchange, exchange and trade) with our own table. Written from the page; no earlier program used.
import random,sys
from itertools import product
from ortools.sat.python import cp_model as cp
k,p,v,a=8,15,5,2
LINE={'keep':('01346','12457','20538'),'swap':('01427','13556','20348'),'trade':('027','1031556','23448')}
rnd=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def solver(t=20):
    s=cp.CpSolver();s.parameters.num_workers=1;s.parameters.max_time_in_seconds=t;s.parameters.random_seed=rnd.randrange(10**6);return s
def nb(E):
    A={}
    for e in E:
        for u,w in (e,e[::-1]): A.setdefault(u,[]).append(w)
    return A
def comps(nodes,E):
    A=nb(E);seen=set();out=[]
    for n in nodes:
        if n in seen: continue
        st=[n];seen.add(n);c=set()
        while st:
            q=st.pop();c.add(q)
            for r in A.get(q,[]):
                if r not in seen: seen.add(r);st.append(r)
        out.append(c)
    return out
def opening(U,V,spec,exc):
    """forest on lists X=('x',0..U-1), Y=('y',0..V-1); spec: node->degree; exc: edges inside a list; marks: last p of X.
    every sum 0..U+V-k-1 once (an exception of length j pays the sum j-1); special nodes and exceptions in different components."""
    M=U+V-k;deg={('x',i):2 for i in range(U)};deg.update({('y',j):2 for j in range(V)})
    for i in range(U-p,U): deg['x',i]=1
    deg.update(spec);paid=set()
    for e in exc:
        paid.add(abs(e[0][1]-e[1][1])-1)
        for q in e: deg[q]-=1
    m=cp.CpModel();z={(i,j):m.NewBoolVar('') for i in range(U) for j in range(V) if i+j<M and i+j not in paid}
    for i in range(U): m.Add(sum(z[i,j] for j in range(V) if (i,j) in z)==deg['x',i])
    for j in range(V): m.Add(sum(z[i,j] for i in range(U) if (i,j) in z)==deg['y',j])
    for s in range(M):
        if s not in paid: m.Add(sum(z[i,s-i] for i in range(U) if (i,s-i) in z)==1)
    marked=[(q,) for q in spec]+[tuple(e) for e in exc]
    for _ in range(60):
        s=solver(15)
        if s.Solve(m) not in (cp.OPTIMAL,cp.FEASIBLE): return None
        E=[(('x',i),('y',j)) for (i,j),b in z.items() if s.Value(b)]+list(exc);bad=0
        for c in comps(list(deg),E):
            ed=[e for e in E if e[0] in c]
            if len(ed)>=len(c) or sum(q[0] in c for q in marked)>1:
                bad=1;m.AddBoolOr([z[e[0][1],e[1][1]].Not() for e in ed if e not in exc])
        if not bad: return E
    return None
def find_open(kind):
    while 1:
        if kind=='outer':
            cs=[rnd.choice('xy') for _ in range(3)];pl=[rnd.randint(0,14),rnd.randint(0,45)];D=sum(s for c,s in zip(cs,(-1,1,1)) if c=='x')
            pl.append(k*(k-1)+D*(D-1)//2+pl[0]-pl[1]);ns=list(zip(cs,pl));
            if min(pl)<0 or len(set(ns))<3: continue
            spec=dict(zip(ns,(3,1,1)));exc=[]
        else:
            c=rnd.choice('xy');D=int(c=='x');q=rnd.randrange(0,24,2);ii=(k*(k-1)-2-q)//2;i=rnd.randint(max(0,ii-22),min(22,ii));ns=[(c,q)]
            exc=[(('x',i),('x',i+1)),(('y',ii-i),('y',ii-i+2))];spec={(c,q):1}
            if len({*ns,*exc[0],*exc[1]})<5: continue
        V=max([q[1] for q in list(spec)+[w for e in exc for w in e]])+rnd.randint(4,12);U=V+k-1+D
        if any(q[0]=='x' and q[1]>=U-p for q in list(spec)+[w for e in exc for w in e]): continue
        E=opening(U,V,spec,exc)
        if E: return U,V,E,ns
class Side:                                    # an opening that grows; self.at[name]=place of that end now
    def __init__(s,U,V,E): s.U,s.V,s.E=U,V,list(E);s.at={i:i for i in range(U-p,U)}
    def loc(s,e): return s.at[e]-(s.U-p)
    def go(s,al,be):
        assert all(sorted(i+q[i] for i in range(p))==list(range(k-1,3*k-2)) for q in (al,be))
        for e,x in s.at.items():
            y=al[x-(s.U-p)];n=be[y];s.E+=[(('x',x),('y',s.V+y)),(('x',s.U+n),('y',s.V+y))];s.at[e]=s.U+n
        s.U+=p;s.V+=p
    def shifts(s): sh=[(i+k-1)%p for i in range(p)];s.go(sh,sh)
    def four(s,pairs):                         # pairs (e,f,trade): e and f change places; with trade e gets 6 edges and f 10
        ts=rnd.sample(range(v),len(pairs));m=cp.CpModel();al=[m.NewIntVar(0,p-1,'') for _ in range(p)];be=[m.NewIntVar(0,p-1,'') for _ in range(p)]
        for q in (al,be):
            m.AddAllDifferent(q);S=[m.NewIntVar(k-1,3*k-3,'') for _ in q]
            for i in range(p): m.Add(S[i]==q[i]+i)
            m.AddAllDifferent(S)
        for (e,f,_),t in zip(pairs,ts): m.AddElement(al[s.loc(e)],be,t);m.AddElement(al[s.loc(f)],be,v+t)
        so=solver();assert so.Solve(m) in (cp.OPTIMAL,cp.FEASIBLE);A=[so.Value(x) for x in al];B=[so.Value(x) for x in be]
        was={e:s.loc(e) for e in s.at};s.go(A,B);back={x:e for e,x in s.at.items()}
        for t in range(v):
            kind='keep' if t not in ts else 'trade' if pairs[ts.index(t)][2] else 'swap';u=(t+a)%v
            for ln in LINE[kind]:
                pl=[('x',s.U-p+int(c)*v+t) if q%2==0 else ('y',s.V+int(c)*v+u) for q,c in enumerate(ln)]
                s.E+=[(pl[q],pl[q+1]) if q%2==0 else (pl[q+1],pl[q]) for q in range(len(pl)-1)];s.at[back[pl[0][1]]]=pl[-1][1]
        s.U+=2*p;s.V+=2*p
        s.go([B.index(i) for i in range(p)],[A.index(i) for i in range(p)])
        for e,f,_ in pairs: was[e],was[f]=was[f],was[e]
        assert was=={e:s.loc(e) for e in s.at}
def walk(A,st,nx):
    pr,cu,d=st,nx,1
    while len(A[cu])==2: pr,cu=cu,[w for w in A[cu] if w!=pr][0];d+=1
    return cu,d
def run(legs_from):
    U,V,E,(hub,la,lb)=find_open('outer');U2,V2,E2,(lc,)=find_open('inner')
    A=nb(E);B=nb(E2);P=60                          # passes for each opening
    n1,n2=U+V,U2+V2;N=n1+n2+4*p*P-1
    inc=[walk(A,hub,w) for w in A[hub]];ea,eb=walk(A,la,A[la][0]),walk(A,lb,A[lb][0]);ec=walk(B,lc,B[lc][0])
    def auxs(Ad,first,used):
        out=[]
        for t in range(first,first+p):
            if t not in used: w,d=walk(Ad,('x',t),Ad['x',t][0]);out.append((t,w[1],d));used|={t,w[1]}
        return out
    ao=auxs(A,U-p,{w[1] for w,_ in inc+[ea,eb]});ai=auxs(B,U2-p,{ec[0][1]})
    assert len(ao)==k-3 and len(ai)==k-1
    odd=[x for x in ai if x[2]%2];ev=[x for x in ai if x[2]%2==0];assert len(odd)==2 and all(x[2]%2==0 for x in ao)
    vo=lambda d,e: d+2*P*e                        # value of an outer path with e ends
    vi=lambda d,e: d+(2*P+1)*e
    con=[[('o',None,inc[0][0][1]),('i',)+ev[0][:2],('o',ea[0][1],None)],[('o',None,inc[1][0][1]),('i',)+ev[1][:2],('o',eb[0][1],None)],[('o',None,inc[2][0][1]),('i',ec[0][1],None)]]
    val=[vo(inc[0][1],1)+vi(ev[0][2],2)+vo(ea[1],1),vo(inc[1][1],1)+vi(ev[1][2],2)+vo(eb[1],1),vo(inc[2][1],1)+vi(ec[1],1)]
    pk=[([('i',)+ev[2+q][:2],('o',)+ao[q][:2]],vi(ev[2+q][2],2)+vo(ao[q][2],2)) for q in range(3)]
    pk.append(([('i',)+odd[0][:2],('o',)+ao[3][:2],('i',)+odd[1][:2],('o',)+ao[4][:2]],vi(odd[0][2],2)+vi(odd[1][2],2)+vo(ao[3][2],2)+vo(ao[4][2],2)))
    assert sum(val)+sum(x[1] for x in pk)==N and all(x[1]%2==0 for x in pk)
    want=legs_from(val,[x[1] for x in pk]);assert sum(want)==N
    # ---- from here on the tree (want) is given
    best=min((abs(want[0]-val[0]-sum(x[1] for x,g in zip(pk,c) if g==0))+abs(want[2]-val[2]-sum(x[1] for x,g in zip(pk,c) if g==2)),c) for c in product(range(3),repeat=len(pk)))[1]
    for (blk,w),g in zip(pk,best): con[g][1:1]=blk;val[g]+=w
    O,I=Side(U,V,E),Side(U2,V2,E2);ends=[[x for s_ in c if s_[0]=='o' for x in s_[1:] if x is not None] for c in con]
    used=0;miss=[want[0]-val[0],want[2]-val[2]];assert all(x%2==0 for x in miss);moved=sum(map(abs,miss))
    while any(miss):                               # both borders at once, one exchange with trade for each
        pr=[]
        for q,g in ((0,0),(1,2)):
            if miss[q]:
                e=rnd.choice([x for x in ends[g] if x not in sum(pr,())]);f=rnd.choice([x for x in ends[1] if x not in sum(pr,())])
                pr.append((f,e) if miss[q]>0 else (e,f));miss[q]-=2 if miss[q]>0 else -2
        O.four([x+(True,) for x in pr]);used+=4
    for _ in range(P): I.shifts()
    goal={}
    for c in con:
        for s1,s2 in zip(c,c[1:]):
            oe,ie=(s1[2],s2[1]) if s1[0]=='o' else (s2[1],s1[2])
            goal[oe]=(p-1-I.loc(ie)-(k-1))%p       # local place of the inner end seen from outside: p-1-loc; join i with (i+k-1) mod p
    assert sorted(goal)==sorted(O.at) and sorted(goal.values())==list(range(p))
    def batches():                                 # the permutation place -> goal as two involutions, in batches of two swaps
        to={O.loc(e):goal[e] for e in O.at};seen=set();i1=[];i2=[]
        for s0 in range(p):
            if s0 in seen: continue
            c=[s0]
            while to[c[-1]]!=s0: c.append(to[c[-1]])
            seen|=set(c);L=len(c)
            i1+=[(c[i],c[-i%L]) for i in range(L) if i<-i%L];i2+=[(c[i],c[(1-i)%L]) for i in range(L) if i<(1-i)%L]
        return [i1[i:i+2] for i in range(0,len(i1),2)]+[i2[i:i+2] for i in range(0,len(i2),2)]
    while used+4*len(batches())<P: O.shifts();used+=1     # shifts move the ends, so the permutation is read afresh
    todo=batches()
    while used+4*len(todo)<P: todo.append([])
    if used+4*len(todo)!=P: return None             # wrong remainder mod 4: try another tree
    for sw in todo:
        at={O.loc(e):e for e in O.at};O.four([(at[x],at[y],False) for x,y in sw])
    assert all(O.loc(e)==goal[e] for e in O.at)
    num={('o','x',i):i for i in range(O.U)};num.update({('o','y',j):N-j for j in range(O.V)})
    # inner: its marked list is the true Y; counted from the middle
    nX,nY=O.U+I.V,O.V+I.U
    num.update({('i','y',j):nX-1-j for j in range(I.V)});num.update({('i','x',i):N-(nY-1-i) for i in range(I.U)})
    ed=[(num[('o',)+e],num[('o',)+f]) for e,f in O.E]+[(num[('i',)+e],num[('i',)+f]) for e,f in I.E]
    ed+=[(O.U-p+i,N-(O.V+(i+k-1)%p)) for i in range(p)]
    assert sorted(num.values())==list(range(N+1)) and len(ed)==N and sorted(abs(x-y) for x,y in ed)==list(range(1,N+1))
    T=nb(ed);H=num[('o',)+hub];assert len(T)==N+1 and len(T[H])==3 and len(comps(list(T),ed))==1
    got={w:d for w,d in (walk(T,H,x) for x in T[H])};ln=[got[num[('o',)+la]],got[num[('o',)+lb]],got[num[('i',)+lc]]]
    assert ln==want
    return N,ln,moved
def legs(val,pk):                                  # a tree asked for: some split, then moved by up to 12 edges at each border
    w=val[:]
    for x in pk: w[rnd.randrange(3)]+=x
    d,e=2*rnd.randint(-6,6),2*rnd.randint(-6,6);return [w[0]+d,w[1]-d-e,w[2]+e]
if __name__=='__main__':
    done=0;tries=0
    while done<int(sys.argv[2] if len(sys.argv)>2 else 2):
        tries+=1;r=run(legs)
        if r: done+=1;print("graceful: N=%d, legs %s as asked for, %d edges moved by trades, 2 edges miss the cut"%(r[0],r[1],r[2]))
    print("join_exceptions:",done,"given trees labelled")

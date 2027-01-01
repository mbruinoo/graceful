# Referee A: section 7 end to end on a small scale. A spider with three legs: hub and two leaves in the outer opening,
# the third leaf in the inner one (squares). k=5, p=9. Passes, permutations, trades and the meeting are carried out;
# the result is checked as a graceful labelling of a spider whose leg lengths are those predicted by the 'values'.
import random, sys
from itertools import permutations
from ortools.sat.python import cp_model
random.seed(3)
k=5;p=9;v=3
TAB={'keep':("02356","10437","21548"),'exch':("01427","13556","20348"),'trade':("027","1031556","23448")}
ADM=[]
def rec(i,us,ss,cur):
    if i==p: ADM.append(tuple(cur));return
    for j in range(p):
        s=i+j
        if k-1<=s<=3*(k-1) and not us>>j&1 and not ss>>s&1: rec(i+1,us|1<<j,ss|1<<s,cur+[j])
rec(0,0,0,[])
inv=lambda q:tuple(sorted(range(p),key=lambda i:q[i]))
comp=lambda a,b:tuple(b[a[i]] for i in range(p))       # first a then b
PASS={}
for a in ADM:
    for b in ADM: PASS.setdefault(comp(a,b),(a,b))
print("admissible matchings",len(ADM),"permutations in one pass",len(PASS))
def word(perm):                                         # a product of passes
    if perm in PASS: return [perm]
    for a in PASS:
        b=comp(inv(a),perm)
        if b in PASS: return [a,b]
    for _ in range(50):
        a=random.choice(list(PASS));w=word2(comp(inv(a),perm))
        if w: return [a]+w
    raise Exception
def word2(perm):
    for a in PASS:
        b=comp(inv(a),perm)
        if b in PASS: return [a,b]
def outer(hubside,asd,bsd,rnd):
    """random forest: full lists, sums 0..n-k-1 once, marks the last p of X; hub, leaves a,b each with their incidences."""
    sgn=[(hubside,-1),(asd,1),(bsd,1)];D=sum(s for c,s in sgn if c==0);tgt=k*(k-1)+D*(D-1)//2
    for _ in range(4000):
        h=random.randint(0,12);a=random.randint(0,30);b=tgt+h-a
        if b<0 or len({(hubside,h),(asd,a),(bsd,b)})<3: continue
        V=random.randint(max(h,a,b)+6,max(h,a,b)+14);U=V+k-1+D
        if any(c==0 and x>=U-p for c,x in((hubside,h),(asd,a),(bsd,b))): continue
        dx=[2]*U;dy=[2]*V
        for i in range(U-p,U):dx[i]=1
        for (c,x),d in zip(((hubside,h),(asd,a),(bsd,b)),(3,1,1)): (dx if c==0 else dy)[x]=d
        M=U+V-k
        if sum(dx)!=M or sum(dy)!=M: continue
        for seed in range(6):
            m=cp_model.CpModel();z={(i,j):m.NewBoolVar('') for i in range(U) for j in range(V) if i+j<M}
            for i in range(U): m.Add(sum(z[i,j] for j in range(V) if (i,j) in z)==dx[i])
            for j in range(V): m.Add(sum(z[i,j] for i in range(U) if (i,j) in z)==dy[j])
            for s in range(M): m.Add(sum(z[i,s-i] for i in range(U) if (i,s-i) in z)==1)
            for e in z: 
                if random.random()<.5: m.AddHint(z[e],random.randint(0,1))
            sv=cp_model.CpSolver();sv.parameters.num_workers=1;sv.parameters.random_seed=random.randrange(10**6);sv.parameters.max_time_in_seconds=5;sv.parameters.randomize_search=True
            for cut in range(25):
                if sv.Solve(m) not in (cp_model.OPTIMAL,cp_model.FEASIBLE): break
                E=[e for e in z if sv.Value(z[e])]
                adj={}
                for i,j in E: adj.setdefault((0,i),[]).append((1,j));adj.setdefault((1,j),[]).append((0,i))
                seen={};bad=[];cs=[]
                for w in [(0,i) for i in range(U)]+[(1,j) for j in range(V)]:
                    if w in seen: continue
                    st=[w];seen[w]=1;c=[]
                    while st:
                        q=st.pop();c.append(q)
                        for r in adj[q]:
                            if r not in seen: seen[r]=1;st.append(r)
                    cs.append(set(c))
                    ed=sum(len(adj[q]) for q in c)//2
                    sp=sum(q in c for q in((hubside,h),(asd,a),(bsd,b)))
                    if ed>=len(c) or sp>1: bad.append([e for e in E if (0,e[0]) in cs[-1]])
                if not bad and len(cs)==k: return U,V,E,(hubside,h),(asd,a),(bsd,b)
                for be in bad: m.Add(sum(z[e] for e in be)<=len(be)-1)
    return None
def square(l):
    E=[]
    for r in range(l):
        m=2*r+1
        for b in (r*r-r,r*r-r+m):
            for i in range(m): E.append((b+i,r*r+(i+r)%m))
    return E
class Grow:
    def __init__(s,U,V,E): s.U,s.V,s.E=U,V,list(E);s.at=list(range(U-p,U))      # at[t]: the place where end t is now
    def loc(s): return [x-(s.U-p) for x in s.at]
    def dopass(s,a,b):
        new=[]
        for x in s.at:
            i=x-(s.U-p);y=a[i];n=b[y];s.E+=[(x,s.V+y),(s.U+n,s.V+y)];new.append(s.U+n)
        s.at=new;s.U+=p;s.V+=p
    def perm(s,q): s.dopass(*PASS[q])
    def middle(s,lines):
        new=[None]*p;a=(v-1)//2
        for t,n in enumerate(lines):
            u=(t+a)%v
            for st in TAB[n]:
                pl=[(s.U-p+int(c)*v+t) if q%2==0 else s.V+int(c)*v+u for q,c in enumerate(st)]
                for q in range(len(pl)-1): s.E.append((pl[q],pl[q+1]) if q%2==0 else (pl[q+1],pl[q]))
                new[s.at.index(pl[0])]=pl[-1]
        s.at=new;s.U+=2*p;s.V+=2*p
    def trade(s,e,f):                                   # end e loses two edges, f gains two; four passes
        L=s.loc();t=random.randrange(v)
        for q in PASS:
            if q[L[e]]==t and q[L[f]]==v+t: break
        else: raise Exception
        was=s.loc();s.perm(q);s.middle(['trade' if i==t else 'keep' for i in range(v)])
        # inverse pass: first inverse of b, then of a
        a,b=PASS[q];s.dopass(inv(b),inv(a))
        now=s.loc();w=was[:];w[e],w[f]=w[f],w[e];assert now==w
        sm=sorted(i+j for i,j in s.E);assert sm==list(range(s.U+s.V-k))
def trace(E):
    adj={}
    for i,j in E: adj.setdefault((0,i),[]).append((1,j));adj.setdefault((1,j),[]).append((0,i))
    return adj
def build(hs,as_,bs,T,ntr):
    o=outer(hs,as_,bs,0)
    U,V,E,hub,la,lb=o
    G=Grow(U,V,E);adj=trace(E)
    def walk(st,nx):
        pr,cu=st,nx;d=1
        while len(adj[cu])==2: pr,cu=cu,[w for w in adj[cu] if w!=pr][0];d+=1
        return cu,d
    idx=lambda w:w[1]-(U-p)
    inc=[walk(hub,w) for w in adj[hub]];ea=walk(la,adj[la][0])[0];eb=walk(lb,adj[lb][0])[0]
    assert all(w[0]==0 and w[1]>=U-p for w,_ in inc)
    aux=[];used={idx(w) for w,_ in inc}|{idx(ea),idx(eb)}
    for t in range(p):
        if t not in used:
            w=walk((0,U-p+t),adj[(0,U-p+t)][0])[0];aux.append((t,idx(w)));used|={t,idx(w)}
    # inner: squares, k=5: last 9 of X are marks, place 20 is the leaf
    I=Grow(30,25,square(5));ia=trace(square(5));adj=ia
    lw=walk((0,20),ia[(0,20)][0])[0];U2=30;il=lw[1]-21;iaux=[];us={il}
    for t in range(p):
        if t not in us: w=walk((0,21+t),ia[(0,21+t)][0])[0];iaux.append((t,w[1]-21));us|={t,w[1]-21}
    random.shuffle(iaux);random.shuffle(aux);random.shuffle(inc)
    # connections: a: O..O with an extra inner path; b: the same; c: O..I. Two packets (O,I) go to random legs.
    con=[[inc[0][0],iaux[0],ea],[inc[1][0],iaux[1],eb],[inc[2][0],None,None]]
    seq=[[('o',None,idx(inc[0][0])),('i',)+iaux[0],('o',idx(ea),None)],[('o',None,idx(inc[1][0])),('i',)+iaux[1],('o',idx(eb),None)],[('o',None,idx(inc[2][0])),('i',il,None)]]
    for q in range(2):
        c=random.choice(seq);c[1:1]=[('i',)+iaux[2+q],('o',)+aux[q]]
    ends=[[x for s_ in c if s_[0]=='o' for x in s_[1:] if x is not None] for c in seq]
    delta=[0]*3
    for _ in range(ntr):                                 # random trades between ends of different legs
        x,y=random.sample(range(3),2);G.trade(random.choice(ends[x]),random.choice(ends[y]));delta[x]-=2;delta[y]+=2
    for _ in range(T-len(seq)): I.perm(random.choice(list(PASS)))
    # meetings: outer end -> inner end
    tgt=[None]*p;il_=I.loc()
    for c in seq:
        for s1,s2 in zip(c,c[1:]):
            oe,ie=(s1[2],s2[1]) if s1[0]=='o' else (s2[1],s1[2])
            # inner local index j' in the list from the middle; seen from the outside j=p-1-j'; join i with j=(i+k-1)%p
            j=p-1-il_[ie];tgt[oe]=(j-(k-1))%p
    assert sorted(tgt)==list(range(p))
    L=G.loc();q=[None]*p
    for t in range(p): q[L[t]]=tgt[t]
    w=word(tuple(q)); [G.perm(x) for x in w]
    assert G.loc()==tgt
    # final labelling. Outer X place i -> i, Y place j -> N-j. Inner marked list is the true Y.
    oa=trace(E);val=[]
    def edges(a,t,b):
        pr,cu,d=(0,b+t),a[(0,b+t)][0],1
        while len(a[cu])==2: pr,cu=cu,[w for w in a[cu] if w!=pr][0];d+=1
        return d
    Po=(G.U-U)//p;Pi=(I.U-30)//p
    for c,dl in zip(seq,delta):
        x=dl
        for s_ in c:
            e=[t for t in s_[1:] if t is not None]
            x+=edges(oa if s_[0]=='o' else ia,e[0],U-p if s_[0]=='o' else 21)+len(e)*(2*Po if s_[0]=='o' else 2*Pi+1)
        val.append(x)
    N=G.U+G.V+I.U+I.V-1;lx=lambda i:i;ly=lambda j:N-j
    nX=G.U+I.V;nY=G.V+I.U
    ed=[(i,N-j) for i,j in G.E]+[(nX-1-j,N-(nY-1-i)) for i,j in I.E]
    for i in range(p):
        j=(i+k-1)%p; ed.append((G.U-p+i,N-(G.V+j)))
    assert len(ed)==N and sorted(abs(a-b) for a,b in ed)==list(range(1,N+1)) and len({x for e in ed for x in e})==N+1
    ad={}
    for a,b in ed: ad.setdefault(a,[]).append(b);ad.setdefault(b,[]).append(a)
    H=hub[1] if hub[0]==0 else N-hub[1]
    A=la[1] if la[0]==0 else N-la[1];B=lb[1] if lb[0]==0 else N-lb[1]
    legs={}
    for w in ad[H]:
        pr,cu,d=H,w,1
        while len(ad[cu])==2: pr,cu=cu,[y for y in ad[cu] if y!=pr][0];d+=1
        assert len(ad[cu])==1;legs[cu]=d
    assert len(ad[H])==3 and sum(legs.values())==N and A in legs and B in legs
    assert sorted(val)==sorted(legs.values())        # the 'values' of section 7 predict the leg lengths exactly
    return N,sorted(legs.values()),delta
ok=0
for hs,a,b in [(0,0,0),(0,0,1),(0,1,1),(1,0,0),(1,0,1),(1,1,1)]:
    for r in range(2):
        try: R=build(hs,a,b,8,r*3)
        except TypeError: print("no small opening found for colours",hs,a,b);break
        print("graceful spider, N =",R[0],"legs",R[1],"edges moved by trades",R[2]);ok+=1
print("joined trees:",ok)

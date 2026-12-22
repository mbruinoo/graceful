# build.py CERT FINALS TESTS [seed] : builds graceful labellings of lobsters from the table and tests each on the bare tree.
# Shares no code with the searches. A tree here is a word [(K, L), ...]: spine node with K leaves and an arm carrying L leaves.
# CERT lines   C arms 0 0 | K L ... | vectors | near side / far side | independent vectors        FINALS lines  F arms | K L ... | vectors | nodes in slot order
import sys,random
from fractions import Fraction as Fr
sys.setrecursionlimit(10000)
def solve(G,r):
    """non-negative whole m with sum m_i G_i = r, G independent; None if there is none"""
    n=len(G);A=[[Fr(g[i]) for g in G]+[Fr(r[i])] for i in range(len(r))];row=0;piv=[]
    for c in range(n):
        q=next((i for i in range(row,len(A)) if A[i][c]!=0),None)
        if q is None:return None
        A[row],A[q]=A[q],A[row];f=A[row][c];A[row]=[x/f for x in A[row]]
        for i in range(len(A)):
            if i!=row and A[i][c]!=0:f=A[i][c];A[i]=[x-f*y for x,y in zip(A[i],A[row])]
        row+=1
    if any(a[n]!=0 for a in A[row:]):return None
    m=[A[i][n] for i in range(n)]
    return [int(x) for x in m] if all(x>=0 and x.denominator==1 for x in m) else None
def anyComb(G,r):
    """the same for vectors that need not be independent (small search)"""
    def go(i,r):
        if not any(r):return [0]*(len(G)-i)
        if i==len(G):return None
        k=min([a//b for a,b in zip(r,G[i]) if b],default=0)
        for m in range(k,-1,-1):
            z=go(i+1,[a-m*b for a,b in zip(r,G[i])])
            if z is not None:return [m]+z
        return None
    return go(0,list(r))
class Line:
    """nodes in slot order as (kind, letter, id); far = first slot beyond the gap (None: no gap)"""
    def __init__(s,toks,far):s.N=[(t[0],int(t[1:]),i) for i,t in enumerate(toks)];s.far=far;s.nid=len(toks)
    def pos(s):return {n[2]:i for i,n in enumerate(s.N)}
    def parent(s,n):return next(q for q in s.N if q[1]==n[1] and q[0]==('x' if n[0]=='k' else 'y'))
    def lengths(s):
        P=s.pos();c={(q[0],q[1]):P[q[2]] for q in s.N if q[0] in 'xy'};E=[]
        for q in s.N:
            i=P[q[2]]
            if q[0]=='x' and q[1]>1:E.append((c['x',q[1]-1],i))
            if q[0] in 'yk':E.append((c['x',q[1]],i))
            if q[0]=='l':E.append((c['y',q[1]],i))
        return E
    def clean(s,D,E):
        P=s.pos();c={(q[0],q[1]):P[q[2]] for q in s.N if q[0] in 'xy'};S=[P[d[2]] for d in D];ln=[abs(P[d[2]]-c[('x' if d[0]=='k' else 'y'),d[1]]) for d in D]
        return all(sum(min(e)<p<max(e) for p in S)==sum(l<abs(e[0]-e[1]) for l in ln) for e in E)
    def find(s,v,k,lock):
        """a clean set of leaves of x's with vector v; it may not lie outside x1 nor (with a gap) between the last spine node and the gap"""
        import itertools
        P=s.pos();E=s.lengths();first=P[next(q[2] for q in s.N if q[:2]==('x',1))];last=P[next(q[2] for q in s.N if q[:2]==('x',k))]
        ok=lambda i:i>first and not (lock and (last<i<s.far if last<s.far else s.far<=i<last))
        pools=[[q for q in s.N if q[0]=='k' and q[1]==j+1 and ok(P[q[2]])] for j in range(len(v))]
        for D in itertools.product(*[itertools.combinations(p,c) for p,c in zip(pools,v)]):
            D=[d for t in D for d in t]
            if D and s.clean(D,E):return D
        return None
    def double(s,D):
        P=s.pos();Q={(q[0],q[1]):P[q[2]] for q in s.N if q[0] in 'xy'};R=[];far=s.far;ids={d[2] for d in D};new=[]
        for i,q in enumerate(s.N):
            if q[2] in ids:
                c=(q[0],q[1],s.nid);s.nid+=1;new.append(c)
                R+= [c,q] if Q[('x' if q[0]=='k' else 'y'),q[1]]>i else [q,c]
                if s.far is not None and i<s.far:far+=1
            else:R.append(q)
        s.N=R;s.far=far
def realise(rec,K,k,lock):
    """line of the record with the leaf numbers K"""
    arms,W,G,toks,far=rec;L=Line(toks,far);st=W[::2]
    m=solve(G,[a-b for a,b in zip(K,st)])
    if m is None:m=anyComb(G,[a-b for a,b in zip(K,st)])
    if m is None:return None
    late=[]
    for g,c in zip(G,m):
        if not c:continue
        D=L.find(g,k,lock)
        if D is None:late.append((g,c));continue
        for _ in range(c):L.double(D)
    for g,c in late:                                   # only a free leaf of an end node is not in the line itself
        assert sum(g)==1
        j=g.index(1)+1
        for _ in range(c):
            q=('k',j,L.nid);L.nid+=1;x=next(i for i,n in enumerate(L.N) if n[:2]==('x',j))
            if j==1 and x==0:L.N.append(q)              # x1 on slot 0: at the far end
            else:
                assert lock and x in(L.far-1,L.far);L.N.insert(L.far,q)
                if x==L.far:L.far+=1                     # x on the far side: the new leaf is the last node of the near side
    return L
def load(cert,fin):
    T={};F={}
    for l in open(cert):
        a=[z.strip() for z in l[2:].split('|')];p=tuple(map(int,a[0].split()[0].split(',')));assert a[0].split()[1:]==['0','0'];n,f=[z.split() for z in a[3].split('/')]
        T.setdefault(p,[]).append((p,list(map(int,a[1].split())),[tuple(map(int,g.split(','))) for g in a[4].split()],n+f,len(n)))
    for fn in fin:
        for l in open(fn):
            a=[z.strip() for z in l[2:].split('|')];p=tuple(map(int,a[0].split(',')));F.setdefault(p,[]).append((p,list(map(int,a[1].split())),[tuple(map(int,g.split(','))) for g in a[2].split()],a[3].split(),None))
    return T,F
def fits(rec,K):
    r=[a-b for a,b in zip(K,rec[1][::2])]
    return min(r)>=0 and (solve(rec[2],r) if rec[4] is not None else anyComb(rec[2],r)) is not None
def plan(T,F,w):
    """list of (record, start, length)"""
    R=max(map(len,T));Fm=max(map(len,F));dead=set();n=len(w)
    st=[(0,[])]
    while st:
        i,pl=st.pop()
        if i==n:return pl
        if i in dead:continue
        dead.add(i);arms=tuple(l for _,l in w[i:i+R]);K=[k for k,_ in w[i:i+R]];nx=[]
        if n-i<=Fm:
            for rec in F.get(arms,[]):
                if fits(rec,K):return pl+[(rec,i,n-i)]
        for r in range(1,min(R,n-i)+1):
            for rec in T.get(arms[:r],[]):
                if i+r not in dead and fits(rec,K[:r]):nx.append((i+r,pl+[(rec,i,r)]));break
        st+=nx[::-1]
    return None
def build(T,F,w):
    pl=plan(T,F,w)
    if pl is None:return None
    left=[];right=[];near=True                         # near: the next first node goes to the left part
    for j,(rec,i,r) in enumerate(pl):
        lock=rec[4] is not None;L=realise(rec,[k for k,_ in w[i:i+r]],r,lock)
        N=[(q[0],q[1]+i,q[2]) for q in L.N];far=L.far if lock else None
        lx=next(p for p,q in enumerate(L.N) if q[:2]==('x',r))
        if not near:
            N=N[::-1]
            if lock:far=len(N)-far;lx=len(N)-1-lx
        if lock:left+=N[:far];right=N[far:]+right;near=lx>=far   # last node on the right: next first node on the left
        else:left+=N
    return left+right
def test(w,lab):
    """the bare tree against the labelling; nothing about rings here"""
    from collections import Counter
    n=sum(1+k+(1+l if l>=0 else 0) for k,l in w)
    if len(lab)!=n:return False
    cnt=Counter((q[0],q[1]) for q in lab);P={}
    for i,q in enumerate(lab):P.setdefault((q[0],q[1]),[]).append(i)
    D=[]
    for i,(k,l) in enumerate(w,1):
        if cnt['x',i]!=1 or cnt['k',i]!=k or cnt['l',i]!=max(l,0) or cnt['y',i]!=(l>=0):return False
        x=P['x',i][0]
        if i>1:D.append(abs(x-P['x',i-1][0]))
        D+=[abs(x-z) for z in P.get(('k',i),[])]
        if l>=0:y=P['y',i][0];D.append(abs(x-y));D+=[abs(y-z) for z in P.get(('l',i),[])]
    return sorted(D)==list(range(1,n))
if __name__=='__main__':
    T,F=load(sys.argv[1],sys.argv[2].split(','));N=int(sys.argv[3]);random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 1);al=sorted({a for p in T for a in p});import time
    t0=time.time();bad=no=0;big=0;ex=[]
    for z in range(N):
        n=random.choice([50,200,1000]);w=[];s=0;mode=random.randrange(4)
        while s<n:
            l=random.choice(al);k={0:random.randrange(4),1:0 if random.random()<.8 else random.randrange(n//4+1),2:random.choice([0,0,1,2,n//8]),3:int(random.expovariate(1/6))}[mode];w.append((k,l));s+=2+k+l
        lab=build(T,F,w)
        if lab is None:no+=1;ex.append(w);continue
        if not test(w,lab):bad+=1
        big=max(big,len(lab))
    print(f'trees {N}, no plan {no}, wrong {bad}, largest {big} nodes, {time.time()-t0:.0f} s');[print(' no plan for',str(w)[:300]) for w in ex[:4]]

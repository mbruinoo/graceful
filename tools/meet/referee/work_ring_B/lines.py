"""Referee B's checker, written from the definitions only (shares no code with src/escape).
A line = dict node->slot plus a list of brackets (pairs of nodes).  Tests used, each on whole lines:
 graceful(L,E)  : slots are 0..n-1, bracket lengths are 1..n-1, brackets form a tree
 leaf step      : new tree = old tree + leaf y at the old tip; deleting y and closing its slot gives the old line exactly;
                  AND the sorted-gap rule T2 is tested separately (brackets over the gap = the k longest, w at distance n-k)
 3-step         : same tree, same node names, at most 3 brackets change place, v does not move
 core           : last m nodes of the leg on m neighbouring slots, joined by length m, every other bracket passes over all
usage: lines.py cert | base | hosts SEED N | cat SEED N | nontree SEED N | hostfile FILE"""
import sys,random,glob,os
ESC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../src/escape')
def cert(t):
    out=[]
    for l in open(f'{ESC}/cert/t{t}.txt').read().split('\n')[1:]:
        if l.strip(): f=l.split();out.append((f[0],[int(x) for x in f[1:]]))
    return out
def tree(n,E):
    p=list(range(n)) if False else {}
    def f(x):
        while p.get(x,x)!=x:x=p[x]
        return x
    for a,b in E:
        a,b=f(a),f(b)
        if a==b:return False
        p[a]=b
    return True
def graceful(L,E,needtree=True):
    n=len(L);return set(L.values())==set(range(n)) and len(E)==n-1 and {abs(L[a]-L[b]) for a,b in E}==set(range(1,n)) and (not needtree or tree(n,E))
def over(L,e,s): # bracket e passes strictly over slot s
    a,b=L[e[0]],L[e[1]];return min(a,b)<s<max(a,b)
def leafstep(L0,E0,L1,E1,y,w):
    assert set(E1)-set(E0)=={(w,y)} and set(E0)<=set(E1)
    s=L1[y];assert L0=={x:(z-1 if z>s else z) for x,z in L1.items() if x!=y}
    n=len(L0);ov={abs(L0[a]-L0[b]) for a,b in E0 if min(L0[a],L0[b])<s<=max(L0[a],L0[b])};k=len(ov)   # gap s = between slots s-1 and s
    assert ov==set(range(n-k,n));assert abs(L1[y]-L1[w])==n-k   # k longest pass over; new bracket has length n-k
def jstep(L0,L1,E,v):
    assert L0.keys()==L1.keys() and L0[v]==L1[v]
    P=lambda L:{abs(L[a]-L[b]):min(L[a],L[b]) for a,b in E};p,q=P(L0),P(L1);return sum(p[l]!=q[l] for l in p)
def iscore(L,E,leg,w,m,t):
    C=leg[-m:];S=sorted(L[x] for x in C);par=leg[-m-1] if len(leg)>m else w
    assert S==list(range(S[0],S[0]+m));assert abs(L[par]-L[C[0]])==m
    inn=set(C)
    for a,b in E:
        if a in inn and b in inn or (a,b)==(par,C[0]):continue
        assert a not in inn and b not in inn and min(L[a],L[b])<S[0] and max(L[a],L[b])>S[-1]
    d=S[0]-1-L[par] if L[par]<S[0] else L[par]-S[-1]-1;assert d==t
def ring(t,H): # from the text of Lemma 2
    m=len(H);M=m+2*t;r=[]
    for i in range(t):r+=[t-i,M-t+1+i]
    r.append(0);return r+[M-t-z for z in H]
def grow(RL,RE,gap,w,v,size,needtree=True):
    """RL: slot of each node of R, throat between slots gap-1 and gap.  leg on w. returns (#lines,#3-steps,max j,turns)"""
    s=RL[w];t=gap-1-s if s<gap else s-gap;T=cert(t);X=T[0][1];r=len(RL);prev=None;turn=0;cnt=js=0;mj=0
    while True:
        for i,(o,c) in enumerate(T):
            if turn and i==0:continue
            for _ in range(turn):c=ring(t,c)
            m=len(c);L={x:(z if z<gap else z+m) for x,z in RL.items()};leg=[('leg',k) for k in range(1,m+1)]
            for x,z in zip(leg,c):L[x]=(gap+m-1-z) if s<gap else gap+z   # numbered towards w
            E=list(RE)+[(w,leg[0])]+list(zip(leg,leg[1:]))
            assert graceful(L,E,needtree),(turn,i);assert L[v]==RL[v]
            iscore(L,E,leg,w,m,t);cnt+=1
            for q in range(1,turn+1):iscore(L,E,leg,w,m-q*(2*t+1),t)      # X-stage sits inside q rings, each a core of depth t
            if prev:
                if o=='i':leafstep(*prev,L,E,leg[-1],leg[-2])
                else:j=jstep(prev[0],L,E,v);assert 1<=j<=3;mj=max(mj,j);js+=1
            prev=(L,E)
            if len(L)>=size:return cnt,js,mj,turn
        if turn==0:assert T[-1][1]==ring(t,X),'end is not ring+X'
        turn+=1
def rnd_throat(rd,r,p,istree=True):
    while True:
        E=[]
        for l in range(r-1,0,-1):
            o=[i for i in range(max(0,p-l),min(p,r-l)) if not istree or tree(r,E+[(i,i+l)])]
            if not o:break
            i=rd.choice(o);E.append((i,i+l))
        else:return E
def cat_throat(rd,r):
    # caterpillar by repeated throat inserts (README 29): new leaf put into the throat at a node beside it
    L=[0,1];E=[(0,1)];g=1   # L unused; edges by slots, throat gap g
    for n in range(2,r):
        left=rd.random()<rd.choice([.15,.5,.85]);w=g-1 if left else g   # new slot g
        E=[(a+(a>=g),b+(b>=g)) for a,b in E]
        if left:E.append((g-1,g));           # leaf on the left node stands at g, throat between g-1 and g
        else:E.append((g,g+1));g+=1
    return E,g
def deg(E):
    d={}
    for e in E:
        for x in e:d[x]=d.get(x,0)+1
    return d
def caterpillar(E):
    d=deg(E);I=[e for e in E if d[e[0]]>1 and d[e[1]]>1];return max(deg(I).values(),default=0)<=2
if __name__=='__main__':
    c=sys.argv[1]
    if c=='cert':
        for t in range(1,9):
            T=cert(t);X=T[0][1];assert T[-1][1]==ring(t,X);n3=nl=0;mj=0
            for k,(o,w) in enumerate(T):
                m=len(w);assert w[0]==t and sorted(w)==list(range(m)) and sorted(abs(a-b) for a,b in zip(w,w[1:]))==list(range(1,m))
                if o=='i':x=T[k-1][1];g=w[-1];assert g>t and [z-(z>g) for z in w[:-1]]==x;nl+=1
                if o=='3':
                    P=lambda w:{abs(a-b):min(a,b) for a,b in zip(w,w[1:])};p,q=P(T[k-1][1]),P(w);j=sum(p[l]!=q[l] for l in p);assert 1<=j<=3;mj=max(mj,j);n3+=1
            print(f't={t}: core {len(X)}, leaves {nl} (2t+1={2*t+1}), 3-steps {n3}, most brackets in one step {mj}: ok')
    elif c=='base':
        for b in range(2,18):
            L0=None;n3=0;rows=open(f'{ESC}/base/b{b}.txt').read().split('\n')[1:]
            for row in rows:
                if not row.strip():continue
                o,*legs=row.split('|');o=o.strip();legs=[[int(x) for x in l.split()] for l in legs];L={'v':0};E=[]
                # node names: match legs by content between steps
                n=1+sum(map(len,legs))
                def build(legs):
                    L={'v':0};E=[]
                    for k,l in enumerate(legs):
                        q='v'
                        for i,z in enumerate(l):L[k,i]=z;E.append((q,(k,i)));q=(k,i)
                    return L,E
                import itertools
                if L0 is None:assert n==2;cur=build([l for l in legs if l]+[[]]*(2-len([l for l in legs if l])))
                else:
                    legs=[l for l in legs if l];legs+= [[]]*(2-len(legs));ok=False
                    for pm in itertools.permutations(legs):
                        L,E=build(pm)
                        try:
                            if o=='i':
                                y=[x for x in L if x not in L0[0]];assert len(y)==1;w=[a for a,b_ in E if b_==y[0]][0];leafstep(L0[0],L0[1],L,E,y[0],w)
                            else:assert set(E)==set(L0[1]) and 1<=jstep(L0[0],L,E,'v')<=3
                            ok=True;cur=(L,E);break
                        except AssertionError:pass
                    assert ok,(b,row);n3+=o=='3'
                assert graceful(*cur);L0=cur
            fin=[[L0[0][x] for x in sorted((q for q in L0[0] if q!='v' and q[0]==k),key=lambda q:q[1])] for k in (0,1)]
            t=b//2;N=len(L0[0])-1;zz=[];lo,hi=1,N
            for i in range(b):
                if i%2==0:zz.append(hi);hi-=1
                else:zz.append(lo);lo+=1
            rest=[f for f in fin if f!=zz];assert len(rest)==1,(b,fin);co=[hi-z for z in rest[0]];S=[c for _,c in cert(t)];hit=co in S
            u=0;X=S[:]
            while not hit and u<4:X=[ring(t,c) for c in X];u+=1;hit=co in X
            assert hit;print(f'b={b}: tower from the edge to legs {len(co)},{b}; 3-steps {n3}; last line in turn {u} of t={t}: ok')
    elif c in('hosts','cat','nontree'):
        rd=random.Random(int(sys.argv[2]));N=int(sys.argv[3]);tot=0;ds={};nc=0;md=0;done=0;mr=0
        while done<N:
            r=rd.randint(4,45) if c!='hosts' else rd.randint(5,24)
            if c=='cat':E,g=cat_throat(rd,r)
            else:g=rd.randint(1,r-1);E=rnd_throat(rd,r,g,c=='hosts')
            assert {b-a for a,b in E}==set(range(1,r)) and all(a<g<=b for a,b in E)
            cand=[w for w in range(r) if 1<=(g-1-w if w<g else w-g)<=8]
            if not cand:continue
            w=rd.choice(cand);t=g-1-w if w<g else w-g;done+=1;ds[t]=ds.get(t,0)+1;mr=max(mr,r)
            if c!='nontree':nc+=not caterpillar(E);md=max(md,max(deg(E).values()))
            k,js,mj,tu=grow({s:s for s in range(r)},E,g,w,0,rd.choice([90,120,160]),c!='nontree');tot+=k
        print(f'{c}: {done} hosts to {mr} nodes, not caterpillars {nc}, largest degree {md}, depths {dict(sorted(ds.items()))}, {tot} lines, 0 wrong')

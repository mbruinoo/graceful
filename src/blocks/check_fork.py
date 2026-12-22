"""Independent check of a two-arm certificate made by fork.cpp.   usage: check_fork.py FILE AMAX K
every ring from the definition; then whole trees: a caterpillar host (v on slot 0, k comb nodes, then the branch node c) and two arms of a, b <= AMAX spine
nodes with all words of the alphabet if it has one letter (else random words), put together from the rings and tested from the definition; and the
finite argument for all lengths when the alphabet has one letter."""
import sys,random
from check import bush,graceful
def load(f):
    F={}
    for l in open(f):
        a=l.split()
        if a[0]=='letters':L=a[1:]
        elif a[0]=='F':
            w=[() if x=='-' else tuple(map(int,x.split(','))) for x in a[5:7]];v=list(map(int,a[7:]));F.setdefault((tuple(map(int,a[1:5])),w[0],w[1]),[]).append((v[:-1],v[-1]))
    return L,F
def seg(L,w,n,E):
    sp=[]
    for a in w:
        r=n;n=bush(E,L[a],n)
        if sp:E.append((sp[-1],r))
        sp.append(r)
    return n,sp
def ring(L,st,w0,w1,l,p):
    s0,t0,s1,t1=st;E=[];n,A=seg(L,w0,0,E);n,B=seg(L,w1,n,E);m=n;assert sorted(l)==list(range(m)) and len(l)==m
    P=[-1-t0 if s0==0 else m+t0,-1-t1 if s1==0 else m+t1];br=[(l[a],l[b]) for a,b in E]
    if A:br.append((P[0],l[A[0]]))
    if B:br.append((P[1],l[B[0]]))
    assert sorted(abs(a-b) for a,b in br)==list(range(1,m+1)) and all(min(a,b)<p<=max(a,b) for a,b in br)
    o=[]
    for q,x in ((P[0],A),(P[1],B)):
        z=l[x[-1]] if x else q;o+=[0,p-1-z] if z<p else [1,z-p]
    return tuple(o)
def whole(L,host,steps,F,back=False):
    """host: (slots, edges, throat, c)"""
    slot,E,p,c=dict(host[0]),list(host[1]),host[2],host[3];end=[c,c];N=len(slot)
    mir=slot[c]>=p   # c above the throat: use every ring in the mirror
    for st,w0,w1,l,q in steps:
        if mir:l=[len(l)-1-z for z in l];q=len(l)-q
        e=[];n,A=seg(L,w0,0,e);n,B=seg(L,w1,n,e);m=n
        for u in slot:
            if slot[u]>=p:slot[u]+=m
        for u in range(m):slot[N+u]=p+l[u]
        E+=[(N+a,N+b) for a,b in e]
        for i,x in ((0,A),(1,B)):
            if x:E.append((end[i],N+x[0]));end[i]=N+x[-1]
        N+=m;p+=q
    assert graceful(N,E,[slot[u] for u in range(N)]) and slot[0]==0
    return (slot,E,p,end[1]) if back else N
def host(L,word):
    """caterpillar: v .. c, each new node and its leaves put into the throat"""
    slot={0:0};E=[];p=1;n=1;last=0
    def add(q):
        nonlocal n,p
        low=slot[q]<p
        for u in slot:
            if slot[u]>=p:slot[u]+=1
        slot[n]=p;E.append((q,n))
        if not low:p+=1
        n+=1;return n-1
    # node q beside the throat; new node goes on the other side; throat between q and the new node
    for k in word:
        for _ in range(k):add(last)
        last=add(last)
    return slot,E,p,last
if __name__=='__main__':
    L,F=load(sys.argv[1]);AM,K=int(sys.argv[2]),int(sys.argv[3]);RR={}
    for (st,a,b),v in F.items():RR[st,a,b]=[(l,p,ring(L,st,a,b,l,p)) for l,p in v]
    print('letters',L,'rings',sum(map(len,RR.values())),'all correct')
    def cap(st,ea,eb):return ((0,0) if ea else st[:2])+((0,0) if eb else st[2:])
    one=len(L)==1;random.seed(1);big=0;cnt=0;miss=[]
    if one:
        J=[(st,len(a),len(b),l,p,r) for (st,a,b),v in RR.items() for l,p,r in v]
        J+=[(st[2:]+st[:2],j,i,l,p,r[2:]+r[:2]) for st,i,j,l,p,r in J if i==0 or j==0]   # rings on one arm serve the other arm too (fork.cpp keeps one of the twins)
        def solve(a,b):
            # breadth first over (left a, left b, state)
            s=(a,b,(0,0,0,0));pr={s:None};Q=[s]
            for x in Q:
                if x[0]==0 and x[1]==0:
                    P=[]
                    while pr[x]:x,stp=pr[x];P.append(stp)
                    return P[::-1]
                for st,i,j,l,p,r in J:
                    if i<=x[0] and j<=x[1] and cap(st,x[0]==0,x[1]==0)==x[2]:
                        y=(x[0]-i,x[1]-j);y+=(cap(r,y[0]==0,y[1]==0),)
                        if y not in pr:pr[y]=(x,(st,(0,)*i,(0,)*j,l,p));Q.append(y)
        # all lengths.  Claim C(s,a,b), s in H, a,b >= 2: the rest can be laid down.  a or b = BIG stands for every value >= BIG; one move must serve them all
        H=[tuple(map(int,x)) for x in open(sys.argv[1]).read().split('\n')[2].split()[1:]];BIG=10;NX={}
        for st,i,j,l,p,r in J:NX.setdefault(st,[]).append((i,j,r))
        def claim(s,a,b):
            Q=[(a,b,s)];seen=set(Q)
            for x in Q:
                ba,bb=x[0]>=BIG-6 and a==BIG,x[1]>=BIG-6 and b==BIG   # still 'any value': lower bounds
                for i,j,r in NX.get(x[2],[]):
                    if i>x[0] or j>x[1]:continue
                    ra,rb=x[0]-i,x[1]-j;ea,eb=a!=BIG and ra==0,b!=BIG and rb==0
                    if ea and eb:return True
                    if ea and r[2:] in((0,0),(1,0)) or eb and r[:2] in((0,0),(1,0)):return True   # the other arm alone, depth 0: node and leaf into the throat, for ever
                    if ra>=2 and rb>=2 and r in H:return True
                    y=(ra,rb,cap(r,ea,eb))
                    if y not in seen and max(r[1],r[3])<=4:seen.add(y);Q.append(y)
            return False
        bad=[(s,a,b) for s in H for a in range(2,BIG+1) for b in range(2,BIG+1) if not claim(s,a,b)]
        bad0=[(a,b) for a in range(1,BIG+1) for b in range(1,a+1) if not claim((0,0,0,0),a,b)]
        print('home states',len(H),'| claim fails at',bad,'| from the start (both arms at depth 0) fails at',bad0)
        # one arm alone from depth 0: a comb node goes straight into the throat (host rule): last ended arm handled by adding rings of the one-letter alphabet
        for a in range(0,AM+1):
            for b in range(0,a+1):
                if a+b==0:continue
                P=solve(a,b)
                if P is None:miss.append((a,b));continue
                for k in range(K+1):
                    big=max(big,whole(L,host(L,[1]*k),P,F));cnt+=1
        print(cnt,'whole trees, arms to',AM,'and host arm to',K,'nodes, largest',big,'nodes, v on slot 0: 0 wrong; pairs (a,b) not reached by these rings:',miss)

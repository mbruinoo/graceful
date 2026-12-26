"""Referee A: test every row from the definition, then find all words no chain of rows serves.
python3 closure.py rows... ; rows: word kind a b 1 labels. Rows with result -1 are ignored."""
import sys
from collections import defaultdict,deque
def tree(w,lc,rc):
    E=[];n=len(w)
    for i in range(1,len(w)):E.append((i-1,i))
    for i,c in enumerate(w):
        if c=='L':E.append((i,n));n+=1
        elif c=='P':E+=[(i,n),(n,n+1)];n+=2
        elif c=='C':E+=[(i,n),(n,n+1),(n,n+2)];n+=3
    if lc:E.append((0,n));n+=1
    if rc:E.append((len(w)-1,n));n+=1
    return n,E
def colour(n,E):
    g=[[] for _ in range(n)]
    for a,b in E:g[a].append(b);g[b].append(a)
    s=[None]*n;s[0]=0;q=[0]
    for v in q:
        for u in g[v]:
            if s[u] is None:s[u]=1-s[v];q.append(u)
    assert None not in s and len(E)==n-1
    return s
def test(w,k,a,b,f):
    n,E=tree(w,k in'SW',k in'FW');s=colour(n,E);c=[s.count(0),s.count(1)]
    # my solver adds nodes spine first, then branches in order, then caps: same numbering
    assert len(f)==n and sorted(f[v] for v in range(n) if s[v]==0)==list(range(c[0])) and sorted(f[v] for v in range(n) if s[v]==1)==list(range(c[1]))
    assert sorted(f[x]+f[y] for x,y in E)==list(range(n-1))
    if k in'EF':assert f[0]==a
    t=len(w)-1
    if k in'ES':assert f[t]==c[s[t]]-1-b
def load(files):
    E=defaultdict(dict);S=defaultdict(dict);F=defaultdict(dict);W={};bad=n=0
    for fn in files:
        for l in open(fn):
            x=l.split()
            if x[4]!='1':continue
            f=list(map(int,x[5:]));a=None if x[2]=='-' else int(x[2]);b=None if x[3]=='-' else int(x[3])
            test(x[0],x[1],a,b,f);n+=1
            {'E':E[x[0]],'S':S[x[0]],'F':F[x[0]]}[x[1]].__setitem__((a,b),f) if x[1]!='W' else W.__setitem__(x[0],f)
    print('rows tested from the definition, none wrong:',n)
    return E,S,F,W
def automaton(E,S,F,W,alphabet,M):
    Em={w:[sum(1<<b for (a,b) in r if a==p) for p in range(4)] for w,r in E.items()}
    Sm={w:sum(1<<b for (_,b) in r) for w,r in S.items()}
    Fm={w:sum(1<<a for (a,_) in r) for w,r in F.items()}
    # state: (last M-1 letters, port sets at the last M prefixes; None before the start is encoded -1)
    init=('',(-1,));idx={init:0};order=[init];succ=[];rej=[]
    for (h,ps) in order:
        nx=[]
        for c in alphabet:
            u=h+c;p=0;ok=False
            for l in range(1,min(M,len(ps))+1):
                w=u[len(u)-l:];q=ps[-l]
                if q==-1:                      # block begins at the left cap
                    p|=Sm.get(w,0);ok|=w in W
                elif q:
                    ok|=bool(Fm.get(w,0)&q)
                    if w in Em:
                        for a in range(4):
                            if q>>a&1:p|=Em[w][a]
            ok|=p&1                             # exit at port 0: the right cap takes the new largest label
            st=(u[-(M-1):],(ps+(p,))[-M:])
            k=(st,bool(ok))
            if st not in idx:idx[st]=len(order);order.append(st)
            nx.append((idx[st],bool(ok)))
        succ.append(nx)
    return order,succ
def rejected(order,succ,alphabet,cap=100000):
    """words rejected; edges carry acceptance. finite part listed; returns (list, cyclic?)"""
    n=len(order);pred=[[] for _ in range(n)];good=[False]*n;q=deque()
    for i,nx in enumerate(succ):
        for j,ok in nx:
            pred[j].append(i)
            if not ok and not good[i]:good[i]=True;q.append(i)
    while q:
        j=q.popleft()
        for i in pred[j]:
            if not good[i]:good[i]=True;q.append(i)
    # cycle test on 'good' states (all are reachable from the start)
    live=[i for i in range(n) if good[i]];deg={i:len({j for j,_ in succ[i] if good[j]}) for i in live}
    q=[i for i in live if deg[i]==0];gone=set(q)
    P=defaultdict(set)
    for i in live:
        for j,_ in succ[i]:
            if good[j]:P[j].add(i)
    for j in q:
        for i in P[j]:
            deg[i]-=1
            if deg[i]==0 and i not in gone:gone.add(i);q.append(i)
    cyc=[i for i in live if i not in gone]
    return live,cyc,good
def words(succ,good,alphabet,maxlen):
    out=[];lev=[(0,'')]
    for _ in range(maxlen):
        nl=[]
        for i,w in lev:
            for c,(j,ok) in zip(alphabet,succ[i]):
                if not ok:out.append(w+c)
                if good[j]:nl.append((j,w+c))
        lev=nl
        if not lev:break
    return out,lev
if __name__=='__main__':
    E,S,F,W=load(sys.argv[2:]);al=sys.argv[1];M=max(len(w) for w in E if set(w)<=set(al))
    if al!='0P':M=6
    o,s=automaton(E,S,F,W,al,M);live,cyc,good=rejected(o,s,al)
    print('blocks up to',M,'states',len(o),'live',len(live),'in or before cycles',len(cyc))
    Z=set(cyc)
    print('letters seen on moves from a cyclic state into a cyclic state:',sorted({c for i in cyc for c,(j,_) in zip(al,s[i]) if j in Z}))
    out,lev=words(s,good,al,24);print('rejected words up to 24 letters:',len(out),'open paths',len(lev),[w for _,w in lev][:5])
    x=[w for w in out if set(w)-set('0P')];print('with L or C:',len(x));print(' '.join(x));y=[w for w in out if not set(w)-set('0P')];print('0P only',len(y),' '.join(y[:60]))

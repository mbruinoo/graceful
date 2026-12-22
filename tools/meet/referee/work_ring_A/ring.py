"""Referee ring_A: own checker, from the definitions only. No import from src/escape; only its data files are read.
A LINE is: parent map of a tree with named nodes + slot of every node. good(): slots 0..n-1 once each, lengths 1..n-1 once each,
v on slot 0. A step is accepted only as LEAF (one new leaf; close its slot -> exactly the old line) or MOVE (same parent map, 1..3 lengths change place).
  ring.py cert | base | legs SIZE | trees COUNT SIZE SEED | starts SIZE | pics | mutate"""
import sys, random
from pathlib import Path
ES=Path(__file__).resolve().parents[4]/'src'/'escape'

class Line:
    def __init__(s,par,slot): s.par=par; s.slot=slot
    def brackets(s):
        d={}
        for x,p in s.par.items():
            if p is None: continue
            a,b=s.slot[x],s.slot[p]; l=abs(a-b)
            if l in d: raise AssertionError('length twice')
            d[l]=min(a,b)
        return d
    def good(s,root=True):
        n=len(s.par)
        assert set(s.par)==set(s.slot) and set(s.slot.values())==set(range(n)),'slots'
        if root:
            assert s.slot['v']==0 and s.par['v'] is None,'v'
            seen={'v'}                          # really a tree: every node leads back to v
            for x in s.par:
                st=[]
                while x not in seen: st.append(x); x=s.par[x]; assert len(st)<=n
                seen.update(st)
        d=s.brackets(); assert set(d)==set(range(1,n)),'lengths'
        return d
def step(A,B,root=True):
    """kind of the step A -> B, or AssertionError"""
    da=A.good(root); db=B.good(root)
    if len(A.par)==len(B.par):
        assert A.par==B.par,'tree changed'
        c=sum(da[l]!=db[l] for l in da); assert 1<=c<=3,f'{c} brackets moved'
        return 'move',c
    new=set(B.par)-set(A.par); assert len(new)==1; y=new.pop()
    assert y not in B.par.values() and {x:p for x,p in B.par.items() if x!=y}==A.par
    h=B.slot[y]; assert {x:z-(z>h) for x,z in B.slot.items() if x!=y}==A.slot,'old nodes moved'
    return 'leaf',h

def read_cert(t):
    L=(ES/f'cert/t{t}.txt').read_text().strip().split('\n')[1:]
    return [(l.split()[0],[int(z) for z in l.split()[1:]]) for l in L]

def core_line(w):
    """a core by itself: path c1..cm on 0..m-1"""
    return Line({('c',i):(('c',i-1) if i>1 else None) for i in range(1,len(w)+1)},{('c',i):z for i,z in enumerate(w,1)})

def find_core(L,leg,m):
    """Read a core off the line, by definition: last m nodes of the list leg fill m neighbouring slots, joined to the rest by length m,
    every other bracket passes over all of them. Returns (coordinates counted towards the node it hangs on, depth, lowest slot, direction)"""
    K=leg[-m:]; I=set(K); z=[L.slot[x] for x in K]; lo,hi=min(z),max(z)
    assert hi-lo+1==m
    w=L.par[K[0]]; sw=L.slot[w]; assert abs(sw-L.slot[K[0]])==m
    for x,p in L.par.items():
        if p is None or x in I: continue
        a,b=sorted((L.slot[x],L.slot[p])); assert a<lo and b>hi,'a bracket does not pass over'
    if sw>hi: return [a-lo for a in z],sw-hi-1,lo,1
    return [hi-a for a in z],lo-sw-1,lo,-1

def play(L,leg,T,t,size,k0=0,m0=None,extra=None,stats=None):
    """Go on for ever by the certificate T, from its line k0. After every turn the core X is looked for again IN THE LINE (find_core),
    nothing is computed from a ring formula. Only nodes in the present core are ever moved, by the certificate."""
    m=m0 or len(T[k0][1]); co,d,lo,dr=find_core(L,leg,m); assert co==T[k0][1] and d==t,(co,T[k0][1],d)
    k=k0; X=T[0][1]
    while len(L.par)<size:
        if k==len(T)-1:
            co,d,lo,dr=find_core(L,leg,len(X)); assert co==X and d==t,'turn does not close'; k=0
            stats['turns']=stats.get('turns',0)+1; continue
        w=T[k+1][1]; m=len(T[k][1]); m2=len(w); par=dict(L.par); slot=dict(L.slot)
        if m2>m:
            y=('a',len(leg)+1); par[y]=leg[-1]; leg.append(y)
            for x in slot:
                if slot[x]>=lo+m: slot[x]+=m2-m
        base=lo if dr==1 else lo+m2-1
        for x,z in zip(leg[-m2:],w): slot[x]=base+dr*z
        N=Line(par,slot); kind,c=step(L,N); assert kind==('leaf' if T[k+1][0]=='i' else 'move')
        stats[kind]=stats.get(kind,0)+1; L=N; k+=1
        if extra and len(L.par)==extra:          # a leaf on v on the last slot
            par=dict(L.par);slot=dict(L.slot);par['z']='v';slot['z']=len(slot);N=Line(par,slot);assert step(L,N)[0]=='leaf';L=N;extra=None
    return L

def hang(par,slot,p,w,X,t):
    """R with throat between p-1 and p, core X put into the throat, hung on w"""
    m=len(X); L={x:s+(m if s>=p else 0) for x,s in slot.items()}; P=dict(par); leg=[]; q=w; left=slot[w]<p
    for i,z in enumerate(X,1):
        y=('a',i); P[y]=q; q=y; leg.append(y); L[y]=(p+m-1-z) if left else p+z
    return Line(P,L),leg
def zig(b,leaf):
    n=1+b+leaf; par={'v':None}; slot={'v':0}; hi=n-1; lo=1; q='v'
    if leaf: par['z']='v'; slot['z']=hi; hi-=1
    for i in range(1,b+1):
        y=('b',i); par[y]=q; q=y
        if i%2: slot[y]=hi; hi-=1
        else: slot[y]=lo; lo+=1
    return par,slot,lo           # throat before slot lo

def cert_check(T,t):
    n3=leaves=0; c0=len(T[0][1])
    for o,w in T:                                     # each line a core shape: graceful path on 0..m-1, first node on t
        core_line(w).good(False); assert w[0]==t<len(w)
    for (o,a),(p,b) in zip(T,T[1:]):
        k,c=step(core_line(a),core_line(b),False)
        if k=='leaf': assert p=='i' and c>t; leaves+=1
        else: assert p=='3'; n3+=1
    # last line: is X again inside, as a core, hung at depth t? (outer node 'w' added at t+M so the joining bracket is there too)
    w=T[-1][1]; M=len(w); L=core_line(w); L.par['w']=None; L.par['c',1]='w'; L.slot['w']=t+M
    co,d,lo,dr=find_core(L,[('c',i) for i in range(1,M+1)],c0); assert co==T[0][1] and d==t
    assert M==c0+2*t+1 and dr==-1
    return c0,leaves,n3

def read_base(b):
    out=[]
    for l in (ES/f'base/b{b}.txt').read_text().strip().split('\n')[1:]:
        out.append((l.split()[0],[[int(z) for z in p.split()] for p in l.split('|')[1:]]))
    return out
def spider(W,order):
    par={'v':None}; slot={'v':0}
    for j,w in zip(order,W):
        q='v'
        for i,z in enumerate(w,1): par[j,i]=q; q=(j,i); slot[q]=z
    return Line(par,slot)
def base_check(b):
    """every step for some naming of the (at most two) legs; returns the last line with legs named a (long) and b"""
    S=read_base(b); assert S[0][1]==[[1]]; cur=[spider(S[0][1],'a')]; cur[0].good(); n3=0
    for o,W in S[1:]:
        nxt=[]
        for od in (('a','b'),('b','a')):
            L=spider(W,od)
            for A in cur:
                try: k,c=step(A,L)
                except AssertionError: continue
                assert (k=='move')==(o=='3'); nxt.append(L); break
        assert nxt,(b,W); cur=nxt; n3+=o=='3'
    par,slot,_=zig(b,0); W=S[-1][1]; assert sorted(map(len,W))[0]==b or len(W[0])==b or len(W[1])==b
    j=[i for i in (0,1) if len(W[i])==b and [slot2 for slot2 in W[i]][:1]==[sum(map(len,W))]][0]
    return len(S),n3,W[1-j],W[j]
def base_line(b):
    n,n3,A,B=base_check(b); return spider([A,B],'ab')

if __name__=='__main__':
    c=sys.argv[1]
    if c=='cert':
        for t in range(1,9): print('t',t,'core, leaves, 3-steps:',cert_check(read_cert(t),t))
    if c=='base' or c=='legs':
        size=int(sys.argv[2]) if c=='legs' else 0
        for b in range(2,18):
            n,n3,A,B=base_check(b); t=b//2; T=read_cert(t); L=base_line(b); leg=[('a',i) for i in range(1,len(A)+1)]
            hit=[]
            for k,(o,w) in enumerate(T[:-1]):          # which line of the turn is it? (innermost: core sizes |X|..|X|+2t)
                try: co,d,_,_=find_core(L,leg,len(w))
                except AssertionError: continue
                if co==w and d==t: hit.append(k)
            assert hit
            r=[]
            if size:
                for extra in (None,len(L.par)+1,len(L.par)+37):
                    st={}; E=play(L,list(leg),T,t,size,k0=hit[0],extra=extra,stats=st); a=sum(x[0]=='a' for x in E.par); r.append((a,'+leaf' if 'z' in E.par else '',st))
            print(f'b {b}: tower {n} lines {n3} 3-steps, ends at legs {len(A)},{len(B)} = line {hit} of turn t={t}',*r)
    if c=='trees':
        N,size,seed=map(int,sys.argv[2:5]); rd=random.Random(seed); done=0; tot={}; D={}
        while done<N:
            r=rd.randint(4,40); p=rd.randint(1,r-1); comp=list(range(r)); adj={i:[] for i in range(r)}; ok=True
            for l in range(r-1,0,-1):
                o=[i for i in range(r-l) if i<p<=i+l and comp[i]!=comp[i+l]]
                if not o: ok=False;break
                i=rd.choice(o); x,y=comp[i],comp[i+l]; comp=[x if z==y else z for z in comp]; adj[i].append(i+l); adj[i+l].append(i)
            if not ok: continue
            par={'v':None};slot={'v':0};st=[(0,'v')]
            while st:
                i,q=st.pop()
                for j in adj[i]:
                    if j not in slot.values(): par['r',j]=q; slot['r',j]=j; st.append((j,('r',j)))
            Line(par,slot).good()
            w=rd.choice(list(slot)); s=slot[w]; t=p-1-s if s<p else s-p
            if t>8: continue
            T=read_cert(t) if t else [('s',[0]),('i',[0,1])]       # depth 0: one leaf, no 3-step, is a turn too
            L,leg=hang(par,slot,p,w,T[0][1],t); play(L,leg,T,t,size,stats=tot); done+=1; D[t]=D.get(t,0)+1
        print(done,'trees to',size,'nodes; depths',dict(sorted(D.items())),tot)
    if c=='starts':
        for l in (ES/'starts.txt').read_text().strip().split('\n'):
            W=[[int(z) for z in p.split()] for p in l.split(' : ')[1].split('|')]; L=spider(W,'sb'); L.good()
            E=[sorted((L.slot[x],L.slot[p])) for x,p in L.par.items() if p]; p=max(e[0] for e in E)+1; assert p<=min(e[1] for e in E)
            w=('s',len(W[0])); s=W[0][-1]; t=p-1-s if s<p else s-p; T=read_cert(t); st={}
            M,leg=hang(L.par,L.slot,p,w,T[0][1],t); play(M,leg,T,t,int(sys.argv[2]),stats=st); print(l.split(' : ')[0],'throat',p,'depth',t,st)
    if c=='pics':   # the two worked examples of section 2
        ex=['25413','254613','264513','425613','4275613','4265713','42865713','46278315','26478513']
        for tail,edges in (('y',[('x','y')]),('yzuw','vw vu xu xz xy'.split())):
            prev=None
            for e in ex:
                s='vx'+e+tail; par={'v':None}
                if tail=='y': par.update(y='v',x='y')
                else: par.update(w='v',u='v',x='u',z='x',y='x')
                for i in range(1,len(e)+1): par[str(i)]=str(i-1) if i>1 else 'v'
                L=Line(par,{c:i for i,c in enumerate(s)}); L.good()
                if prev: print(step(prev,L),end=' ')
                prev=L
            print()
    if c=='mutate':  # can the checker fail? swap two entries in one random line of each certificate; shift a hang point
        rd=random.Random(1); bad=0; tr=0
        for t in range(1,9):
            for _ in range(200):
                T=[(o,list(w)) for o,w in read_cert(t)]; k=rd.randrange(len(T)); w=T[k][1]; i,j=rd.sample(range(len(w)),2); w[i],w[j]=w[j],w[i]; tr+=1
                try: cert_check(T,t)
                except AssertionError: bad+=1
        print('damaged certificates rejected:',bad,'of',tr)
        rej=0
        for t in range(1,9):
            for wrong in range(1,9):
                if wrong==t: continue
                par,slot,p=zig(2*wrong,0)
                T=read_cert(t)
                try: L,leg=hang(par,slot,p,'v',T[0][1],t); play(L,leg,T,t,60,stats={})
                except AssertionError: rej+=1
        print('turn for depth t hung at another depth rejected:',rej,'of 56')

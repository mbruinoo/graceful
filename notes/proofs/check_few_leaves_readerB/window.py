"""Reader B, 1 Jan 2027: a whole window of Lemma 6 (few_leaves_B) with exact numbers.  Own program, no code of the page.
   python3 window.py SEED COUNT [t] [control]      control: 'skip' leaves one exchange out, 'zone' moves one zone edge by 1;
   'rows' stops after sections 2-4
Not as on the page: small g (greedy, same sign rule) instead of 5*4^s; a random allowed choice in each cell instead of the rule in Lemma 7."""
import sys, random, subprocess, os, tempfile
from collections import Counter, defaultdict
from math import ceil
HERE=os.path.dirname(os.path.abspath(__file__)); EXE=os.path.join(tempfile.gettempdir(),'exchange_readerB')
PHI=(7,8,3,1,4,6,0,5,2)
base=["738620514","862714053","746185023","748501623","783146052"]
PERM=[]
for b in base:
    p=tuple(map(int,b)); inv=tuple(p.index(i) for i in range(9))
    for q in (p,inv): PERM += [q, tuple(8-q[8-i] for i in range(9))]
PERM=[PHI]+PERM
BYPAIR={}
for p in PERM:
    assert sorted(i+p[i] for i in range(9))==list(range(4,13))
    for i in range(9): BYPAIR.setdefault((i,p[i]),p)
assert len(BYPAIR)==61 and PHI==tuple(map(int,base[4]))
INV={p:tuple(p.index(i) for i in range(9)) for p in PERM}
CH='abcdefghijklmnopqrstuvwxyz{'
class Num:
    def __init__(s,t): s.t=t; s.w=3**(3*t+2); s.q=(s.w-1)//2; s.top=27**t
    def dig(s,x):
        assert 0<=x<s.w; d=[]
        for _ in range(s.t): x,r=divmod(x,27); d.append(r)
        d.append(x); return d
    def val(s,d):
        x=0
        for c in reversed(d): x=x*27+c          # the top digit comes first, then the cells
        return x
    def mark(s,d): return bytes(c//9 for c in d[:-1])
    def st(s,x): d=s.dig(x); return ''.join(CH[c] for c in d[:-1])+str(d[-1])
    def un(s,z): return s.val([ord(c)-97 for c in z[:-1]]+[int(z[-1])])
    def down(s,x,rule,ladder=False):            # theta(x) in the rule (list of permutations, or None for the default)
        d=s.dig(x); o=[]
        for i,c in enumerate(d[:-1]): o.append((rule[i] if rule else PHI)[c%9]+9*((c//9+1)%3))
        o.append(8-d[-1] if ladder else (rule[-1] if rule else PHI)[d[-1]]); return s.val(o)
    def up(s,y,rule,ladder=False):
        d=s.dig(y); o=[]
        for i,c in enumerate(d[:-1]): o.append(INV[rule[i] if rule else PHI][c%9]+9*((c//9-1)%3))
        o.append(8-d[-1] if ladder else INV[rule[-1] if rule else PHI][d[-1]]); return s.val(o)
    def rule_of(s,x,y):                         # checks that (x,y) is a base edge and gives a rule containing it
        a,b=s.dig(x),s.dig(y); r=[]
        for c,e in zip(a[:-1],b[:-1]):
            assert (c//9+1)%3==e//9,'mark'; r.append(PHI if PHI[c%9]==e%9 else BYPAIR[c%9,e%9])
        r.append(PHI if PHI[a[-1]]==b[-1] else BYPAIR[a[-1],b[-1]]); return r

def draw(rng):
    """clusters with sum(out)=2k-1, out>=1; adj inside clusters, ext, side, big"""
    while True:
        k=rng.randint(1,3); N=[]; cl=[]
        for c in range(k):
            n=rng.choice([1,2,3,4,5,6,7]); ids=list(range(len(N),len(N)+n)); 
            star=rng.random()<.5; s0=rng.randint(0,1)
            for j,v in enumerate(ids):
                p=None if j==0 else (ids[0] if star else rng.choice(ids[:j]))
                N.append(dict(adj=[],ext=0,c=c,side=s0 if p is None else 1-N[p]['side']))
                if p is not None: N[v]['adj'].append(p); N[p]['adj'].append(v)
            cl.append(ids); N[rng.choice(ids)]['ext']+=1
        for _ in range(k-1): N[rng.randrange(len(N))]['ext']+=1
        for v in N: v['e']=len(v['adj'])+v['ext']-2; v['big']=rng.random()<.7
        if any(v['e']<-1 for v in N): continue
        assert sum(v['e'] for v in N)==-1
        if all(v['e']==0 or len(v['adj'])+v['ext']==1 for v in N): continue      # excluded: all clusters are paths, see section 6.3
        return N,cl

def rows(N,cl,rng):
    """Lemma 1, as on the page"""
    out=[sum(N[v]['ext'] for v in D) for D in cl]; E=[o-2 for o in out]; star=E.index(-1)
    f=[0]*len(N)
    def hang(path,D):
        seen=set(path); st=list(path)
        while st:
            v=st.pop()
            for u in N[v]['adj']:
                if u not in seen: seen.add(u); f[u]=f[v]-1; st.append(u)
        assert seen==set(D)
    def path(a,b):
        par={a:None}; st=[a]
        while st:
            v=st.pop()
            for u in N[v]['adj']:
                if u not in par: par[u]=v; st.append(u)
        p=[b]
        while p[-1]!=a: p.append(par[p[-1]])
        return p[::-1]
    r=[0]*len(cl)
    if max(E)>0:
        a=sum(v['e']*v['side'] for v in N)%2
        for i,D in enumerate(cl):
            for v in D: f[v]=N[v]['side']
        S=sum(N[v]['e']*f[v] for v in range(len(N)))
        for i in range(len(cl)):
            if i!=star: r[i]=rng.choice([1,2,3]); r[i]+=(r[i]-a)%2
        j=E.index(max(E))
        while S+sum(E[i]*r[i] for i in range(len(cl)) if i!=star)<1: r[j]+=2
        r[star]=S+sum(E[i]*r[i] for i in range(len(cl)) if i!=star)
    else:
        off=0
        for i,D in enumerate(cl):
            if i==star: continue
            p=[v for v in D for _ in range(N[v]['ext'])]; P=path(p[0],p[1])
            for j,v in enumerate(P): f[v]=j%2
            hang(P,D); off+=len(D)-len(P)
        D=cl[star]; p=next(v for v in D if N[v]['ext']); b=[v for v in D if N[v]['e']>0]
        P=path(rng.choice(b) if b else next(v for v in D if N[v]['e']==-1),p)
        for j,v in enumerate(P): f[v]=j
        hang(P,D); off+=len(D)-len(P); r[star]=off
        a=(f[D[0]]+off+N[D[0]]['side'])%2
        for i,D in enumerate(cl):
            if i!=star:
                r[i]=1-min(f[v] for v in D)
                if (f[D[0]]+r[i]+N[D[0]]['side']+a)%2: r[i]+=1
    for i,D in enumerate(cl):
        for v in D: N[v]['row']=f[v]+r[i]
    assert min(v['row'] for v in N)>=1 and sum(v['e']*v['row'] for v in N)==0
    assert all((v['row']+v['side']-N[0]['row']-N[0]['side'])%2==0 for v in N)
    assert all(abs(v['row']-N[u]['row'])==1 for v in N for u in v['adj'])

def run(seed,t,control=None):
    rng=random.Random(seed); K=Num(t); w,q=K.w,K.q; W_=lambda a:int(a*10**6)*w//10**6
    while True:
        N,cl=draw(rng); rows(N,cl,rng)
        if max(v['row'] for v in N)<=12: break
    M=max(v['row'] for v in N)+3; at=defaultdict(list)
    for i,v in enumerate(N): at[v['row']].append(i)
    # Lemma 5: g
    first={}
    for i in at:
        b=[v for v in at[i] if N[v]['big']]
        if b: first[i]=rng.choice(b); N[first[i]]['g']=0
    edges=[(u,v) for u in range(len(N)) for v in N[u]['adj'] if N[v]['row']==N[u]['row']+1]
    order=[v for v in range(len(N)) if 'g' not in N[v]]; rng.shuffle(order)
    def okg():
        for i in at:
            G=[N[v]['g'] for v in at[i] if 'g' in N[v]]
            if len(set(G))<len(G): return False
            B=sorted(N[v]['g'] for v in at[i] if 'g' in N[v] and N[v]['big'])
            if any(b-a<5 for a,b in zip(B,B[1:])): return False
            s=[N[a]['g']+N[b]['g'] for a,b in edges if N[a]['row']==i and 'g' in N[a] and 'g' in N[b]]
            if len(set(s))<len(s): return False
        return True
    for v in order:
        k=1
        while True:
            N[v]['g']=k if N[v]['big'] or N[v]['e']<=0 else -k
            if okg(): break
            k+=1
    e=[sum(N[v]['e'] for v in at[i]) for i in range(M+1)]; eps=[sum(e[:i+1]) for i in range(M+1)]; v_=[1+x for x in eps]
    bigs={i:sorted((v for v in at[i] if N[v]['big']),key=lambda v:N[v]['g']) for i in range(M+1)}
    bord={i:[dict(h=N[b]['g']-N[a]['g'],g=N[a]['g'],a=a,b=b,nu=2,tau=rng.randint(-3,3)) for a,b in zip(bigs[i],bigs[i][1:])] for i in range(M+1)}
    u=[sum(b['h'] for b in bord[i]) for i in range(M+1)]
    def GG(): return sum(v['e']*v['g'] for v in N)+sum(u[i]*(u[i]-1-eps[i])-sum(2*b['h']*b['g']+b['h']*(b['h']-1)//2+b['h']*b['nu']+b['tau'] for b in bord[i]) for i in range(M))
    dl=[abs(x) for x in v_[:M]]; pos=[i for i in range(1,M) if v_[i]>0]; neg=[i for i in range(1,M) if v_[i]<0]
    assert sum(v_[:M])==0 and dl[0]==1 and v_[0]==1
    special=not pos
    if pos:
        assert neg
        # raise by even numbers until (3): small search over the sums
        need=2*GG()-sum(a*b for a,b in zip(v_,dl)); assert need%2==0
        import heapq
        vals=sorted({v_[i]:i for i in pos+neg}.items()); dist={0:(0,None,None)}; Q=[(0,0)]; 
        while Q:
            d,x=heapq.heappop(Q)
            if x==need: break
            if dist[x][0]<d: continue
            for a,i in vals:
                y=x+2*a
                if abs(y)<=abs(need)+4*max(abs(z) for z in v_)+4 and (y not in dist or dist[y][0]>d+1): dist[y]=(d+1,x,i); heapq.heappush(Q,(d+1,y))
        x=need
        while x: _,p,i=dist[x]; dl[i]+=2; x=p
    else:
        allb=[b for i in bord for b in bord[i]]
        if GG()>0: assert allb; allb[0]['tau']+=GG()+rng.randint(0,2)
        i=neg[0]; assert v_[i]==-1 and len(neg)==1; dl[i]=1-2*GG(); assert dl[i]>=1
    assert sum(a*b for a,b in zip(v_,dl))==2*GG() and dl[M-1]==0
    D=[w+x for x in dl]; Dm=lambda i:w-1 if i<0 else D[i]; em=lambda i:0 if i<0 else eps[i]
    o=[]; 
    for i in range(M+1): z=Dm(i-1)+em(i-1); assert z%2==0; o.append(z//2)
    W=[]
    for i in range(M): z=Dm(i-1)+D[i]-e[i]; assert z%2==0; W.append(z//2+u[i])
    W.append(w); sg=[o[i]+u[i] for i in range(M+1)]; sh=[sg[i]-q for i in range(M+1)]
    assert W[0]==w and o[M]==q and all(sh[i]>=0 and W[i]-sh[i]>=w for i in range(M))
    for v in N: v['place']=o[v['row']]+v['g']
    # zones (Lemma 2), counted from the numbers themselves
    Zpl=defaultdict(list); zone={}; zedge={}; cnt_zone=[0]*(M+2); cnt_edges=[0]*(M+1)
    for i in range(M):
        bl=bigs[i]; cs=[w+rng.randrange(w*w) for _ in bl]
        if not bl: continue
        newin=[0]*len(bl); ts=[]
        for j,b in enumerate(bord[i]):
            h=b['h']; r=max(1,w//(2000*h))
            while True:
                mid=[W_(-.012) if x<b['nu'] else W_(.012)*b['nu']//(h-b['nu']) for x in range(h)]; rng.shuffle(mid)
                T=[m+rng.randrange(-r,r) for m in mid]; T[-1]=b['tau']-sum(T[:-1])
                if all(abs(x)<=W_(.02) for x in T) and sum(x<=0 for x in T)==b['nu'] and len(set(T))==h: break
            ts.append(T); newin[j]+=sum(x>0 for x in T); newin[j+1]+=b['nu']
        start=[0]
        for c,n in zip(cs,newin): start.append(start[-1]+c+n)
        holes=[]; got=[]
        for j,b in enumerate(bord[i]):
            x=N[b['a']]['place']; h=b['h']; T=ts[j]; B=start[j+1]
            for r in range(h):
                n=T[(r+1)%h]; p1=x+T[r]+r; p2=x+T[r]-n+(h if n<=0 else 0); y=B-T[r]
                if control=='zone' and not got: p1+=1
                Zpl[i]+= [p1,p2]; zone[(i+1,y)]=(p1,p2); got+=[y+p1,y+p2]; holes.append(y)
        # leaves: block j minus the holes, at the big node j; sums must be an interval together with got
        free=[]
        for j,v in enumerate(bl):
            x=N[v]['place']; hs=sorted(y for y in holes if start[j]<=y<start[j+1]); assert start[j+1]-start[j]-len(hs)==cs[j]>=w
            lo=start[j]
            for y in hs+[start[j+1]]:
                if y>lo: free.append((lo+x,y+x))
                lo=y+1
        iv=sorted(free+[(s,s+1) for s in got]); assert iv[0][0]==o[i],'zone start'
        assert all(a[1]==b[0] for a,b in zip(iv,iv[1:])),'zone sums'
        assert iv[-1][1]==o[i]+sum(cs)+2*u[i]
        cnt_zone[i+1]=start[-1]; cnt_edges[i]=iv[-1][1]-iv[0][0]; assert start[-1]==sum(cs)+u[i]
        assert all(abs(z-o[i])<=W_(.05) for z in Zpl[i]) and len(set(Zpl[i]))==2*u[i] and not set(Zpl[i])&{N[v]['place'] for v in at[i]}
    # split points from scratch: first numbers A, A', edges F
    A=q*q; Ap=q*(q+1); F=2*q*(q+1)          # row 0 is the last row of the fan
    for i in range(M+1):
        assert F-A-Ap==o[i],'split point'
        if i==M: break
        F+=cnt_edges[i]+D[i]; assert (F-D[i])-A-(Ap+cnt_zone[i+1])==sg[i]
        A,Ap=Ap+cnt_zone[i+1],A+W[i]
    # T and U
    T=defaultdict(list); U=defaultdict(list); S=w*(w-1)//2+q-0
    S=W[0]*(W[0]-1)-(w*(w-1)//2-q)
    for i in range(1,M+1):
        ups=D[i-1]*sg[i-1]+D[i-1]*(D[i-1]-1)//2-S
        E=sum(N[v]['e']*N[v]['place'] for v in at[i])-sum(Zpl[i]); S=W[i]*(W[i]-1)+E-ups
        if i==M: assert ups==w*(w-1)//2,'balance'; break
        cu={v:sum(N[x]['row']==i-1 for x in N[v]['adj']) for v in at[i]}
        n0=(W[i]-len(at[i]))-(D[i-1]-sum(cu.values()))
        X=W[i]*(W[i]-1)//2-sum(N[v]['place'] for v in at[i])-(ups-sum(cu[v]*N[v]['place'] for v in at[i]))
        nT=max(5,5+n0); 
        while True:
            nU=nT-n0; lo=W_(.408)*nT-W_(.432)*nU; hi=W_(.432)*nT-W_(.408)*nU
            if lo<=X<=hi: break
            nT+=1; assert nT<20000
        lam=(X-lo)*10**6//(hi-lo); mt=W_(.408)+W_(.024)*lam//10**6; mu=W_(.432)-W_(.024)*lam//10**6; r=w//(400*(nT+nU))
        T[i]=[mt+rng.randrange(-r,r) for _ in range(nT)]; U[i]=[mu+rng.randrange(-r,r) for _ in range(nU-1)]; U[i].append(sum(T[i])-sum(U[i])-X)
        assert all(W_(.40)<=x<=W_(.44) for x in T[i]+U[i]) and len(set(T[i]+U[i]))==nT+nU
    if control=='rows': return max([len(b) for b in bigs.values()]),special,len(cl)
    if sum(map(len,T.values()))+sum(map(len,U.values()))>2500: print('seed',seed,'left out: more than 2500 places T and U'); return
    # stages from below; 'ways' = places in row i+1 from which one goes up
    out=[None]*M; inn=[None]*M; rules=[None]*M; ways=[]; tot=0; mind=10**9; classes=0
    for i in range(M-1,-1,-1):
        s=sh[i]; name=lambda x:x-s; rem={}; upadd=defaultdict(list); addd=defaultdict(list)
        def add(x,y): addd[x].append(y); upadd[y].append(x)
        def take(x,y): assert x not in rem,'taken twice'; rem[x]=y
        bars=[]; many=Counter(); few=Counter(); manyl=Counter(); fewl=Counter()
        for a,b in edges:
            if N[a]['row']==i:
                x,y=name(N[a]['place']),N[b]['place']; h=x+y-q; d=K.dig(h); xb=[]; 
                for c in d[:-1]: n=next(z for z in range(9) if z+PHI[z]==c%9+4); xb.append(n+9*((-(c//9))%3))
                xb.append(next(z for z in range(9) if z+PHI[z]==d[-1]+4)); xb=K.val(xb); yb=K.down(xb,None); assert xb+yb==x+y
                take(xb,yb); add(x,y); few[xb]+=1; fewl[yb]+=1; classes+=1; bars.append((xb,yb))
        for x in T[i]: few[name(x)]+=1
        for x in range(-s,0): few[x]+=1
        for x in range(w,W[i]-s): few[x]+=1
        if i==0: few[q]+=1
        for v in at[i]:
            x=name(N[v]['place']); k=N[v]['ext']
            if k==0: many[x]+=1
            elif k>1: few[x]+=k-1
        for x in U[i]+Zpl[i]: many[name(x)]+=1
        for y in U[i+1]: fewl[y]+=1
        for y in range(w,W[i+1]): fewl[y]+=1
        for y in T[i+1]: manyl[y]+=1
        for v in at[i+1]: manyl[N[v]['place']]+=1
        need_up,need_lo=Counter(few),Counter(fewl); need_up.subtract(many); need_lo.subtract(manyl)
        for a,b in bars: need_up[a]-=1; need_lo[b]-=1     # these end with the number they had in the base stage
        for j in range(1,dl[i]+1):
            x=W_(.75)+rng.randrange(-w//300,w//300); y=3*q+j-x; add(x,y); many[x]+=1; manyl[y]+=1
        assert max(list(many.values())+list(manyl.values())+[1])==1 and sum(few.values())==sum(many.values()) and sum(fewl.values())==sum(manyl.values())
        pairs=[]; waysF=[]; newways=[]; lastof={}
        for lower,(mm,ff) in enumerate(((many,few),(manyl,fewl))):
            for a,b in zip(sorted(mm),sorted(ff.elements())):
                n=max(3,-(-abs(b-a)*1000//(18*w))); P=[a]+[a+(b-a)*l//n+rng.randrange(-w//2000,w//2000) for l in range(1,n)]+[b]
                P[1:-1]=[min(max(z,rng.randrange(1,w//1000)),w-rng.randrange(1,w//1000)) for z in P[1:-1]]; assert n<=60
                for l in range(n):
                    assert abs(P[l+1]-P[l])<=W_(.02)+1
                    x=P[l]
                    if not lower: y=K.down(x,None,True); take(x,y); add(P[l+1],y); pairs.append((x+y-q,P[l+1]+y-q))
                    else: z=K.up(x,None,True); take(z,x); add(z,P[l+1]); pairs.append((z+x-q,z+P[l+1]-q))
                if lower and b in U[i+1]: lastof[b]=K.up(P[n-1],None,True)
        # ways up: base edges in the default rule that must not be touched
        wayset={}
        for y in ways+U[i+1]: 
            x=K.up(y,None); assert x not in rem,'a way uses an edge taken out'; wayset[x]=y; newways.append(x)
        newways+=[lastof[y] for y in U[i+1]]; assert len(set(newways))==len(newways)
        assert all(W_(.41)<=h<=W_(.59) for p in pairs for h in p) and sum(a for a,_ in pairs)==sum(b for _,b in pairs)
        given=dict(rem); given.update(wayset)
        # Lemma 7
        acc=[]; P=sorted(pairs,key=lambda p:p[1]-p[0]); z=0
        while P: p=P.pop(0) if z>0 else P.pop(); z+=p[1]-p[0]; acc.append(p); assert abs(z)<=W_(.03)
        inp=f"{t} {len(acc)} {rng.randrange(2**60)}\n"+'\n'.join(K.st(a)+' '+K.st(b) for a,b in acc)+'\n'
        R=subprocess.run([EXE],input=inp,capture_output=True,text=True); assert R.returncode==0,R.stderr
        lines=R.stdout.split('\n')[:-1]; assert len(lines)==4*len(acc)
        if control=='skip' and i==M//2: lines.pop(rng.randrange(len(lines)))
        for l in lines:
            f=[K.un(z) for z in l.split()]; xs,ys=f[0::2],f[1::2]
            for x,y in zip(xs,ys): assert x not in given,'touches a given edge'; take(x,y)
            for a,b in ((0,1),(1,0),(2,3),(3,2),(4,5),(5,4)): add(xs[a],ys[b])
        tot+=len(rem)
        # rule for every mark; edges with the same mark must all be default edges
        rule={}; 
        for x,y in list(rem.items())+list(wayset.items()):
            r=K.rule_of(x,y); m=K.mark(K.dig(x))
            if m in rule: assert all(p==PHI for p in r) and all(p==PHI for p in rule[m]),'same mark, other rule'
            rule[m]=r
        # closest pair of different marks among a sample: constant classes against all
        cm=[bytes([c]*t) for c in (0,1,2)]
        for m in rule:
            for c in cm:
                d=sum(a!=b for a,b in zip(m,c))
                if d>t//20: mind=min(mind,d)
        # ends and sums, exact
        cu=Counter(); cd=Counter(); sm=Counter()
        for x,y in rem.items(): cu[x]-=1; cd[y]-=1; sm[x+y]-=1; assert y==K.down(x,rule[K.mark(K.dig(x))])
        for x in addd:
            for y in addd[x]: cu[x]+=1; cd[y]+=1; sm[x+y]+=1
        for a,b in edges:                       # cluster edges are wanted on top of the exits
            if N[a]['row']==i: cu[name(N[a]['place'])]-=1; cd[N[b]['place']]-=1
        clean=lambda c:{k:z for k,z in c.items() if z}
        assert clean(sm)=={3*q+j:1 for j in range(1,dl[i]+1)},'sums'
        assert clean(cu)==clean(need_up) and clean(cd)==clean(need_lo),'ends'
        out[i]=(rem,addd,rule); inn[i]=(set(rem.values()),upadd,rule); ways=[x+s for x in newways]+Zpl[i]
    # row 0: all ways end at different arcs, not at q
    assert q not in ways
    def Pdig(x,s):                              # add s to every base-3 digit
        y=0; m=1
        while m<w: x,r=divmod(x,3); y+=(r+s)%3*m; m*=3
        return y
    arc=[]
    for x in ways: y=Pdig(x,1); arc.append(min(y,w-2-y))
    assert len(set(arc))==len(arc),'two ways in one arc'
    # follow whole pieces
    place={(v['row'],v['place']):i for i,v in enumerate(N)}; Zd={}
    for k,(a,b) in zone.items(): Zd[(k[0]-1,a)]=k; Zd[(k[0]-1,b)]=k
    def nb(node):
        kind,i,x=node
        if kind=='z': return [('m',i-1,p) for p in zone[(i,x)]]
        L=[]
        if i<M:
            rem,ad,rule=out[i]; n=x-sh[i]; L+=[('m',i+1,y) for y in ad.get(n,[])]
            if 0<=n<w and n not in rem: L.append(('m',i+1,K.down(n,rule.get(K.mark(K.dig(n))))))
            if (i,x) in Zd: L.append(('z',)+Zd[(i,x)])
        if i>0:
            rm,ua,rule=inn[i-1]; L+=[('m',i-1,z+sh[i-1]) for z in ua.get(x,[])]
            if x<w and x not in rm:
                m=bytes((c-1)%3 for c in K.mark(K.dig(x))); L.append(('m',i-1,K.up(x,rule.get(m))+sh[i-1]))
        elif x!=q: L.append(('m',0,Pdig(w-2-Pdig(x,1),-1)))       # through the fan to the other end of the arc
        return L
    start=[('m',v['row'],v['place']) for v in N]+[('m',i,x) for i in T for x in T[i]+U[i]]+[('z',)+k for k in zone]
    seen={}; pieces=0
    for s0 in start:
        if s0 in seen: continue
        pieces+=1; comp={s0}; st=[s0]; ends=0; strands=0
        while st:
            a=st.pop(); L=nb(a); ends+=len(L); assert len(set(L))==len(L)
            full=L if a[0]=='z' or a[1]<M else L+['down']
            strands+=a[0]=='m' and a[1]==M
            want=2
            if a[0]=='m' and (a[1],a[2]) in place: v=N[place[(a[1],a[2])]]; want=v['e']+2
            assert len(full)==want,('degree',a,len(full),want)
            for b in L:
                if b not in comp: comp.add(b); st.append(b)
        assert ends==2*(len(comp)-1),'cycle'
        for c in comp: assert c not in seen; seen[c]=pieces
        F_={place[(c[1],c[2])] for c in comp if c[0]=='m' and (c[1],c[2]) in place}
        if F_: D_=cl[N[min(F_)]['c']]; assert F_==set(D_),'two clusters'; assert strands==sum(N[v]['ext'] for v in D_)
        else: assert strands==2
    print(f"seed {seed}: right. clusters {[len(c) for c in cl]}, rows {M+1}, big {sum(v['big'] for v in N)} (most in a row {max(len(b) for b in bigs.values())}), zone nodes {len(zone)}, T+U {sum(map(len,T.values()))+sum(map(len,U.values()))}, cluster edges {classes}, edges taken out {tot}, ways {len(ways)}, pieces {pieces}, case G<=0 {special}, fewest cells from a constant mark {mind} of {t}",flush=True)

if __name__=='__main__':
    subprocess.run(['g++','-O2','-o',EXE,os.path.join(HERE,'exchange.cpp')],check=True)
    s,n=int(sys.argv[1]),int(sys.argv[2]); t=int(sys.argv[3]) if len(sys.argv)>3 else 90; c=sys.argv[4] if len(sys.argv)>4 else None
    ROWS=[]
    for k in range(s,s+n):
        try:
            r=run(k,t,c)
            if r: ROWS.append(r)
        except AssertionError as x:
            print('seed',k,'refused:',x.args, 'line',x.__traceback__.tb_next.tb_lineno,flush=True)
    if ROWS: print(f"rows, zones, split points, balance, T and U (sections 2-4) right: {len(ROWS)} of {n}; with two or more big nodes in a row {sum(r[0]>1 for r in ROWS)}; case G<=0 {sum(r[1] for r in ROWS)}; several clusters {sum(r[2]>1 for r in ROWS)}")

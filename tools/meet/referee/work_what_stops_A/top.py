#!/usr/bin/env python3
"""Referee A: three branches at one node u (WHAT_STOPS §1), own code from the rules of long_arms_8_B §§2-3.
  python3 top.py N SEED [control]     control = one free root asked one unit off: the checks must fail."""
import sys, random
from fractions import Fraction as Q
def norm(s):
    o=[]
    for a,b in sorted(x for x in s if x[0]<=x[1]):
        if o and a<=o[-1][1]: o[-1][1]=max(o[-1][1],b)
        else: o.append([a,b])
    return o
def cap(s,t):                                   # both sorted and disjoint
    o=[]; i=j=0
    while i<len(s) and j<len(t):
        a=max(s[i][0],t[j][0]); b=min(s[i][1],t[j][1])
        if a<=b: o.append([a,b])
        if s[i][1]<t[j][1]: i+=1
        else: j+=1
    return o
def refl(s,c): return [[c-b,c-a] for a,b in reversed(s)]
def meas(s): return sum(b-a for a,b in s)
def inside(s,x): return any(a<=x<=b for a,b in s)
class Br:
    def __init__(s,size=0,w=0,kids=()): s.es,s.w,s.kids=size,w,kids
    @property
    def size(s): return s.es if not s.kids else s.w+s.kids[0].size+s.kids[1].size
    def walk(s):
        yield s
        for k in s.kids: yield from k.walk()
def sets(N,mu,above=0):
    m=N.m=mu+above; s=N.size
    for k in N.kids: sets(k,mu,above+N.w)
    if not N.kids:
        N.G=norm([[m,Q(s-m,2)],[Q(s+m,2),s-m],[s,s]]); N.Fr=[[m,s-m]]; return
    G=[]; w=N.w
    for P,F in (N.kids,N.kids[::-1]):
        for up in (1,0):
            off=w if up else F.size+w; top=P.size+w if up else F.size    # z=t+off, x=top-t
            G+=cap([[a+off,b+off] for a,b in P.G],refl(F.Fr,top+off))
    N.G=norm(G); N.Fr=cap([[a-Q(w,2),b-Q(w,2)] for a,b in N.G],[[0,s]])
# block = dict(len,kind,br,part); end = (block,name,mode,offset)
def B(l,kind,br=None,part=''): return dict(len=Q(l),kind=kind,br=br,part=part)
def starts(line):
    p={};x=Q(0)
    for b in line: p[id(b)]=x; x+=b['len']
    return p
def pinned_top(N,A): return (A,'l' if N.kids else 'f','top',A['len'])
def build(N,z,rng):
    """root on top at z: line, edges (edge i sits on boundary i), root block"""
    if not N.kids:
        s=N.size
        if z==s: A=B(s,'p',N,'all'); return [A],[],A
        A=B(z,'p',N,'A'); C=B(s-z,'p',N,'B')
        e=[(A,'l','free',2*z-s),(C,'f','top',s-z)] if z>Q(s,2) else [(A,'l','bot',0),(C,'f','free',z)]
        return [A,C],[e],A
    ch=[]
    for P,F in (N.kids,N.kids[::-1]):
        for up in (1,0):
            t=z-N.w if up else z-F.size-N.w; x=P.size+N.w-t if up else F.size-t
            if inside(P.G,t) and inside(F.Fr,x): ch.append((P,F,up,t,x))
    P,F,up,t,x=rng.choice(ch)
    pl,pe,A=build(P,t,rng); fl,fe,froot=freeroot(F,x,rng)
    u=B(0,'j'); R=B(N.w,'p',N,'R'); i=next(k for k,b in enumerate(pl) if b is A)
    uj=(u,'j','bot',0)
    line=pl[:i+1]+[u,R]+pl[i+1:]; edges=pe[:i]+[[pinned_top(P,A),uj],[uj,(R,'f','bot',0)]]+pe[i:]
    link=[uj,froot]
    if up: line=line+fl; edges=edges+[link]+fe
    else:  line=fl+line; edges=fe+[link]+edges
    repair(line,edges,N.w)
    return line,edges,R
def freeroot(F,x,rng):
    if F.kids:
        l,e,R=build(F,x+Q(F.w,2),rng); return l,e,(R,'l','free',x-starts(l)[id(R)])
    A=B(F.size,'p',F,'all'); return [A],[],(A,'f','free',x)
def repair(line,edges,w):
    p=starts(line)
    for k,e in enumerate(edges):
        bd=p[id(line[k])]+line[k]['len']; gap=sum(p[id(d[0])]+d[3] for d in e)-2*bd
        if gap:
            f=[j for j in (0,1) if e[j][2]=='free']; assert f and abs(gap)==w,"repair"
            j=f[0]; b,n,m,o=e[j]; e[j]=(b,n,m,o-gap)
def join(br,rng,control):
    P,F2,F3=sorted(br,key=lambda k:k.size)
    if rng.random()<.5: F2,F3=F3,F2
    good=cap(cap(P.G,refl(F2.Fr,P.size)),refl(F3.Fr,F3.size))
    good=[g for g in good if g[1]>g[0]]
    bad=P.size-meas(good)
    holes=(P.size-meas(P.G))+(F2.size-meas(F2.Fr))+(F3.size-meas(F3.Fr))
    if not good: return None,bad,holes
    a,b=rng.choice(good); t=a+(b-a)*rng.choice([Q(0),Q(1),Q(rng.randint(1,99),100)])
    if t<=0 or t>=P.size: t=(a+b)/2
    pl,pe,A=build(P,t,rng)
    l2,e2,r2=freeroot(F2,P.size-t,rng); l3,e3,r3=freeroot(F3,F3.size-t,rng)
    if control: r2=r2[:3]+(r2[3]+1,)
    u=B(0,'j'); uj=(u,'j','bot',0); i=next(k for k,b in enumerate(pl) if b is A)
    line=l3+pl[:i+1]+[u]+pl[i+1:]+l2
    edges=e3+[[uj,r3]]+pe[:i]+[[pinned_top(P,A),uj]]+pe[i:]+[[uj,r2]]+e2
    return (line,edges),bad,holes
def verify(br,line,edges,mu):
    p=starts(line); ix={id(b):i for i,b in enumerate(line)}; assert len(edges)==len(line)-1
    assert sum(b['len'] for b in line)==sum(k.size for k in br)
    ends={}
    for k,e in enumerate(edges):
        i,j=ix[id(e[0][0])],ix[id(e[1][0])]; assert (i<=k)!=(j<=k),"crosses"
        bd=p[id(line[k])]+line[k]['len']
        assert sum(p[id(d[0])]+d[3] for d in e)==2*bd,"halfway"
        for b,n,m,o in e:
            if b['kind']=='j': continue
            if m=='free': assert mu<=o<=b['len']-mu,"(d)"
            else: assert o==(0 if m=='bot' else b['len']),"rim"
            assert n not in ends.setdefault(id(b),{}); ends[id(b)][n]=m
        if all(d[2]!='free' for d in e): assert abs(i-j)==1 and 'j' in (e[0][0]['kind'],e[1][0]['kind']),"(b)"
    for b in line:
        if b['kind']=='p':
            assert b['len']>=mu
            t=sorted(ends.get(id(b),{}).values()); assert t.count('free')<=1 and t not in (['bot']*2,['top']*2),"(c)"
def rounding(line,edges,e_,stats,rng):
    """section 3 with the WORST colour differences |d|<=2e, chosen separately for every free edge"""
    cut={}; n=[]
    for b in line:
        if b['kind']=='j': n.append(1)
        elif b['part'] in ('A','B'):
            s=b['br'].size; t=b['len'] if b['part']=='A' else s-b['len']
            c=cut.setdefault(id(b['br']),round(t)+rng.randint(-1,1)); n.append(c if b['part']=='A' else s-c)
        else: n.append(int(b['len']))
    ix={id(b):i for i,b in enumerate(line)}; K=len(line)
    big=[1 if line[i]['kind']=='j' else (2*e_ if n[i]%2==0 else 2*e_-1) for i in range(K)]
    E=sum(big)
    sumn=[0]
    for v in n: sumn.append(sumn[-1]+v)
    frees=[(k,e) for k,e in enumerate(edges) if any(d[2]=='free' for d in e)]
    if len(frees)>12: frees=rng.sample(frees,12)+[frees[0],frees[-1]]
    for k,e in frees:
        x,y=(e[0],e[1]) if e[1][2]=='free' else (e[1],e[0]); a,b=ix[id(x[0])],ix[id(y[0])]
        for cx in (0,1):
         for cy in (0,1):
          sx=1 if cx==0 else -1; sy=1 if cy==0 else -1
          for want in (1,-1):                    # +1: push the place q down;  -1: push its depth down
            d=[]
            for i in range(K):
                v=want*(sx*(i<a)+sy*(i<b))
                if want<0 and i==b and v==0: v=sy            # count of the free end's own colour made small
                if i==a and x[0]['kind']!='j' and x[2]=='top' and v==0: v=sx
                d.append((1 if v>=0 else -1)*big[i])
            cnt=[((n[i]+d[i])//2,(n[i]-d[i])//2) for i in range(K)]
            bx=sum(c[cx] for c in cnt[:a]); by=sum(c[cy] for c in cnt[:b])
            px=0 if x[0]['kind']=='j' else (1 if x[2]=='bot' else cnt[a][cx]-2)
            q=sumn[k+1]-1-(bx+px)-by
            stats['q']=min(stats['q'],q); stats['c']=min(stats['c'],cnt[b][cy]-1-q)
    return K,E
def branch(h,rng,above,base,full):
    if h==0: return Br(size=1)
    w=base+rng.randrange(base) if above is None else above*8+rng.randrange(above)
    k=[branch(h-1,rng,w,base,full),branch(h-1 if full else rng.randrange(h),rng,w,base,full)]; rng.shuffle(k)
    return Br(w=w,kids=tuple(k))
def balance(T,rng):
    for _ in range(300):
        bad=False
        for N in T.walk():
            if not N.kids: continue
            a,b=sorted(N.kids,key=lambda k:k.size)
            if b.size*10>a.size*29:
                bad=True; f=Q(b.size*10,a.size*rng.choice([10,20,29]))
                for M in a.walk():
                    if not M.kids: M.es=int(M.es*f)+1
        if not bad: return
    raise ValueError
def main(N,seed,control):
    rng=random.Random(seed); ok=fails=none=0; worst=0; paper=sharp=10**30; stats=dict(q=10**30,c=10**30); over=-10**9
    for it in range(N):
        H=1+it%3; e=rng.choice([1,50,500]); base=2**(H+1)*(320*e+1200)
        hs=[H,H,H] if it%2==0 else [H]+[rng.randrange(H+1) for _ in range(2)]
        ks=[branch(h,rng,None,base,it%2==0) for h in hs]
        ws=[M.w for k in ks for M in k.walk() if M.kids]; W=max(ws); mu=Q(min(ws),20); ell=100*8**H*W
        scales=rng.choice([[1,1,1],[1,1,10**6],[1,10**6,10**6],[1,1000,10**9]])
        for k,f in zip(ks,scales):
            for M in k.walk():
                if not M.kids: M.es=f*ell+rng.choice([0,rng.randrange(ell)])
            balance(k,rng); sets(k,mu)
        ellmin=min(M.es for k in ks for M in k.walk() if not M.kids)
        try:
            r,bad,holes=join(ks,rng,control)
            assert bad<=holes<=Q(3,10)*ellmin,"hole bound"
            worst=max(worst,float(holes/ellmin))
            if r is None: none+=1; continue
            line,edges=r; verify(ks,line,edges,mu)
        except AssertionError: fails+=1; continue
        ok+=1
        K,E=rounding(line,edges,e,stats,rng); over=max(over,K-4*2**(H+1))
        paper=min(paper,mu-8*K-2*E-20); sharp=min(sharp,mu-8*K-E-2*e-20)
    print(f"seed {seed} control={control}: {ok} joined and verified, {fails} failed checks, {none} with no t; "
          f"holes/ell <= {worst:.4f}; K - 4*2^(H+1) up to {over}; min mu-(8K+2E+20) = {float(paper):.0f}; "
          f"min mu-(8K+E+2e+20) = {float(sharp):.0f}; worst-colour free end: place >= {stats['q']}, depth >= {stats['c']}",flush=True)
if __name__=='__main__':
    sys.setrecursionlimit(10000); a=sys.argv[1:]; main(int(a[0]),int(a[1]),len(a)>2)

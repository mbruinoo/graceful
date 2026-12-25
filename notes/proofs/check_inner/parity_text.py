"""Reader B, INNER section 5: P1, P2 and the rule for z, as printed, against the parity rule from its definition. parity_text.py SEED SECONDS
A right side (letters after B) is cut into pieces of at least 18 steps by the printed rule; every end value the table offers is tried; places are taken from the sizes, all shifts between pieces at random."""
import random,sys,time,collections
def size(w):
    s=[0,0]
    for i,a in enumerate(w):
        s[i&1]+=1
        if a=='1': s[1-(i&1)]+=1
    return s
def allowed(w,p,q):                       # section 2 of the proof of A'-26: p, q places of the first and the last step
    L=len(w); S=size(w); ls=(L-1)&1; D=(S[0]-1)*(S[1]-1)
    for i,a in enumerate(w):
        if (i>0)+(i<L-1)+(a=='1')!=2: continue
        if i==0: D+=p
        elif i==L-1: D+=q
        elif i==1 and w[0]=='0' and p in (0,S[0]-1): D+=S[1]-1 if p else 0
        elif i==L-2 and w[-1]=='0' and q in (0,S[ls]-1): D+=S[1-ls]-1 if q else 0
        else: return True
    return D%2==0
def yok(y,p): return not (y[-1]=='0' and '0' not in y[:-1] and p%2)      # Statement N read backwards
def ends(m,how,g):                        # (near depths asked), far places offered
    F=size(m); G=F[(len(m)-1)&1]; F=F[0]; r=g.randint(5,F-6); f=g.randint(4,G-6)
    if how=='e': return (0,1),(G-1-f,G-2-f)
    if how=='d': return (r,r+1),(G-1,G-2)
    if how=='p': return (r,r+1),(0,1)
def sides(lay,right,cuts,g):
    """set of parities of beta (index 0, 1 of the two near values offered) that can be continued to the end"""
    P=[right[a:b] for a,b in zip([0]+cuts,cuts+[len(right)])]; y=P[-1]; sh=g.randint(0,1)*1+4; ok=set()
    def last(m,how,near):                 # near: depth asked at the first step of the last long piece
        F=size(m)[0]; _,far=ends(m,how,g); return any(allowed(m,F-1-near,q) and yok(y,(size(m)[(len(m)-1)&1]-1-q)+sh) for q in far)
    m=P[0]; S=size(m); F=S[0]; G=S[(len(m)-1)&1]
    if lay[0]=='1':                       # one long piece: S, L0, R2: e; L1, W: d or p
        near,_=ends(m,lay[1],g); return {i for i in (0,1) if last(m,lay[1],near[i])}
    n=P[1]; NF=size(n)[0]
    if lay=='L2': near=(F-1,F-2); a=g.randint(4,min(G,NF)-8); far=(a,a+1); how=g.choice('dp'); s2=g.randint(1,2)
    if lay=='L4far': r=g.randint(5,F-6); near=(r,r+1); far=(G-1,G-2); how=g.choice('dp'); s2=None
    if lay=='L4near': r=g.randint(5,F-6); near=(r,r+1); far=(0,1); how='e'; s2=0
    if lay=='L6d': near=(0,1); a=g.randint(5,min(G,NF)-8); far=(a,a+1); how='d'; s2=0
    if lay=='L6e': near=(0,1); far=(0,1); how='e'; s2=0
    if lay=='L7': near=(0,1); a=g.randint(4,min(G,NF)-8); far=(a,a+1); how=g.choice('dp'); s2=g.randint(1,2)
    for i in (0,1):
        for q in far:
            D=q+s2 if s2 is not None else NF//2+(G-1-q)
            if D<NF and allowed(m,F-1-near[i],q) and last(n,how,D): ok.add(i)
    return ok
def main():
    g=random.Random(int(sys.argv[1])); end=time.time()+float(sys.argv[2]); cn=collections.Counter()
    while time.time()<end:
        lay=g.choice(['1e','1d','1p','L2','L4far','L4near','L6d','L6e','L7']); two=lay[0]=='L'; k=g.randint(18,23); L=[g.randint(24,30),g.randint(26,34),g.randint(3,12)]; N=sum(L)
        r=['1']*N; z0=L[0]; q0=L[0]+L[1]
        for _ in range(g.choice([0,1,1,2,2,3])):
            i=g.choice([0,g.randint(2,16),z0,q0,N-1,g.randrange(N)])+g.randint(-3,6)
            for j in g.choice([(0,),(0,1),(0,2),(0,1,3)]):
                if 0<=i+j<N: r[i+j]='0'
        if g.random()<.5: r[-1]='0'
        r=''.join(r)
        if '000' in r: continue
        if r[0]=='0' and '0' not in r.lstrip('0')[:18-(len(r)-len(r.lstrip('0')))-1]: continue       # Lemma 1 (a): a further bare step at place 3..17
        def inner(z):                     # the rule of the text
            m=r[:z]; h=m.rstrip('0'); return '0' not in h and len(h)<len(m)
        if two:
            Z=[z for z in (z0,z0+2,z0+4) if not inner(z) and r[z:z+18]!='0'+'1'*17]
            assert Z,('no z',r,z0); z=Z[0]
        base=max(q0,(z+18) if two else 18); c1,c2=base,base+g.randint(1,3)
        if c2>=N: continue
        s0=r.find('0'); s0=None if s0<0 or s0==N-1 else s0
        a=r.rstrip('1'); exc=r[-1]=='0' and r[:-1].count('0')==2 and '00' in r[:-1] and r[0]=='1'
        bad=0
        for q in (c1,c2):
            cuts=[z,q] if two else [q]; st=g.getstate(); ok=sides(lay,r,cuts,g); cn[lay]+=1
            assert ok,('P1',lay,r,cuts)
            if s0 is not None:
                if q-1==s0: bad+=1
                elif len(ok)<2: assert exc,('P2',lay,r,cuts); cn['exception']+=1
                else: cn['both']+=1
        assert bad<2
    print(dict(cn),'0 wrong')
main()

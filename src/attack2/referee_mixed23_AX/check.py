import sys
sys.dont_write_bytecode=True
from cpsolve import cp

def is_block(legs,m):
    """legs: list of label tuples x1..xl (from centre 0). valid top block at offset m from the definition."""
    N=0; labels=[]; lens=[]
    for L in legs:
        prev=0; last=None
        for x in L:
            d=abs(x-prev)
            if last is not None and not d<last: return False,'not strictly decreasing %s'%(L,)
            last=d; lens.append(d); labels.append(x); prev=x; N+=1
    # N = total edges
    want=list(range(m+1,m+N+1))
    if sorted(labels)!=want: return False,'labels'
    if sorted(lens)!=want: return False,'lengths'
    return True,''

def realize_comb(n):  # perm of [0,n-1] reversal
    return [n-1-v for v in range(n)]
def chi(h,s):
    sg=cp(h,s); n=2*h+1-s
    if sg is None: return None
    return [n-sg[v+1] for v in range(n)]   # displacement set [-h,h] minus C_s

def lemmaD(m,phi,psi):
    b=len(phi); a=len(psi); assert a+b==2*m+1
    legs=[(5*m+3+phi[v],2*m+1+phi[v]-v,3*m+2+phi[v]) for v in range(b)]
    legs+=[(3*m+2+b+psi[v],2*m+1+psi[v]-v) for v in range(a)]
    return legs

def thmM(m,a,b):
    if m==0:
        return [(2,1)] if (a,b)==(1,0) else [(3,1,2)]
    if b<=a:
        phi=realize_comb(b); psi=chi(m,b)
    else:
        psi=realize_comb(a); phi=chi(m,a)
    if phi is None or psi is None: return None
    return lemmaD(m,phi,psi)

def familyO(m,t):
    L=[]
    for i in range(1,m+1): L.append((6*m+3+5*t-i,m+t+i,4*m+2+3*t-i))
    for i in range(1,m+t): L.append((7*m+2+6*t-i,2*m+2+2*t+i,5*m+1+4*t-i))
    for j in range(1,t+1): L.append((5*m+4*t+1+j,2*m+2*t+2-j,m+j))
    L.append((7*m+6*t+2,2*m+2*t+2,5*m+4*t+1))
    L.append((7*m+6*t+3,2*m+t+1,5*m+5*t+2))
    return L

def topcut_A1(m,t):
    L=familyO(m,t)
    H=7*m+6*t+3
    new=[]
    cutdone=0
    for x in L:
        if len(x)==3 and x[0]==H and H-x[1]==x[2] and x[2]>abs(x[2]-x[1]):
            new.append((x[2],x[1])); cutdone+=1
        else: new.append(x)
    assert cutdone==1
    return new

def extend_bottom(legs,mu):
    """leg ending at label 2mu gets new last vertex mu; return (legs, mu-1). mu>=1 required"""
    assert mu>=1
    out=[];done=False
    for x in legs:
        if not done and x[-1]==2*mu:
            out.append(x+(mu,)); done=True
        else: out.append(x)
    assert done,'no leg ends at 2mu'
    return out,mu-1

def thmB(m,j,a,b):
    mu=m+j; a0=a+j; b0=b-j
    assert a0+b0==2*mu+1 and b0>=0
    if b0==0:
        phi=[]; psi=list(range(0,a0)); 
        # D2=[-mu,mu]: any perm realizing all displacements: need perm of [0,2mu] with disp set [-mu,mu] = rotation
        psi=[(v+mu)%(2*mu+1) if False else None for v in range(a0)]
        # use CP(mu,0)
        r=chi(mu,0); psi=r
    elif b0%2==1 and b0<=mu+1:
        phi=realize_comb(b0); psi=chi(mu,b0)
    elif b0%2==1:
        psi=realize_comb(a0); phi=chi(mu,a0)
    else:
        return None
    if phi is None or psi is None: return None
    legs=lemmaD(mu,phi,psi)
    ok,msg=is_block(legs,mu)
    assert ok,('lemmaD',mu,a0,b0,msg)
    cur=mu
    for i in range(j):
        legs,cur=extend_bottom(legs,cur)
    return legs

def ladder(mu):
    L=[(3*mu+2+2*i,mu+i) for i in range(1,mu+2)]
    L+=[(3*mu+3+2*i,2*mu+2+i) for i in range(1,mu+1)]
    L.append((2*mu+2,3*mu+3))
    return L
def ladderline(m,j):
    mu=m+j; legs=ladder(mu); cur=mu
    ok,msg=is_block(legs,mu); assert ok,msg
    for l in range(j):
        # need leg ending at 2*cur
        legs,cur=extend_bottom(legs,cur)
    return legs

if __name__=='__main__':
    MM=int(sys.argv[1]); 
    from collections import Counter
    cnt=Counter(); bad=[]
    def record(name,ok,info):
        cnt[name]+=1
        if not ok: bad.append((name,info))
    # Theorem M (all splits, m=0..MM)
    for m in range(0,MM+1):
        for a in range(0,2*m+2):
            b=2*m+1-a
            legs=thmM(m,a,b)
            if legs is None: record('M',False,('nosolve',m,a,b)); continue
            ok,msg=is_block(legs,m)
            # leg-type census
            c=Counter(len(x) for x in legs); okc= c[2]==a and c[3]==b
            record('M',ok and okc,(m,a,b,msg))
        # family O, A1
        for t in range(0,MM+1):
            if t>=1:
                ok,msg=is_block(familyO(m,t),m); record('O',ok,(m,t,msg))
                legs=topcut_A1(m,t); ok,msg=is_block(legs,m)
                c=Counter(len(x) for x in legs); record('A1',ok and c[2]==1 and c[3]==2*m+2*t,(m,t,msg))
        # ladder
        if m>=1:
            ok,msg=is_block(ladder(m),m); record('ladder',ok,(m,msg))
    print('done M/O/A1/ladder',dict(cnt),flush=True)
    # Theorem B
    for m in range(0,MM+1):
        for j in range(1,m+2):
            k=2*m+1+2*j
            for a in range(j,k+1):
                b=k-a
                if b<j+1: continue
                if (a-j)%2: continue
                legs=thmB(m,j,a,b)
                if legs is None: record('B',False,('nosolve',m,j,a,b)); continue
                ok,msg=is_block(legs,m); c=Counter(len(x) for x in legs)
                record('B',ok and c[2]==a and c[3]==b,(m,j,a,b,msg))
            # also (2m+1+j, j)
            a,b=2*m+1+j,j
            legs=thmB(m,j,a,b); ok,msg=is_block(legs,m); c=Counter(len(x) for x in legs)
            record('B2',ok and c[2]==a and c[3]==b,(m,j,msg))
            # ladder line
            legs=ladderline(m,j); ok,msg=is_block(legs,m); c=Counter(len(x) for x in legs)
            record('LL',ok and c[2]==2*m+2+j and c[3]==j,(m,j,msg))
    print(dict(cnt)); print('BAD',len(bad),bad[:10])

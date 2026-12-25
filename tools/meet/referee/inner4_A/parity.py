"""Referee A on INNER4, section 3. Exhaustive over shapes: long pieces with bare steps only at the first two, last two and one middle position, both parities of length.
Parity rule evaluated from its definition (aprime26 section 2). (P1),(P2) tested for the pieces on ONE side of B, read outward, with the printed end values only.
Size offsets at the joints are taken with both parities (they are not controlled)."""
import itertools,collections,sys,functools
@functools.lru_cache(None)
def sizes(w):
    s=[0,0]
    for i,c in enumerate(w): s[i&1]+=1; s[1-(i&1)]+=c=='1'
    return s
@functools.lru_cache(None)
def D0(w,p,q):
    """True if the demand (first on place p, last on place q) is not excluded; q or p None = not asked"""
    L=len(w); S=sizes(w); f={}
    if w[0]=='0' and p is not None: 
        if p==0: f[1]=0
        elif p==S[0]-1: f[1]=S[1]-1
    e=(L-1)&1
    if w[-1]=='0' and q is not None:
        if q==0: f[L-2]=0
        elif q==S[e]-1: f[L-2]=S[1-e]-1
    D=(S[0]-1)*(S[1]-1)
    for i,c in enumerate(w):
        deg=(i>0)+(i<L-1)+(c=='1')
        if deg!=2: continue
        x=p if i==0 else q if i==L-1 else f.get(i)
        if x is None: return True
        D+=x
    return D%2==0
def shapes():
    out=[]
    for L in (20,21):
        for bits in itertools.product('01',repeat=5):
            w=['1']*L; w[0],w[1],w[9],w[-2],w[-1]=bits; w=''.join(w)
            if '000' in w: continue
            out.append(w)
    return out
SH=shapes()
def inner(w): return any(c=='0' for c in w)
def yok(Y,place):  # Y read outward: insists iff 1..1 0
    return not (Y[-1]=='0' and '0' not in Y[:-1] and place%2)
@functools.lru_cache(None)
def last_(M,ins,dep,u,how):
    """can M (first step at depth dep) and Y be joined, printed ends"""
    S=sizes(M); q=S[0]; e=(len(M)-1)&1; G=S[e]; pf=q-1-dep
    if how=='e': c=[G-1-6,G-1-7]
    if how=='d': c=[G-1,G-2]
    if how=='p': c=[0,1]
    return any(D0(M,pf,pl) and not(ins and (G-1-pl+u)%2) for pl in c)
def insists(Y): return Y[-1]=='0' and '0' not in Y[:-1]
def last(M,Y,dep,u,how): return last_(M,insists(Y),dep,u,how)
def two(M2,M3,Y,kind,off,u,how): return two_(M2,M3,insists(Y),kind,off,u,how)
def far(M,how):
    return None
def one(M,Y,u,how):
    """allowed parities of the value at B: e: depth 0,1. d,p: a generic interior depth, by parity"""
    return {b for b in (0,1) if last(M,Y,b if how=='e' else 8+b,u,how)}
@functools.lru_cache(None)
def two_(M2,M3,ins,kind,off,u,how):
    """M2 next to B. kind: how M2 is used: (near at B: 'depth'/'place'/None(interior), last step: 'far' two interior places 8,9 or 'top' depth 0,1 or 'low' place 0,1); D(M3)=off+place of M2's last step for far; else its value"""
    S=sizes(M2); e=(len(M2)-1)&1; G=S[e]; r=set()
    for b in (0,1):
        pf={'depth':S[0]-1-b,'place':b,'mid':8+b}[kind[0]]
        ok=False
        for k in (0,1):
            pl={'far':8+k,'top':G-1-k,'low':k,'zero':k}[kind[1]]
            if not D0(M2,pf,pl): continue
            if how=='e': 
                if kind[1]!='low': continue
                D=pl
            else: D=8+((pl+off)&1)
            if last_(M3,ins,D,u,how): ok=True
        if ok: r.add(b)
    return r
ys={}                       # one Y for each (insists, starts 0, starts 00, has a bare inner step): nothing else about Y enters
for w in SH: ys.setdefault((insists(w),w[:2] if w[0]=='0' else '1','0' in w[1:-1]),w)
ys=list(ys.values())
def first_ok(M):   # Lemma 1 (a): if the piece next to B starts bare there is a further bare step among the known letters (not the last step)
    if M[0]=='1': return True
    k=1 if M[1]=='1' else 2
    return '0' in M[k:17]
NEAR=len(sys.argv)>1 and sys.argv[1]=='near'      # near: (P2) for the bare inner step NEAREST to B only (the repair)
@functools.lru_cache(None)
def bare_not_at_c(pieces,cp):
    """bare inner step on this side of B, not the last step of piece cp (whose cut c decides)"""
    n=len(pieces)
    for i,w in enumerate(pieces):
        for j,c in enumerate(w):
            if c=='0' and not (i==n-1 and j==len(w)-1):
                if not (i==cp and j==len(w)-1): return True
                if NEAR: return False
    return False
def join_ok(ps): return '000' not in ''.join(ps)
bad1=collections.Counter(); bad2=collections.Counter(); ex={}; n=0
import re
@functools.lru_cache(None)
def norm(w):
    return re.sub('1{3,}',lambda m:'1^k ',w)
def note(tab,key,ps):
    k=(key,' | '.join(norm(p) for p in ps)); tab[k]+=1
for M,Y in itertools.product(SH,ys):
    if not first_ok(M) or not join_ok((M,Y)): continue
    for how in 'edp':
        for u in (0,1):
            r=one(M,Y,u,how); n+=1
            if not r: note(bad1,'M Y ('+how+')',(M,Y))
            if len(r)<2 and bare_not_at_c((M,Y),0): note(bad2,'M Y ('+how+')',(M,Y))
def inn_ok(M2): return not (M2[-1]=='0' and '0' not in M2.rstrip('0'))     # not 1^k 0, 1^k 0 0
def out_ok(M3): return not (M3[0]=='0' and '0' not in M3[1:])               # not 0 1^k
KINDS={'L2':(('place','far'),'dp'),'L4d':(('mid','top'),'dp'),'L4p':(('mid','low'),'dpe'),'L6':(('depth','far'),'dF'),'L7':(('depth','far'),'dp')}
for M2 in SH:
    if not first_ok(M2) or not inn_ok(M2): continue
    for M3 in SH:
        if not out_ok(M3) or not join_ok((M2,M3)): continue
        for Y in ys:
            if not join_ok((M3,Y)): continue
            for name,(kind,hows) in KINDS.items():
                for how in hows:
                    k2=kind; h=how
                    if how=='F': k2=(kind[0],'low'); h='e'          # L6 with D = 0 or 1
                    if name=='L4p' and how in 'dp': continue          # D is 0 or 1 there: only (e) has two values for sure
                    for off in (0,1):
                        for u in (0,1):
                            r=two(M2,M3,Y,k2,off,u,h); n+=1
                            if not r: note(bad1,name+' ('+how+')',(M2,M3,Y))
                            if len(r)<2 and bare_not_at_c((M2,M3,Y),1): note(bad2,name+' ('+how+')',(M2,M3,Y))
# left sides of W, R2, I: M1 (near value at B, far value at X'), X'; the cut M1|X' is free in W, R2 (ii), decided by c in I
for M,X in itertools.product(SH,ys):
    if not first_ok(M) or not join_ok((M,X)): continue
    for tag in ('W,R2','I'):
        if tag=='W,R2' and not (inn_ok(M) and out_ok(X)): continue
        for u in (0,1):
            S=sizes(M); e=(len(M)-1)&1; G=S[e]
            r={b for b in (0,1) if any(D0(M,b,G-1-d) and yok(X,(d+u)) for d in (6,7))}; n+=1     # inside out for I: same parities
            if not r: note(bad1,tag+' left',(M,X))
            if len(r)<2 and bare_not_at_c((M,X),0 if tag=='I' else -1): note(bad2,tag+' left',(M,X))
print(n,'cases'); print('P1 fails:',len(bad1)); [print('  ',*k,c) for k,c in sorted(bad1.items())[:60]]
print('P2 fails:',len(bad2)); [print('  ',*k,c) for k,c in sorted(bad2.items())[:90]]

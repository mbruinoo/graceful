"""Labellings of stretches with both spine ends on chosen places (what Statement D promises).
Short ones by search; long ones from short ones by the cut and the end-block tool."""
import random
from common import *
SHORT=38
WIDE=False
class Stuck(Exception): pass
_cache={}

def _direct(word,p,q,restarts):
    nodes,edges,sp=build_stretch(word,0); col=colouring(nodes,edges,sp[0])
    pins={sp[0]:p}
    if len(word)==1:
        if p!=q: return None
    else: pins[sp[-1]]=q
    c=counts(nodes,col)
    if not (0<=p<c[0] and 0<=q<c[col[sp[-1]]]): return None
    return search(nodes,edges,col,pins,restarts)

def stretch_lab(word,p,q,depth=0):
    """places (node i of build_stretch(word,0) -> place), first spine node on p, last on q"""
    key=(tuple(word),p,q)
    if key in _cache:
        if _cache[key] is None: raise Stuck(key)
        return _cache[key]
    res=_lab(word,p,q,depth)
    if res is None and depth==0:          # last resort for a request of the proof: every cut, more tries
        global WIDE
        WIDE=True; _cache.clear()
        try: res=_lab(word,p,q,1)
        finally: WIDE=False
    _cache[key]=res
    if res is None: raise Stuck((len(word),p,q))
    return res

def _lab(word,p,q,depth):
    N=size(word)
    nodes,edges,sp=build_stretch(word,0); col=colouring(nodes,edges,sp[0]); c=counts(nodes,col)
    lc=col[sp[-1]]
    if not (0<=p<c[0] and 0<=q<c[lc]): return None
    if N<=SHORT:
        r=_direct(word,p,q,6)
        if r is None and depth==0: r=_direct(word,p,q,100)     # a piece the proof itself asks for
        if r is None and depth==0: open('stuck.txt','a').write(f"{''.join(map(str,word))} {p} {q}\n")
        return r
    dp,dq=c[0]-1-p, c[lc]-1-q
    # which representation has a small end?  (reverse, turn inside out)
    forms=[]
    for rev in (False,True):
        for inv in (False,True):
            a,b=(p,q) if not inv else (dp,dq)
            if rev: a,b=b,a
            if a<=6: forms.append((a,b,rev,inv))
    random.shuffle(forms); forms.sort(key=lambda f:-f[1])   # large far place first: a cut works
    for a,b,rev,inv in forms:
        w=word[::-1] if rev else word
        r=_cut(w,a,b,depth) if b>6+0 else None
        if r is None and b<=9: r=_block(w,a,b,depth)
        if r is None and b>6: r=_block(w,a,b,depth) if b<=12 else None
        if r is None: continue
        # translate node numbers back
        nW,eW,spW=build_stretch(w,0); colW=colouring(nW,eW,spW[0]); cW=counts(nW,colW)
        if rev:
            # map letter i of w to letter L-1-i of word
            L=len(word); out={}
            off=[0]; 
            for x in word: off.append(off[-1]+NODES[x])
            offW=[0]
            for x in w: offW.append(offW[-1]+NODES[x])
            for i in range(L):
                for k in range(NODES[w[i]]): out[off[L-1-i]+k]=r[offW[i]+k]
        else: out=dict(r)
        if inv:
            for v in out: out[v]=c[col[v]]-1-out[v]
        assert out[sp[0]]==p and out[sp[-1]]==q
        return out
    if depth==0:
        r=_direct(word,p,q,200) if N<=110 else None
        if r is None: open('stuck.txt','a').write(f"{''.join(map(str,word))} {p} {q}\n")
        return r
    return None

def _cut(w,p,q,depth):
    """w = x y: y gets the upper block"""
    L=len(w); nodes,edges,sp=build_stretch(w,0); col=colouring(nodes,edges,sp[0]); lc=col[sp[-1]]
    opts=[]
    for k in range(1,L):
        sx=size(w[:k])
        if (8 if WIDE else 14)<=sx<=(56 if WIDE else 36) and size(w[k:])>=24: opts.append(k)
    random.shuffle(opts); opts.sort(key=lambda k:abs(size(w[:k])-28))
    tries=0
    for k in (opts if WIDE else opts[:5]):
        x,y=w[:k],w[k:]
        nx,ex,sx=build_stretch(x,0); cx=colouring(nx,ex,sx[0]); cnx=counts(nx,cx)
        z=cnx[cx[sx[-1]]]
        g=sum(1 for v in nx if col[v]==lc)          # x comes first, so same numbering as in w
        if q-g<0: continue
        ds=[0,1,2,3,4]; random.shuffle(ds)
        for d in ds:
            tries+=1
            if tries>(300 if WIDE else 14): return None
            lx=_direct(x,p,z-1-d,3)
            if lx is None: continue
            try: ly=stretch_lab(y,d,q-g,depth+1)
            except Stuck: continue
            off=[0,0]
            for v in nx: off[col[v]]+=1
            res=dict(lx); m=len(nx)
            for v,pl in ly.items(): res[v+m]=pl+off[col[v+m]]
            return res
    return None

def _block(w,p,q,depth):
    """w = x M y: x and y jointly on the lowest places"""
    L=len(w); nodes,edges,sp=build_stretch(w,0); col=colouring(nodes,edges,sp[0])
    def lead(seq,target):
        k=0;s=0
        while s<target: s+=NODES[seq[k]]; k+=1
        return k
    for t in range(12):
        i=lead(w,random.randint(8,20)); j=L-lead(w[::-1],random.randint(8,20))
        if j-i<1 or size(w[i:j])<24: continue
        x,M,y=w[:i],w[i:j],w[j:]
        off=[0]
        for a in w: off.append(off[-1]+NODES[a])
        xn=list(range(off[0],off[i])); yn=list(range(off[j],off[L])); both=xn+yn
        eb=[(u,v) for u,v in edges if (u<off[i] and v<off[i]) or (u>=off[j] and v>=off[j])]
        cb=counts(both,col)
        if not (p<cb[col[sp[0]]] and q<cb[col[sp[-1]]]): continue
        xe=sp[i-1]; ys=sp[j]
        lb=search(both,eb,col,{sp[0]:p,sp[-1]:q},4) if sp[0]!=sp[-1] else None
        if lb is None: continue
        a=cb[col[xe]]-1-lb[xe]; b=cb[col[ys]]-1-lb[ys]
        for P,Q in ((a-1,b),(a,b-1)):
            if P<0 or Q<0 or min(P,Q)>6: continue
            try: lm=stretch_lab(M,P,Q,depth+1)
            except Stuck: continue
            res=dict(lb)
            for v,pl in lm.items(): res[v+off[i]]=pl+cb[col[v+off[i]]]
            return res
    return None

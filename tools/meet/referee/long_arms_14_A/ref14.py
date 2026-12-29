# referee A, page 14: own build of sections 1-3 from the text; each free end is SOLVED from its boundary, then all is checked
from fractions import Fraction as Q
import random, sys
w=Q(1); Wb=4*w; m=Q(7,5)*w; M=Q(7,5)*Wb
MN=w/3+w/20; MU=w/20
F='free'
import itertools
_C=itertools.count()
class L:
    def __init__(s): s.order=[]; s.len={}; s.edges=[]; s.root=None; s.n=0
    def blk(s,l,junc=False):
        k=next(_C); s.len[k]=(l,junc); return k
def whole(s):
    g=L(); a=g.blk(s); g.order=[a]; g.root=a; return g
# an edge: [after-block, (block,offset|F), (block,offset|F)]
def two(s,t):
    g=L(); A=g.blk(t); C=g.blk(s-t); g.order=[A,C]; g.root=A
    g.edges=[[A,(A,0),(C,F)]] if t<s/2 else [[A,(C,s-t),(A,F)]]
    return g
def three(s,t,a):
    g=L(); p2=g.blk(t-a); p0=g.blk(a); p1=g.blk(s-t); g.order=[p2,p0,p1]; g.root=p0
    g.edges=[[p0,(p0,0),(p1,F)],[p2,(p1,0),(p2,F)]]; return g
def shape(s,t,sig,a=M):
    "section 1: list of names of shapes allowed for t"
    out=[]
    if t==s and not sig: out.append(whole(s))
    if a<=t<=(s-sig-a)/2: out.append(two(s,t))
    if (s+a)/2<=t<=s-(Wb+sig+a if sig else a): out.append(two(s,t))
    lo=3*a+Wb+sig if sig else 3*a; hi=s-2*a-Wb-sig if sig else s-2*a
    if lo<=t<=hi: out.append(three(s,t,a))
    return out
def merge(*gs):
    g=L()
    for h in gs: g.len.update(h.len); g.edges+= [list(e) for e in h.edges]
    return g
def insert(order,edges,X,chain):
    i=order.index(X); 
    for e in edges:
        if e[0]==X: e[0]=chain[-1]
    return order[:i+1]+chain+order[i+1:]
def join(P,Fb,wp,above):
    g=merge(P,Fb); A=P.root; u=('u',wp,above,A); R=('R',wp,above,A); g.len[u]=(0,True); g.len[R]=(wp,False)
    po=insert(P.order,g.edges,A,[u,R])
    g.order=po+Fb.order if above else Fb.order+po
    g.edges+=[[A,(A,P.len[A][0]),(u,0)],[u,(u,0),(R,0)]]
    g.edges.append([po[-1] if above else Fb.order[-1],(u,0),(Fb.root,F)])
    g.root=R; return g
def inside(B,S,wp):
    g=merge(B,S); A=S.root; u=('uN',); R=('RN',); g.len[u]=(0,True); g.len[R]=(wp,False)
    i=S.order.index(A); chain=S.order[:i+1]+[u,R]+S.order[i+1:]
    Sedges=g.edges[len(B.edges):]
    for e in Sedges:
        if e[0]==A: e[0]=R
    Bedges=g.edges[:len(B.edges)]
    order=insert(B.order,Bedges,B.root,chain)
    g.order=order; g.edges+=[[A,(A,S.len[A][0]),(u,0)],[u,(u,0),(R,0)],[B.root,(u,0),(B.root,F)]]
    g.root=R; return g
def check(g,z,total,mm=MN,why=False):
    pos={}; x=Q(0); idx={}
    for i,k in enumerate(g.order): pos[k]=x; idx[k]=i; x+=g.len[k][0]
    def bad(r): return r if why else False
    if x!=total or len(g.order)!=len(g.len): return bad('total')
    r=g.root
    if pos[r]+g.len[r][0]!=z: return bad('rootpos %s'%(pos[r]+g.len[r][0]))
    if sorted(map(str,[e[0] for e in g.edges]))!=sorted(map(str,g.order[:-1])): return bad('bijection')
    used={}
    for k in g.order:
        if not g.len[k][1] and g.len[k][0]<MU: return bad('short piece')
    for aft,p,q in g.edges:
        i=idx[aft]; b=pos[aft]+g.len[aft][0]
        a,c=idx[p[0]],idx[q[0]]
        if not min(a,c)<=i<max(a,c): return bad('not crossing')
        pts=[None if o==F else pos[k]+o for k,o in (p,q)]
        kinds=[o if o==F else 'pin' for k,o in (p,q)]
        for (k,o) in (p,q):
            if o!=F and not g.len[k][1]:
                if o not in (0,g.len[k][0]): return bad('pin')
                used.setdefault(k,[]).append('b' if o==0 else 't')
        if F in kinds:
            if kinds.count(F)>1: return bad('2free')
            j=kinds.index(F); k=(p,q)[j][0]
            f=2*b-pts[1-j]-pos[k]
            if not mm<=f<=g.len[k][0]-mm: return bad('depth %s %s'%(f,g.len[k][0]))
            used.setdefault(k,[]).append('f')
        else:
            if pts[0]+pts[1]!=2*b: return bad('halfway')
            if abs(a-c)!=1: return bad('(b)')
            if not (g.len[p[0]][1] or g.len[q[0]][1]): return bad('(b)j')
    used.setdefault(r,[]).append('t')
    for k,v in used.items():
        if v.count('f')>1 or len(v)>2 or (len(v)==2 and 'f' not in v and set(v)!={'b','t'}): return bad('(c) %s'%v)
    ir=idx[r]
    if ir<len(g.order)-1:
        for aft,p,q in g.edges:
            a,c=idx[p[0]],idx[q[0]]
            if min(a,c)<=ir<max(a,c) and F not in (p[1],q[1]): return bad('(a)')
    return True

def bees(X,Y,z,sig):
    D=X-Y; low=Wb+M
    rows=[('b1',Y,X,False,X+Wb+M,X+Y-sig-M),('b2',Y,X,True,low,Y-sig-M),
          ('b3',X,Y,True,D+2*Wb+sig+M,X-sig-M),('b4',X,Y,False,Y+Wb+M,2*Y+Wb-M)]
    if not sig: rows.append(('pt',Y,X,False,X+Y+Wb,X+Y+Wb))
    for name,P,Fs,ab,lo,hi in rows:
        if lo<=z<=hi:
            t=z-Wb if ab else z-Wb-Fs
            for Pg in shape(P,t,sig):
                yield name,join(Pg,whole(Fs),Wb,ab)
def builds(X,Y,S,z,wp):
    B=X+Y+Wb; sig=S+wp
    for ts in (m,Q(2),Q(3)):
        for nm,Bg in bees(X,Y,z-ts-wp,sig):
            yield 'in-'+nm, inside(Bg,two(S,ts),wp)
    for nm,Bg in bees(X,Y,z-wp,0):
        yield 'R3-'+nm, join(Bg,whole(S),wp,True)
    t=z-B-wp
    if m<=t<=S-m:
        Ss=shape(S,t,0,m)
        zbs=[B] if t<=Q(13,5) else [B-t+m,B-t+Wb/2,B-t+Wb-m]
        for zb in zbs:
            for Sg in Ss:
                for nm,Bg in bees(X,Y,zb,0):
                    yield 'R4-'+nm, join(Sg,Bg,wp,False) 
def windows(X,Y,S):
    B=X+Y+Wb
    return [(B-S-8,B-S+4),(B-12,B+12)]
def covered(X,Y,S,z,wp,stats,drop=None):
    B=X+Y+Wb; total=B+S+wp; errs=[]
    for nm,g in builds(X,Y,S,z,wp):
        if drop and nm.startswith(drop): continue
        r=check(g,z,total,why=True)
        if r is True: stats[nm]=stats.get(nm,0)+1; return True
        stats.setdefault('rejected',[]).append((nm,r,float(z))) if len(stats.get('rejected',[]))<50000 else None
    return False
def zlist(X,Y,S,wp,rng,n):
    B=X+Y+Wb; total=B+S+wp; e=Q(1,1000); D=X-Y; sig=S+wp
    pts=[12,total-2,B-S-8,B-S+4,B-12,B+12]
    for c in (0,X,Y,B,S,D,2*Y,X+Y): 
        for s in (-S,0,S,sig,-sig):
            for k in (-12,-9.6,-8,-7,-5.6,-4,-2,0,1,2,4,8,9.6,12,16,17,20,24):
                pts.append(c+s+Q(str(k)))
    # midpoints of the pieces' holes
    for P in (X,Y):
        for off in (Wb, Y+Wb, X+Wb):
            for k in range(-6,7): pts.append(off+P/2+k*(sig+M)/8)
    pts+= [Q(rng.randrange(12000,int(total-2)*1000),1000) for _ in range(n)]
    out=[]
    for p in pts:
        for z in (p-e,p,p+e):
            if 12<=z<=total-2 and not any(a<z<b for a,b in windows(X,Y,S)): out.append(z)
    return out
def run(sizes,wp=w,n=200,drop=None,seed=1,label=''):
    rng=random.Random(seed); asked=0; miss=[]; st={}
    for X,Y,S in sizes:
        for z in zlist(X,Y,S,wp,rng,n):
            asked+=1
            if not covered(X,Y,S,z,wp,st,drop): miss.append((X,Y,S,z))
    rows={}
    for k,v in st.items():
        if k!='rejected': rows[k]=v
    print(label,'asked',asked,'missed',len(miss),'rows',rows,'rejected',len(st.get('rejected',[])))
    for X,Y,S,z in miss[:4]: print('    miss X,Y,S,z,|B|:',float(X),float(Y),float(S),float(z),float(X+Y+4))
    if st.get('rejected'): print('    first rejections',st['rejected'][:3])
def extreme():
    out=[]
    for S in (16,17,40,500,100000):
        for Y in (4*S+100, 4*S+101, 10*S+100, 1000*S):
            for D in (2*S+24, Y-2*S-24):
                out.append((Q(Y+D),Q(Y),Q(S)))
    return out
def rnd(n,seed):
    rng=random.Random(seed); o=[]
    for _ in range(n):
        S=Q(rng.randrange(1600,200000),100); Y=4*S+100+Q(rng.randrange(0,int(100*S)*30),100)
        D=2*S+24+(Y-4*S-48)*Q(rng.randrange(0,1001),1000); o.append((Y+D,Y,S))
    return o

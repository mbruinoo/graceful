"""Reader B, INNER: checks the size certificates in exact rational arithmetic. No search, no linear program, no floating point.
A line of the file is one region of (nodes of v's side before v's step)/t, and a tree: at a node an option of the table; if all its conditions held we would be done, so one fails: one branch each;
at a leaf multipliers >= 0 that combine true hypotheses and the failed conditions into: (every coefficient <= 0) + (negative constant) >= 0, impossible.
Conditions come from table.py, the hypotheses from the names in the file; the rows written in the file are used only to find which branch belongs to which condition.
Also checked: the regions cover everything, each hypothesis is one that is true (order of the two cuts proved for the whole region).   usage: verify.py FILES.gz"""
import sys,gzip,json,math,functools
from fractions import Fraction as Fr
from gmpy2 import mpq as Q
import table
A_B=dict(I=(14,14,19,23),S=(14,14,19,23),L6=(14,14,19,23),L7=(14,14,19,23),L1=(13,13,15,23),L4=(13,13,15,23),L2=(17,17,19,29),W=(17,17,19,29),R2=(16,16,20,28),L0=(11,18,15,21))    # section 5: steps of B before and after v's step, nodes on R and on O
ORIENT="'"
class F(dict):                       # linear form. keys: 't', '1', a variable name, ('n',i) a bounded whole number, ('B',s,part)
    def __add__(a,b):
        r=F(a); b=b if isinstance(b,F) else F({'1':Q(b)})
        for k,c in b.items(): r[k]=r.get(k,0)+c
        return r
    __radd__=__add__
    def __mul__(a,c): return F({k:Q(c)*v for k,v in a.items()})
    def __neg__(a): return a*-1
    def __sub__(a,b): return a+(b*-1 if isinstance(b,F) else -Q(b))
    def __rsub__(a,b): return (-a)+b
def v(n): return F({n:Q(1)})
BND=[]
def some(lo,hi): BND.append((Q(lo),Q(hi))); return F({('n',len(BND)-1):Q(1)})
@functools.lru_cache(None)
def boxmin(lay,s,cg,ch,cw):          # least cg*g+ch*h+cw*w: g, h nodes of B on side s before, after v's step, w those of the step itself
    a,z,r,o=A_B[lay]; top=(r,o)[s]
    def lo(w):
        best=None; T=top-w
        for g in range(0,min(a,T)+1):          # a step has at most one node on a given side
            h=min(z,T-g) if ch<0 else 0; x=cg*g+ch*h+cw*w; best=x if best is None or x<best else best
        return best
    return min(lo(w) for w in ((1,) if s==0 else (0,1)))
def least(f):                        # (coefficient of t, variables, least value of the rest)
    t=f.get('t',Q(0)); lp={}; m=Q(0); box={}
    for k,c in f.items():
        if c==0 or k=='t': continue
        if k=='1': m+=c
        elif isinstance(k,str): lp[k]=c
        elif k[0]=='n': m+=min(c*BND[k[1]][0],c*BND[k[1]][1])
        else: box.setdefault(k[1:3],{})[k[3]]=c
    for (lay,s),c in box.items(): m+=boxmin(lay,s,c.get('g',Q(0)),c.get('h',Q(0)),c.get('w',Q(0)))
    return t,lp,m
class Region:
    def __init__(s,rec):
        BND.clear(); s.rec=rec; s.T=Q(rec['T']); g=rec['region']; s.kind=g[0]; q=[None if a is None else Q(a) for a in g[1:]]
        XR,XO,Rt,YO=map(v,('XR','XO','Rt','YO')); s.X=[XR,XO]; s.Y=[Rt-XR-1,YO]; t=v('t'); s.t=t; nu=Q(rec['NMIN'],rec['UP']) if rec['UP'] else Q(3)     # n >= 3t always: R >= 2t+1, O >= (R-1)/2 >= t
        z=[F(),F()]
        def st(a,b): d=[b[i]-a[i] for i in (0,1)]; return [d[0]*2+1-d[1],d[1]*2+1-d[0]]
        s.st=st; s.zero=z; hyp=st(z,s.X)+st(z,s.Y)+[Rt-t*2-1,XR+XO+s.Y[0]+YO+2-t*nu]
        if s.kind=='s': s.N,s.k=int(q[0]),int(q[1]); s.xr=(Q(s.k,s.N),Q(s.k+1,s.N)); s.yr=(max(Q(1),2-s.xr[1]),None); hyp+=[XR-t*s.xr[0],t*s.xr[1]-XR]        # Y_R = R - 1 - X_R >= 2t - X_R
        else:
            s.xr,s.yr=(q[0],q[1]),(q[2],q[3])
            for P,(lo,hi) in ((s.X,s.xr),(s.Y,s.yr)): hyp+=[P[0]-t*lo]+([t*hi-P[0]] if hi is not None else [])
        s.hyp=[s.true(h) for h in hyp]; s.cuts={}; s.fl={}
    def true(s,f): t,lp,m=least(-f); return {k:-c for k,c in lp.items()},-t+max(-m,Q(0))/s.T      # f >= 0 holds; variables in units of t; right for every t >= T
    def failed(s,f): t,lp,m=least(f); return lp,t+min(m+1,Q(0))/s.T                              # f is a whole number < 0
    # a cut: (nodes on R from v's step, nodes on O, same thing as a real number: (a, b_x, b_y): the number on R is the whole part of a t + b_x X_R + b_y Y_R). It is the FIRST cut with that number on R.
    KAP=[Q(a,100) for a in (98,96,95,90,85,80,75,70,60,50,40,30)]
    def part(s,a):                   # whole part of a t
        a=Q(a)
        if a not in s.fl: s.fl[a]=s.t*a-(some(0,1) if a.denominator!=1 else 0)
        return s.fl[a]
    def cut(s,name):
        if name=='v': return s.zero,'?',(Q(0),0,0)
        if name in s.cuts: return s.cuts[name]
        side=name[0]; P=s.X if side=='G' else s.Y; ix=(1,0) if side=='G' else (0,1); r=name[1:]
        if s.kind=='s':
            if side=='G': i=int(r); real=(Q(i,s.N),0,0); n=s.part(real[0]); assert 0<i<=s.k
            else:
                i,w=map(int,r.split(',')); real=(Q(i,s.N)+w,-w,0); n=s.part(Q(i,s.N))+(s.t-s.X[0] if w else 0); assert (i,w)!=(0,0)
        elif r=='1': real=(Q(1),0,0); n=s.t; 
        else:
            K=s.KAP[int(r[1:])]; keep=s.part(K)
            if r[0]=='s': real=(1-K,0,0); n=s.t-keep; up=True          # t - [Kt] is the whole part of t - Kt, plus 1 perhaps: see order()
            else: real=(-K,)+ix; n=P[0]-keep
        s.cuts[name]=([n,v(name)],side,real); return s.cuts[name]
    def end(s,side): return (s.X,side,(Q(0),1,0)) if side=='G' else (s.Y,side,(Q(0),0,1))
    def order(s,a,b):                # is the number on R at cut a at most the one at cut b, everywhere in the region?
        """all cuts of one region round the same way in t (slabs: down; rectangles: t - [Kt] and P - [Kt] both up; whole numbers t, X_R, Y_R do not matter), so comparing the real numbers is enough"""
        d=[b[2][i]-a[2][i] for i in range(3)]; low=d[0]; 
        for c,(lo,hi) in ((d[1],s.xr),(d[2],s.yr)):
            if c>0: low+=c*lo
            elif c<0:
                if hi is None: return False
                low+=c*hi
        return low>=0
    def hypothesis(s,h):
        if h[0]=='b': return s.hyp[h[1]]
        if h[0]=='p': _,a,b,w,_c=h; A=s.cut(a); 
        else:                        # 'x': cut a_j against the cut at t, in the order that is certain
            _,a,b,w=h; A,B=s.cut(a),s.cut(b)
            if not s.order(A,B): A,B=B,A
            assert s.order(A,B); return s.true(s.st(A[0],B[0])[w])
        if b=='end': side=A[1] if A[1]!='?' else 'G' if s.chainside(h[4])=='G' else 'H'; B=s.end(side)
        else: B=s.cut(b); side=B[1]
        assert A[1] in ('?',side) and s.order(A,B),h; return s.true(s.st(A[0],B[0])[w])
    def chainside(s,c): return 'HG'[c] if s.kind=='s' else 'GGHH'[c]
    def shifted(s,P,dr):             # the cut with dr more nodes on R than the first cut P: j more steps' worth on R bring 0 to 2j+1 nodes on O
        _,_,lo=least(dr); _,_,hi=least(-dr); hi=-hi; assert not any(isinstance(k,str) and k!='1' for k in dr)
        return [P[0]+dr,P[1]+some(-(2*-lo+1) if lo<0 else 0,2*hi+1 if hi>=0 else 0)]
    def option(s,name):
        """'LAY[mirror] tag+option' -> its conditions, from section 3 and the cuts of section 6"""
        lay,rest=name.split(' '); mir=lay.endswith("'"); lay=lay.rstrip("'"); left,right=(s.Y,s.X) if mir else (s.X,s.Y); cl,cr=('H','G') if mir else ('G','H')
        box=lambda p: [F({('B',lay,i,p):Q(1)}) for i in (0,1)]; g,h,w=box('g'),box('h'),box('w'); add=lambda *a:[sum((q[i] for q in a[1:]),a[0][i]) for i in (0,1)]; dif=lambda a,b:[a[i]-b[i] for i in (0,1)]
        c=some(7,10); P={'B':add(g,w,h)}; z=[some(0,A_B[lay][2]-1),some(0,A_B[lay][3]-1)]
        num=''
        if lay in('L2','L4','L6','L7') or (lay=='W' and s.kind=='s'):
            while rest[0].isdigit(): num+=rest[0]; rest=rest[1:]
            if lay=='W': num,rest=num[:-2],num[-2:]+rest              # W: option names start with two sides
        if s.kind=='b' and lay in('W','R2'):
            while rest[0].isdigit(): num+=rest[0]; rest=rest[1:]
            k=2 if lay=='W' else 1; num,rest=num[:-k],num[-k:]+rest
        if s.kind=='s':
            assert not mir; N=s.N; C=lambda i,w: s.cut('H%d,%d'%(i,w))[0]
            if lay in('S','L1','L4','L7'): q=s.shifted(C(0,1),g[0]+h[0]-c)                        # t = x + m (+ n) + c
            if lay in('L0','L6'): q=s.shifted(C(N,0),h[0]-c)                                      # t = m (+ n) + c
            if lay in('S','L1','L0'): P.update(X=dif(s.X,g),M=dif(q,h),Y=dif(s.Y,q))
            if lay in('L4','L6','L7'): i=int(num); assert i>=1; u=s.shifted(C(i,0),some(0,6)); P.update(X=dif(s.X,g),M=dif(u,h),N=dif(q,u),Y=dif(s.Y,q))
            if lay=='L2': i=int(num); d=some(0,6); u=s.shifted(C(i,0),d); q=s.shifted(C(i,1),d+g[0]-c); P.update(X=dif(s.X,g),M=dif(u,h),N=dif(q,u),Y=dif(s.Y,q))          # t = x + n + c
            if lay=='W': i=int(num); d=some(0,6); u=s.shifted(s.cut('G%d'%i)[0],d); q=s.shifted(C(i,1),d+h[0]-c); P.update(X=dif(s.X,u),M=dif(u,g),N=dif(q,h),Y=dif(s.Y,q))      # t = x' + n + c
        else:
            if lay=='I': u=s.shifted(s.cut(cl+'1')[0],g[0]-c); P.update(X=dif(left,u),M=dif(u,g),Y=dif(right,h))
            elif lay=='L0': q=s.shifted(s.cut(cr+'1')[0],h[0]-c); P.update(X=dif(left,g),M=dif(q,h),Y=dif(right,q))
            else: d=some(0,6); u=s.shifted(s.cut(cl+'k'+num)[0],-d); q=s.shifted(s.cut(cr+'s'+num)[0],h[0]-c-d); P.update(X=dif(left,u),M=dif(u,g),N=dif(q,h),Y=dif(right,q))
        def mu(m): return F(m[0]+m[1])*Q(26,100)-3
        for nm,cs in table.options(lay,P,z,mu,some(0,1)):
            if nm==rest: return [s.failed(f if isinstance(f,F) else F({'1':Q(f)})) for f in cs]
        raise KeyError((name,rest))
    def check(s):
        rows={int(i):({k:Q(c) for k,c in r[0].items()},Q(r[1])) for i,r in s.rec['rows'].items()}; nxt=sorted(rows); tree=s.rec['tree']; own={}
        def lead(lp,k):              # is the condition (lp,k) impossible to satisfy as "fails"? (every coefficient >= 0 and constant > 0: it cannot fail)
            return k>0 and all(c>=0 for c in lp.values())
        def branches(j):
            if j not in own:
                nm,a=s.rec['options'][str(j)]; mine=s.option(nm); r={}
                for lp,k in mine:
                    if lead(lp,k): continue
                    i=a; hit=None
                    while i in rows:
                        if rows[i][0]==lp and rows[i][1]<=k: hit=i; break
                        i+=1
                    assert hit is not None,('no branch for a condition',nm,lp,k); r[hit]=(lp,min(k,r[hit][1]) if hit in r else k)      # equal linear parts: keep the weaker
                own[j]=(a,r)
            return own[j]
        leaves=0; seen=s.seen=set(); todo=[(0,{})]
        while todo:
            me,br=todo.pop(); assert me not in seen; seen.add(me); n=tree[me]
            if n[0]=='o':
                a,r=branches(n[1])
                for hit,row in r.items():                    # every condition of mine that can fail has its branch
                    d=dict(br); d[hit]=row; todo.append((n[2][hit-a],d))
            else:
                co={}; k=Q(0)
                for h in n[1]:
                    w=Q(h[-1]); assert w>=0; lp,c=s.hypothesis(h[:-1] if h[0]!='b' else h); k+=w*c
                    for q,x in lp.items(): co[q]=co.get(q,0)+w*x
                for i,x in n[2]:
                    w=Q(x); assert w>=0 and i in br,('failed condition not on the branch',i); lp,c=br[i]; k-=w*c
                    for q,y in lp.items(): co[q]=co.get(q,0)-w*y
                assert k<0 and all(c<=0 for c in co.values()),('leaf does not close',k,co); leaves+=1
        return leaves
def covered(regs):
    """slabs: [0, 0.95]; rectangles: every (x,y) with x, y >= 0.95 that is not in [0.95,1) x [0.95,1) (there R < 2t+1)"""
    S=sorted((Fr(int(a),int(n)),Fr(int(a)+1,int(n))) for k,n,a in (r for r in regs if r[0]=='s')); x=Fr(0)
    for lo,hi in S: 
        if lo>x: return False
        x=max(x,hi)
    if x<Fr(19,20): return False
    B=[[None if q is None else Fr(q) for q in r[1:]] for r in regs if r[0]=='b']; big=Fr(10**9); B=[(a,b or big,c,d or big) for a,b,c,d in B]
    xs=sorted({Fr(19,20),Fr(1)}|{q for r in B for q in r[:2]}); ys=sorted({Fr(19,20),Fr(1)}|{q for r in B for q in r[2:]})
    return all((a<1 and c<1) or any(r[0]<=a and b<=r[1] and r[2]<=c and d<=r[3] for r in B) for a,b in zip(xs,xs[1:]) for c,d in zip(ys,ys[1:]))
def one(line): r=json.loads(line); return r['region'],(r['T'],r['UP'],r['NMIN']),Region(r).check()
if __name__=='__main__':
    import concurrent.futures as cf,os
    with cf.ProcessPoolExecutor(int(os.environ.get('P','4'))) as ex:
        for f in sys.argv[1:]:
            regs=[];lv=0;par=set()
            for g,p,n in ex.map(one,gzip.open(f,'rt')): regs.append(g); par.add(p); lv+=n
            assert len(par)==1 and covered(regs); T,U,n=par.pop(); print('t >= %d%s, n >= %d: %d regions cover everything, %d leaves, all exact'%(T,' and < %d'%U if U else '',n,len(regs),lv),flush=True)

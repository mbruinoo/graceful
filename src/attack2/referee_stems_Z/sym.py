# Symbolic tiling certificate. Affine a*v+b as tuples.
from zp import EVEN,ODD
import itertools
def add(p,q): return (p[0]+q[0],p[1]+q[1])
def sub(p,q): return (p[0]-q[0],p[1]-q[1])
def sc(p,c): return (p[0]*c,p[1]*c)
def cst(c): return (0,c)
def sh(p,c): return (p[0],p[1]+c)
def fmt(p):
    a,b=p
    s=''
    if a: s+=('' if a==1 else '-' if a==-1 else str(a))+'v'
    if b or not a: s+=('+' if b>0 and a else '')+str(b)
    return s
def nonneg(p,v0): return p[1]+p[0]*v0>=0 and p[0]>=0   # >=0 for all v>=v0
def tile(ivs, target, v0, name):
    """ivs: list of (lo,hi,label); target: list of (lo,hi) disjoint intervals in increasing order separated by gaps.
    Certificate: sort intervals at v0, adjacent hi+1==lo' identically, or gap equals target gap identically (the gap interval = a target hole); each interval nonempty for all v>=v0."""
    ok=True
    f=lambda p:p[0]*v0+p[1]
    ivs=sorted(ivs,key=lambda t:(f(t[0]),f(t[1])))
    # sort order must be stable for all v>=v0 : checked via nonneg(lo'-lo) for adjacent
    # build covering: expected = union of target intervals
    # holes: between target intervals
    holes=[(sh(target[i][1],1),sh(target[i+1][0],-1)) for i in range(len(target)-1)]
    cur=sub(target[0][0],cst(1))  # last covered
    hole_used=[]
    out=[]
    for lo,hi,lab in ivs:
        if not nonneg(sh(sub(hi,lo),1),v0): ok=False; out.append(('EMPTY-possible',lab,fmt(lo),fmt(hi)))
        nxt=sh(cur,1)
        if lo==nxt: pass
        else:
            # maybe jump a hole
            jumped=False
            for (hl,hh) in holes:
                if hl==nxt and sh(hh,1)==lo: jumped=True; hole_used.append((hl,hh))
            if not jumped: ok=False; out.append(('GAP/OVERLAP before',lab,'expected lo '+fmt(nxt),'got '+fmt(lo)))
        cur=hi
    if cur!=target[-1][1]: ok=False; out.append(('END',fmt(cur),fmt(target[-1][1])))
    if len(hole_used)!=len(holes): ok=False; out.append(('holes unused',))
    # ordering stable: adjacent lo' - lo >= 0 and hi - lo ok already implies consecutive chain order; chain identity forces lo' = hi+1 > lo
    return ok,out

def analyze(T,par,v0):
    if par=='even': k=(8,-2); N=(6,0)
    else: k=(8,2); N=(6,3)
    rows=[]
    for lo,hi,d in T: rows.append((lo,hi,d))
    # hubs
    hubs=[(lo,hi,'r%d'%i) for i,(lo,hi,d) in enumerate(rows)]
    tgt_h=[(cst(1),sh(k,-2))]
    # leaves
    leaves=[(add(lo,d),add(hi,d),'r%d'%i) for i,(lo,hi,d) in enumerate(rows)]
    half=(k[0]//2,k[1]//2)
    tgt_l=[(cst(0),cst(0)),(cst(2),sh(half,-1)),(sh(half,1),sh(k,-1))]
    # sums, odd rows halved: s=2i+d -> t=(s+1)/2 = i+(d+1)/2 ; skip the even-d row
    sums=[]; even_rows=[]
    for i,(lo,hi,d) in enumerate(rows):
        if d[1]%2==0 and d[0]%2==0 and d!=(0,0) and (d[0]%2==0) and (d[1]%2==0):
            even_rows.append((i,lo,hi,d)); continue
        dd=((d[0]),(d[1]+1))  # d+1 even
        assert dd[0]%2==0 and dd[1]%2==0
        sums.append((add(lo,(dd[0]//2,dd[1]//2)),add(hi,(dd[0]//2,dd[1]//2)),'r%d'%i))
    # target halved: odd s in {1} U [5,2k-3]\{3k/2+4} -> t in {1} U [3,k-1] \ {3k/4+5/2}
    hole=(3*k[0]//4, (3*k[1]+10)//4); assert (3*k[1]+10)%4==0 and (3*k[0])%4==0
    tgt_s=[(cst(1),cst(1)),(cst(3),sh(hole,-1)),(sh(hole,1),sh(k,-1))]
    res={}
    res['hubs']=tile(hubs,tgt_h,v0,'h')
    res['leaves']=tile(leaves,tgt_l,v0,'l')
    res['sums']=tile(sums,tgt_s,v0,'s')
    # even row sum check: 2i+d == k+6
    ok_even=len(even_rows)==1 and sub(add(sc(even_rows[0][1],2),even_rows[0][3]),(k[0],k[1]+6))==(0,0) and even_rows[0][1]==even_rows[0][2]
    res['evenrow']=(ok_even,[(even_rows[0][0],fmt(add(sc(even_rows[0][1],2),even_rows[0][3])),fmt(sh(k,6)))])
    return res,hole,rows
for par,T in (('even',EVEN),('odd',ODD)):
    for v0 in ((3,4,5,6) if par=='even' else (5,6,7,8)):
        res,hole,rows=analyze(T,par,v0)
        print(par,'v0=',v0,{a:b[0] for a,b in res.items()})
        if v0 in (4,7):
            for a,b in res.items(): 
                if not b[0]: print('  ',a,b[1])

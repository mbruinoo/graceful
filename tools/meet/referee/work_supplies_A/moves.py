"""Referee A, supplies, Lemma 2. Own derivation: densities are piecewise linear in exact fractions.
Each law below is obtained from the density of t (2(1-t)) by the change of variables, not from any table."""
from fractions import Fraction as Q
def dens_abs(a,b,x):
    """density at x>0 of |a+b t|, t of density 2(1-t) on [0,1], generic x"""
    s=Q(0)
    for y in {x,-x}:
        t=(y-a)/b
        if 0<t<1: s+=2*(1-t)/abs(b)
    return s
F=lambda x:2*x-1
G=lambda x:4*max(F(x),Q(0))-1
xs=[Q(2*i+1,2002) for i in range(1001)]           # never a breakpoint
MV={'U':((0,1),(0,Q(1,2))),'u':((1,-1),(1,-Q(1,2))),'V':((0,Q(3,4)),(0,Q(1,4)))}
def gains(m,x):
    (a,b),(c,d)=MV[m]
    new=dens_abs(1-a-c,-b-d,x)
    return (new-dens_abs(1-2*a,-2*b,x), new-dens_abs(1-2*c,-2*d,x),
            dens_abs(c,d,x)-dens_abs(a,b,x), dens_abs(a,b,x)-dens_abs(c,d,x))
T={'U':lambda f,g:(g/9,g/9-f,g-3*f,3*f-g),'u':lambda f,g:(g/9,g/9-f,g-f,f-g),'V':lambda f,g:(f-g/9,f-g,None,None)}
g0={m:[gains(m,x) for x in xs] for m in MV}
for m in MV:
    for x,got in zip(xs,g0[m]):
        for p,q in zip(got,T[m](F(x),G(x))): assert q is None or p==q,(m,x)
print('table of moves: all 10 entries exact at',len(xs),'lengths')
# recipes: list of (move, mass, who first, who second); who = 'x' or 'l'
def recipe(ty,d):
    if ty=='I': return [('V',d+1,'x','l'),('U',d+9,'x','l')]
    if ty=='III': return [('V',d+10,'l','l'),('u',10,'x','l')]
    if d<=9: return [('U',d+9,'x','l'),('u',9-d,'l','x')]
    return [('V',d-9,'x','x'),('U',10*d,'x','l')]
def check(ty,d,pts):
    con={'I':(0,0),'III':(1,0),'II':(0,1)}[ty]; deg={'x':(d,con[0]),'l':(0 if ty=='II' else 1,con[1])}
    k=None
    for i in pts:
        x=xs[i]; s=Q(0)
        for m,w,a,b in recipe(ty,d):
            g=g0[m][i]; s+=w*(deg[a][0]*g[0]+deg[a][1]*g[2]+deg[b][0]*g[1]+deg[b][1]*g[3])
        r=s/F(x) if F(x) else None
        if r is None: assert s==0; continue
        assert k is None or r==k,(ty,d,x); k=r
    mx=sum(w*((a=='x')+(b=='x')) for m,w,a,b in recipe(ty,d)); ml=sum(w*((a=='l')+(b=='l')) for m,w,a,b in recipe(ty,d))
    assert all(w>=0 for _,w,_,_ in recipe(ty,d)) and k>0
    return k,Q(d*mx)/k,Q(ml)/k
if __name__=='__main__':
    for ty,lo in (('I',3),('III',1),('II',2)):
        b1=b2=0
        for d in list(range(lo,61))+[10**3,10**6]:
            k,p,q=check(ty,d,range(0,1001,1 if d<25 else 37)); b1=max(b1,p); b2=max(b2,q)
            form={'I':d*d+d-8,'III':2*d,'II':d*d-5*d+18 if d<=9 else 2*d*d+12*d}[ty]; assert k==form
        print(ty,'pointwise multiple of F at every length tested; max d*mass/kappa',float(b1),'max leaf mass/kappa',float(b2))
    print('type I recipe at d=2 gives',2*2+2-8,'(so d>=3 is needed)')

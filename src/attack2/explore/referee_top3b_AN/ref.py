import sys
sys.dont_write_bytecode=True
def check(legs,m):
    k=len(legs)
    labs=sorted(x for t in legs for x in t)
    if labs!=list(range(m+1,m+3*k+1)): return "labels"
    L=[]
    for a,b,c in legs:
        l=(a,abs(a-b),abs(b-c))
        if not(l[0]>l[1]>l[2]): return "order"
        L+=l
    if sorted(L)!=list(range(m+1,m+3*k+1)): return "lengths"
    return None
def L6(m):
    r=[(5*m+14+2*i,m+2+i,4*m+8-i) for i in range(1,m+1)]
    r+=[(5*m+13+2*i,2*m+4+i,5*m+13-i) for i in range(1,m+2)]
    r+=[(4*m+11,3*m+6,2*m+3),(7*m+16,4*m+10,5*m+14),(5*m+13,m+1,4*m+9),(7*m+17,4*m+8,3*m+7),(7*m+18,2*m+4,m+2)]
    return r
def L8(m):
    r=[(5*m+19+2*i,2*m+6+i,5*m+15-i) for i in range(1,m+1)]
    r+=[(5*m+16+2*i,m+2+i,4*m+10-i) for i in range(1,m+3)]
    r+=[(7*m+22,4*m+12,5*m+19),(7*m+23,4*m+11,5*m+16),(5*m+17,2*m+6,3*m+7),(7*m+21,4*m+13,5*m+15),(4*m+14,m+1,4*m+10),(7*m+24,2*m+5,m+2)]
    return r
bad=0
for m in range(0,401):
    for f,k in((L6,2*m+6),(L8,2*m+8)):
        b=f(m)
        e=check(b,m)
        if e or len(b)!=k: bad+=1;print("FAIL",f.__name__,m,e,len(b),k)
print("L6/L8 m<=400 fails:",bad)
# fattening
def fatten(legs,mu,h):
    w=2*h+1
    d=lambda i:i  # delta
    out=[]
    # delta(i): map used in Theorem 13: for leg (x1,x2,x3) and i in[-h,h]: (w x1+i, w x2+delta(i), w x3+delta^2(i))
    return None

# ---------- symbolic tiling check of the written interval argument ----------
import sympy as sp
M=sp.symbols('m',integer=True,nonnegative=True)
def tiling(runs,lo,hi):
    # runs: list of (lo,hi) in the order claimed; verify adjacency symbolically and nonneg size
    cur=lo
    ok=True
    for (a,b) in runs:
        if sp.simplify(a-cur)!=0: ok=False;print("  gap/overlap at",a,"expected",cur)
        if sp.simplify(sp.expand(b-a+1)).subs(M,0)<0: ok=False;print("  negative size",a,b)
        # size must be >=0 for all m>=0: check coefficients nonneg
        s=sp.expand(b-a+1)
        if s.coeff(M,1)<0 or s.subs(M,0)<0: ok=False;print("  size may be negative",a,b)
        cur=b+1
    if sp.simplify(cur-1-hi)!=0: ok=False;print("  end mismatch",cur-1,hi)
    return ok
m=M
# L6 labels, in claimed order (single points as (a,a))
P=lambda a:(a,a)
L6lab=[P(m+1),P(m+2),(m+3,2*m+2),P(2*m+3),P(2*m+4),(2*m+5,3*m+5),P(3*m+6),P(3*m+7),(3*m+8,4*m+7),P(4*m+8),P(4*m+9),P(4*m+10),P(4*m+11),(4*m+12,5*m+12),P(5*m+13),P(5*m+14),(5*m+15,7*m+15),P(7*m+16),P(7*m+17),P(7*m+18)]
print("L6 labels tile:",tiling(L6lab,m+1,7*m+18))
L8lab=[P(m+1),P(m+2),(m+3,2*m+4),P(2*m+5),P(2*m+6),(2*m+7,3*m+6),P(3*m+7),(3*m+8,4*m+9),P(4*m+10),P(4*m+11),P(4*m+12),P(4*m+13),P(4*m+14),(4*m+15,5*m+14),P(5*m+15),P(5*m+16),P(5*m+17),(5*m+18,7*m+20),P(7*m+21),P(7*m+22),P(7*m+23),P(7*m+24)]
print("L8 labels tile:",tiling(L8lab,m+1,7*m+24))
# lengths L6: runs of L2uL3 and L1
L6len=[P(m+1),P(m+2),P(m+3),P(m+4),P(m+5),(m+6,3*m+5),P(3*m+6),P(3*m+7),P(3*m+8),P(3*m+9),(3*m+10,4*m+10),P(4*m+11),P(4*m+12),(4*m+13,5*m+12),P(5*m+13),P(5*m+14),(5*m+15,7*m+18)]
print("L6 lengths tile:",tiling(L6len,m+1,7*m+18))
L8len=[P(m+1),P(m+2),P(m+3),(m+4,3*m+7),P(3*m+8),P(3*m+9),P(3*m+10),P(3*m+11),P(3*m+12),P(3*m+13),(3*m+14,4*m+13),P(4*m+14),(4*m+15,5*m+16),P(5*m+17),(5*m+18,7*m+24)]
print("L8 lengths tile:",tiling(L8len,m+1,7*m+24))

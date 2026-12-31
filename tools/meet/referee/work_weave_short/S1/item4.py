import itertools
# units of w/3^9. y top five digits: each x digit +-1; y in [Y,Y+1)*81 units
P=3**5; G=3**9; U=81
def dg(n,j): return n//3**j%3
YS=[{sum(((dg(x,j)+e[j])%3)*3**j for j in range(5)) for e in itertools.product((1,-1),repeat=5)} for x in range(P)]
def chk(xs,lo,hi):   # every x+ unit cell [i,i+1) meeting [lo,hi]
    for i in range(lo,hi):
        good=0
        for Y in range(P):
            if 9*(Y*U+i)>=5*G and 9*((Y+1)*U+i+1)<=13*G: good|=1<<Y
        for x in xs:
            if not MASK[x]&good: return "FAIL x=%d x+=%.5f"%(x,i/G)
    return "ok"
MASK=[sum(1<<Y for Y in s) for s in YS]
print("case 1 (any x, x+ in [.29,.81]):",chk(range(P),29*G//100-1,81*G//100+1))
xs=[x for x in range(P) if (x+1)*10>=4*P and x*10<=6*P]
print("case 2 (x in [.4,.6], x+ in [0,.9]):",len(xs),chk(xs,0,90*G//100+1))

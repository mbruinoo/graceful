# Referee A: fan arcs near the centre, the exchange table, and the row count in case (B).
def P(p,k):
    r=0
    for j in range(k): r+=((p//3**j+1)%3)*3**j
    return r
def fan(w):
    q=(w-1)//2; rows=[[0]]; par={}; node=0
    def find(x):
        while par[x]!=x: par[x]=par[par[x]];x=par[x]
        return x
    par[0]=0; cnt={0:0}; prev=[0]; nid=1
    def row(n):
        nonlocal nid
        r=list(range(nid,nid+n)); nid+=n
        for v in r: par[v]=v; cnt[v]=0
        return r
    def join(a,b):
        a,b=find(a),find(b); assert a!=b; par[a]=b; cnt[b]+=cnt[a]+1
    k=0
    while 3**k<w:k+=1
    for h in range(1,q+1):
        m=row(2*h); 
        for i in range(h): join(prev[h-1+i],m[i]); join(prev[i],m[h+i])
        bot=row(2*h+1)
        if h<q:
            for i in range(h): join(m[i],bot[h+1+i]); join(m[h+i],bot[i])
        else:
            for x in range(w):
                if x!=q: join(m[P(x,k)],bot[x])
        prev=bot
    return prev,find,cnt,k
for w in (81,243,729):
    last,find,cnt,k=fan(w); q=(w-1)//2
    L={x:cnt[find(last[x])] for x in range(w) if x!=q}
    worst=[]
    for D in range(3,28):
        dm=(D-1)//2
        xs=[q+s*d for d in range(1,dm+1) for s in (1,-1)]
        m=max(L[x] for x in xs); assert m<=12*D+4,(w,D,m)
        assert len({find(last[x]) for x in xs})==len(xs)
        worst.append(m)
    print("w",w,"centre arcs ok for Delta 3..27; Delta=3:",worst[0],"Delta=27:",worst[-1],"longest fan arc",max(L.values()))
up=[(0,4),(0,5),(3,3),(3,7),(4,8),(5,6),(6,1),(7,2),(8,0)];dn=[(1,3),(1,4),(2,5),(2,7),(4,8),(5,6),(6,0),(7,1),(8,2)]
for t in (up,dn): assert sorted(a+b for a,b in t)==list(range(4,13)) and sorted(b for a,b in t)==list(range(9))
print("5.4 tables ok")
# case (B): height of step 3 with one u for both parts (the page) and with u from the part's own count.
import math
def pw(x):
    p=1
    while p<x:p*=3
    return p
D=3
print("ln N, m, Q=(ln N)^2 : full rows*K  vs  D^2(k^3+kQ)")
for lnN in (10**2,10**3,10**4,10**5):
    Q=lnN**2; k=int(lnN/2/math.log(3)); m=3**(k-7); w=pw(2000*m); kk=round(math.log(w,3))
    u=min(w,pw(max(81*D,4*D*D*Q*w//m))); B=m//4   # each part: about m/4 branch nodes, one kind
    rows=B*u//w; K=40*kk*kk+2
    uj=min(w,pw(max(81*D,4*D*D*w//B))); rj=B*uj//w
    h=D*D*(kk**3+kk*Q)
    print(lnN,"k",kk,"page: rows",rows,"height/h' =",round(rows*K/h,1),"| per-part u: rows",rj,"height/h' =",round((rj*K+kk*(2*uj+K))/h,1))

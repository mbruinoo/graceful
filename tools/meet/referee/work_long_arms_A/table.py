# Own check of the table of 20, from the definition: for each of the 20 starts, complete search over all alpha-labellings of U.
import itertools
def tree(w):
    side=[];E=[];sp=[];prev=None
    def new(s,par=None):
        side.append(s); v=len(side)-1
        if par is not None:E.append((par,v))
        return v
    for i,c in enumerate("0"+w):
        s=new(i%2,prev);sp.append(s);prev=s
        if c=="1":new(1-i%2,s)
        elif c=="2":new(i%2,new(1-i%2,s))
        elif c=="3":
            m=new(1-i%2,s);new(i%2,m);new(i%2,m)
    return side,E,sp
doc={"0":(0,0),"1":(0,1),"2":(1,0),"3":(1,0)}
rows={r.split()[0]:r.split() for r in open("/home/user/graceful/src/lobster/longarms/utable.txt")}
for k in(1,2):
  for t in itertools.product("0123",repeat=k):
    w="".join(t);side,E,sp=tree(w);n=len(side)
    cl=[[v for v in range(n) if side[v]==c] for c in(0,1)];K=list(map(len,cl))
    u,x=sp[0],sp[-1];sols=[]
    for a in itertools.permutations(range(K[0])):
        if a[cl[0].index(u)]>4 or K[0]-1-a[cl[0].index(u)]>4: continue
        for b in itertools.permutations(range(K[1])):
            pl={**dict(zip(cl[0],a)),**dict(zip(cl[1],b))}
            if sorted(pl[i]+pl[j] for i,j in E)==list(range(n-1)):
                d=pl[u];sols.append((d,K[0]-1-d,K[side[x]]-1-pl[x]))
    dmax=0 if k==1 else 2
    good={s for s in sols if s[2]<=dmax}
    r=rows[w]; rr=(int(r[1]),int(r[2]),int(r[3]))
    assert rr in good,(w,rr,good)
    if k==1: assert doc[w]==rr[:2] and rr[2]==0
    print(w,n,K,"row",rr,"choices",len(good))

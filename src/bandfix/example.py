# example.py: smallest worked examples of the near-miss moves (wnim and Uwnim) that are essential
# (neither leaf alone can be inserted gracefully first). Lines are edge lists on slots 0..m-1.
import itertools, sys
def lens(E): return sorted(b-a for a,b in E)
def graceful(E,m): return lens(E)==list(range(1,m))
def insert(E,m,g,p):  # new leaf at slot g joined to old slot p
    F=[(a+(a>=g),b+(b>=g)) for a,b in E]; pp=p+(p>=g); F.append((min(g,pp),max(g,pp))); return F
def shadow(E,g): return sorted(b-a for a,b in E if a<g<=b)
def band(E,m):
    c=[0]*(m+1)
    for a,b in E: c[b-a]+=1
    miss=[l for l in range(1,m) if c[l]==0]; dbl=[l for l in range(1,m) if c[l]>1]
    return (dbl[0],miss[0]) if len(miss)==1 and len(dbl)==1 else None
def lines(m):  # all graceful lines on m dots (trees)
    res=[]
    def rec(L,E,parent):
        if L==0: res.append(list(E)); return
        for a in range(0,m-L):
            ra,rb=find(parent,a),find(parent,a+L)
            if ra!=rb:
                p2=dict(parent); p2[ra]=rb; rec(L-1,E+[(a,a+L)],p2)
    def find(p,x):
        while p.get(x,x)!=x: x=p[x]
        return x
    rec(m-1,[],{}); return res
UP = len(sys.argv)>1 and sys.argv[1]=="up"
for m in range(3,8):
    for E in lines(m):
        for g1 in range(m+1):
            for p1 in range(m):
                F=insert(E,m,g1,p1); bd=band(F,m+1)
                if not bd: continue
                D,M=bd; e1=abs((p1+(p1>=g1))-g1)
                if UP: ok1 = (D==M+1 and e1==D)
                else: ok1 = (M==D+1 and e1==D)
                if not ok1: continue
                for g2 in range(m+2):
                    for p2 in range(m+1):
                        if p2==g1: continue
                        G=insert(F,m+1,g2,p2); e2=abs((p2+(p2>=g2))-g2)
                        if not graceful(G,m+2): continue
                        if e2 != (M+1 if not UP else M): continue
                        # essential: neither leaf alone graceful on E
                        l2_old = p2 - (p2>g1)  # slot of p2 in the old line
                        g2_old = g2 - (g2>g1)
                        alone2 = graceful(insert(E,m,g2_old,l2_old),m+1) if 0<=g2_old<=m else False
                        if alone2: continue
                        print("m=%d line %s | leaf 1 at gap %d on slot %d (e=%d), shadow %s -> band D=%d M=%d, lengths %s | leaf 2 at gap %d on slot %d (e=%d), shadow %s -> %s"%(m,E,g1,p1,e1,shadow(E,g1),D,M,lens(F),g2,p2,e2,shadow(F,g2),G))
                        sys.exit(0)

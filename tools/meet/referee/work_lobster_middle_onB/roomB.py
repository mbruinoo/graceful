# The six sums of room.txt in exact integers, written from section 5 of the proof (second referee on reader B).
# usage: python3 roomB.py room.txt        also derives the other three cases by the mirror and tests each inequality used on nothing but its name
import sys,re
from fractions import Fraction as Q
R="YNORy"; V=[c+s for c in R for s in "ab"]+["p","q","e1","e2","C"]
def vec(d,c=0): v={k:0 for k in V}; [v.__setitem__(k,v[k]+x) for k,x in d.items()]; return v,c     # meaning: sum v.x <= c
def S(r,s,k=1): return {c+s:k for c in r}
def plus(*ds):
    o={}
    for d in ds:
        for k,x in d.items(): o[k]=o.get(k,0)+x
    return o
def ineq(name,case):
    m=re.fullmatch(r"([ab])\((\w+)\)<=2([ab])\+1",name)
    if m:
        s,r,t=m.groups(); assert r in R and s!=t            # a run of neighbouring pieces: F3
        return vec(plus(S(r,s),S(r,t,-2)),1)
    T={"a(OR)=p":plus(S("OR","a"),{"p":-1}),"b(ORy)=q+e1":plus(S("ORy","b"),{"q":-1,"e1":-1}),"b(NO)=q":plus(S("NO","b"),{"q":-1}),"a(YNO)=p+e2":plus(S("YNO","a"),{"p":-1,"e2":-1})}
    if name[:-2] in T: d=T[name[:-2]]; return vec(d if name.endswith("<=") else {k:-x for k,x in d.items()})
    P={"e1<=40":({"e1":1},40),"e2<=40":({"e2":1},40),"C<=p":({"C":1,"p":-1},0),"C<=q":({"C":1,"q":-1},0),
     "n<=2p+2q+2":(plus(S(R,"a"),S(R,"b"),{"p":-2,"q":-2}),2),
     "C+q+1<=B":(plus({"C":1,"q":1},S(R,"b",-1)),-1),"C+p+1<=A":(plus({"C":1,"p":1},S(R,"a",-1)),-1)}
    if name in P: return vec(*P[name])
    assert name in case
    N={"A":({"p":1,"yb":-1},1),"B":(plus(S("OR","b"),{"ya":-1}),2),"D":(plus(S("YN","b"),{"ya":-1}),2),
       "A'":({"q":1,"Ya":-1},1),"B'":(plus(S("NO","a"),{"Yb":-1}),2),"D'":(plus(S("Ry","a"),{"Yb":-1}),2)}
    return vec(*N[name])
mir=dict(zip(R,R[::-1])); sw={"a":"b","b":"a"}
def mirror(k): return {"p":"q","q":"p","e1":"e2","e2":"e1","C":"C"}.get(k) or mir[k[0]]+sw[k[1]]
def total(terms,case,flip=False):
    v={k:0 for k in V}; c=0
    for m,n in terms:
        w,b=ineq(n,case); c+=m*b
        for k in V: v[mirror(k) if flip else k]+=m*w[k]
    return v,c
seen=set(); mx=0
for l in open(sys.argv[1]):
    if l[0]=="#" or not l.strip(): continue
    a,b,den,*t=l.split(); den=int(den); terms=[(int(x.split("*",1)[0]),x.split("*",1)[1]) for x in t]; assert all(m>0 for m,_ in terms)
    for f in (False,True):
        v,c=total(terms,(a,b),f); ok=v["C"]>=den and all(v[k]>=0 for k in V if k!="C"); assert ok,(l,v)
        nm=(a,b) if not f else (b[0],a+"'"); seen.add(nm); mx=max(mx,Q(c,den)); print(*nm,"C <=",Q(c,den),"slack",{k:x for k,x in v.items() if x and k!="C"})
# the mirror must send the hypotheses to hypotheses: test it on every named one
H=["a(OR)=p","b(ORy)=q+e1","b(NO)=q","a(YNO)=p+e2"]
def key(v): return tuple(v[0][k] for k in V)+(v[1],)
names=[h+s for h in H for s in("<=",">=")]+["e1<=40","e2<=40","C<=p","C<=q","n<=2p+2q+2","C+q+1<=B","C+p+1<=A"]+["%s(%s)<=2%s+1"%(s,R[i:j],sw[s]) for i in range(5) for j in range(i+1,6) for s in "ab"]
allk={key(ineq(n,())) for n in names}
for n in names:
    v,c=ineq(n,()); assert key(({mirror(k):x for k,x in v.items()},c)) in allk,n
for x,y in(("A","A'"),("B","B'"),("D","D'")):
    v,c=ineq(x,(x,)); assert key(({mirror(k):z for k,z in v.items()},c))==key(ineq(y,(y,)))
assert len(seen)==9; print("9 cases, largest",mx)

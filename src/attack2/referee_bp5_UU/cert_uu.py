"""Referee UU: own index-problem sets (brute force from the frame cells), own exact block check,
own order-pattern bound I0' with offset closure, and long direct runs.  No import of bp5 code."""
import json, os, sys
from fractions import Fraction
from collections import Counter
BP5=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","explore","bp5")
def runs(xs):
    out=[]
    for x in sorted(xs):
        if out and x==out[-1][-1]+1: out[-1].append(x)
        else: out.append([x])
    return out
def sets(K,kind):
    k=2*K+1
    if kind=="J3":
        J=2*k+1; Q=3*k+4; frame=[((6,8),-6),((7,k+7),k-5),((k+6,3*k+5),-(k-4))]; T=list(range(-k,k+1))
    else:
        J=2*k; Q=4*k-5; frame=[((6,8),-6),((7,k+5),k-3),((k+4,4*k-4),-(k-2))]
        T=[-(k+1)]+list(range(-(k-1),-1))+list(range(0,k+1))
    N=2*J
    used={3,4,5,Q}|{x for (a,b),t in frame for x in (a,b)}
    dom=sorted(set(range(1,N+1))-used)
    assert all(dom[i+1]==dom[i]+1 and dom[i]%2 for i in range(0,len(dom),2))
    U=Counter((dom[i]-1)//2 for i in range(0,len(dom),2))
    rest=Counter(T)-Counter([0,0,0,1])-Counter(t for _,t in frame); assert all(c==1 for c in rest.values())
    img=[3,4,5,Q+1]+[x+t for (a,b),t in frame for x in (a,b)]
    Mp=set([0]+list(range(2,N+1)))-set(img); assert len(set(img))==len(img)
    ys=[]
    for r in runs(Mp):
        assert len(r)%2==0; ys+=r[::2]
    Vo=Counter(y//2 for y in ys if y%2==0); Ve=Counter((y-1)//2 for y in ys if y%2)
    Do=Counter((t+1)//2 for t in rest if t%2); De=Counter(t//2 for t in rest if t%2==0)
    return U,Vo,Ve,Do,De
def exact(blocks,K,kind):
    U,Vo,Ve,Do,De=sets(K,kind)
    u_=Counter(); v_={"o":Counter(),"e":Counter()}; d_={"o":Counter(),"e":Counter()}
    for p,s,v,n in blocks:
        if n<1: return False
        for j in range(n):
            u=s+j; w=v+n-1-j; u_[u]+=1; v_[p][w]+=1; d_[p][w-u]+=1
    return u_==U and v_["o"]==Vo and v_["e"]==Ve and d_["o"]==Do and d_["e"]==De
def at(F,i): return [(p,s+i*a,v+i*b,n+i*c) for p,s,v,n,a,b,c in F["blocks"]]
def funcs(F,kind,off):
    K0=F["K0"]; D=F["D"]; Fs=set()
    # set endpoints: sample K0+D*j j=3..6 (all runs present), require linearity in j
    E=[]
    for j in range(3,7):
        S=sets(K0+D*j,kind); pts=[]
        for C in S:
            xs=sorted(C)
            for a,b in zip([None]+xs,xs+[None]):
                if a is None or b!=a+1:
                    if a is not None: pts.append(a+1)
                    if b is not None: pts.append(b)
        E.append(pts)
    assert len({len(e) for e in E})==1
    for x3,x4,x5,x6 in zip(*E):
        a=x4-x3; c=x3-3*a; assert x5==c+5*a and x6==c+6*a
        Fs.add((c,a))
    for p,s,v,n,a,b,c in F["blocks"]:
        Fs|={(s,a),(s+n,a+c),(v,b),(v+n,b+c)}
        d0,ds=v-s-n+1,b-a-c; Fs|={(d0,ds),(d0+2*n,ds+2*c)}
    G=set((c+e,a) for c,a in Fs for e in range(-off,off+1))
    return G
def I0(G):
    G=list(G); m=Fraction(0)
    for x in range(len(G)):
        for y in range(x+1,len(G)):
            (c1,s1),(c2,s2)=G[x],G[y]
            if s1!=s2: m=max(m,Fraction(c2-c1,s1-s2))
    return m
if __name__=="__main__":
    for nm,kind in (("famA_J3_Kodd","J3"),("famB_J3_Keven","J3"),("famC_J2_Kodd","J2"),("famD_J2_Keven","J2")):
        F=json.load(open(os.path.join(BP5,nm+".json"))); assert F.get("kind","J3")==kind
        Ibase=I0(funcs(F,kind,0)); Iclose=I0(funcs(F,kind,3))
        import math
        top=math.ceil(Iclose)+4
        N=int(sys.argv[1]) if len(sys.argv)>1 else 120
        bad=[i for i in range(max(top,N)+1) if not exact(at(F,i),F["K0"]+F["D"]*i,kind)]
        print(nm,"I0(plain)=",float(Ibase),"I0(offset closure +-3)=",float(Iclose),"checked i=0..",max(top,N),"bad",bad)

# Referee T: independent construction. Tables transcribed from my own hand arithmetic (leaf = c - h), skeleton from REPORT text.
import sys
from collections import Counter
def R(a,b,s=1): return list(range(a,b+1,s))

def tableT(k):
    """returns list of (hubs, c)"""
    if k%4==0 and k>=8:
        return [(R(k+1,3*k//2),2*k),(R(3*k//2+1,2*k-2),2*k-1),([5*k//2-1],3*k-2),(R(5*k//2+1,3*k-1),6*k+3),
                ([3*k],6*k+1),([2*k+1],5*k+4),(R(2*k+4,5*k//2,2),6*k+4),(R(2*k+1,5*k//2-3,2),6*k)]
    if k%12 in (2,6) and k>=14:
        h0=(k+3)//3 if k%12==6 else (k+7)//3
        assert h0%4==3; x=(h0-3)//4
        D=[h for h in R(5*k//2,3*k) if h not in (3*k-1,3*k+1-h0)]
        H=R(2*k+1,5*k//2-2*x,2)+R(5*k//2-2*x+1,5*k//2-2)
        return [(R(k+1,3*k//2),2*k),(R(3*k//2+1,2*k-2),2*k-1),([5*k//2-1],3*k-2),(D,6*k+1),
                ([3*k-1],3*k-1+3*k+2*h0-2),([3*k+1-h0],3*k+1-h0+4*k+3-h0),([2*k+1],2*k+1+3*k+h0),(H,6*k),(R(2*k+4,5*k//2-2*x-1,2),6*k+4)]
    if k%16 in (1,9) and k>=17:
        a=(k-9)//4; assert (k-9)%4==0
        q=(9*k+3)//4; assert 4*q==9*k+3
        E5=(5*k+5)//2; C3=(3*k+5)//2
        if k%16==1: L,Lp,K=2*k+6,2*k+1,(2*k+3,4*k)
        else: L,Lp,K=2*k+5,2*k+3,(2*k+1,4*k-2)
        A=[h for h in R(k+1,2*k-1) if h!=C3]
        Hh=[h for h in R(L,3*k-a) if h!=E5 and not (h<=q and (q-h)%4==0)]
        Jh=[h for h in R(Lp,q-8) if (q-h)%4==0]
        return [(A,2*k),([2*k+1],2*k+1+(k-5)//2),([C3],C3+(7*k+5)//2),(R(3*k+1-a,3*k),6*k+3),
                ([E5],E5+3*k+1),([q],q+(13*k+3)//4),([q-4],q-4+(13*k+7)//4),(Hh,6*k+5),(Jh,6*k-3),([K[0]],K[0]+K[1])]
    return None

def P_of(k):
    t=tableT(k)
    return sorted((h,c-h) for hs,c in t for h in hs)

def Pdata(k):
    if k%2==0:
        hubs=R(k+1,2*k-2)+[2*k+1]+R(2*k+3,3*k); Ls=[l for l in range(1,2*k+1) if l not in (3,2*k-1)]
    else:
        hubs=R(k+1,2*k-1)+[2*k+1,2*k+3]+R(2*k+5,3*k); Ls=[l for l in range(2,2*k+1) if l!=2*k-1]
    leaves=R(1,k-1)+[3*k+1]+R(3*k+3,4*k)
    need=Counter(hubs); need[2*k+1]+=1
    return need,sorted(leaves),sorted(Ls)

def checkP(k,P):
    need,leaves,Ls=Pdata(k)
    return Counter(h for h,f in P)==need and sorted(f for h,f in P)==leaves and sorted(abs(h-f) for h,f in P)==Ls

def core(k,P):
    J=2*k
    r=[J-1,0]+[J-c for c in range(2,J)]
    w=[J-1-c for c in range(J)]
    w[k-2],w[k-1],w[k]=k,k-1,k+1
    L={}
    def add(h,f): L.setdefault(h,[]).append(f)
    for h in range(J+1,2*J-2,2): add(h,2*h+2)
    for h in range(2*J+5,3*J,2): add(h,2*h-2*J)
    if k%2==0:
        for h,f in [(2*J,2*J+3),(2*J,2*J+6),(2*J+2,3*J+3),(2*J+2,4*J),(2*J-3,2*J-2)]: add(h,f)
    else:
        for h,f in [(2*J,2*J-2),(2*J,2*J+3),(2*J+2,3*J+3),(2*J+2,4*J),(2*J+7,2*J+6)]: add(h,f)
    for h,f in P: add(2*h-1,2*f-1)
    st=[]
    for c in range(J):
        b4=2*J+w[c]-c
        st.append(dict(u1=c,b2=J+r[c]-c,u3=J+c,b4=b4,lv=L[b4],d=2*J+1+c))
    return st

def build(J,M,st):
    """tree from definition; labels from core"""
    m=J*(4+M); labels={}; edges=[]; ids=[0]
    labels[0]=0
    def new(lab,par):
        v=len(labels); labels[v]=lab; edges.append((par,v)); return v
    for s in st:
        v1=new(m-s['u1'],0); v2=new(s['b2'],v1); v3=new(m-s['u3'],v2); v4=new(s['b4'],v3)
        for f in s['lv']: new(f,v4)
        for t in range(M-2): new(s['b4']+s['d']+J*t,v4)
    return m,labels,edges

def verify(J,M,st):
    m,lab,edges=build(J,M,st)
    n=len(lab)
    assert n==m+1,"vertex count"
    assert sorted(lab.values())==list(range(m+1)),"labels not bijection"
    ln=[abs(lab[a]-lab[b]) for a,b in edges]
    assert sorted(ln)==list(range(1,m+1)),"not graceful"
    # tree shape from definition: degrees
    ch={}
    for a,b in edges: ch.setdefault(a,[]).append(b)
    assert len(ch[0])==J
    for v1 in ch[0]:
        assert len(ch[v1])==1; v2=ch[v1][0]; assert len(ch[v2])==1; v3=ch[v2][0]; assert len(ch[v3])==1
        v4=ch[v3][0]; assert len(ch[v4])==M and all(x not in ch for x in ch[v4])
    # growth (Theorem 7): lengths strictly decrease away from root (label 0)
    for a,b in edges:
        if a in ch.get(0,[]) or a==0: continue
    parent={b:a for a,b in edges}
    for a,b in edges:
        if a!=0:
            pa=parent[a]
            assert abs(lab[a]-lab[b])<abs(lab[pa]-lab[a]),"not decreasing"
    return True

if __name__=="__main__":
    lo,hi=int(sys.argv[1]),int(sys.argv[2]); Ms=[int(x) for x in sys.argv[3:]] or [2,3,7]
    cnt=0
    for k in range(lo,hi+1):
        if tableT(k) is None: continue
        P=P_of(k); assert checkP(k,P),("P fails",k)
        st=core(k,P)
        for M in Ms: verify(2*k,M,st); cnt+=1
    print("ok",cnt)

"""Chung and Hwang 1981 (Ars Combin. 11, 239-250): caterpillars whose f inner spine nodes ("feet") U_1..U_f carry exactly t leaves each,
with ends U_0 and U_{f+1}. Their labelling with U_i on 0, rebuilt here from its one-line description and not from their case formulas:
walk from U_i to U_0, then from U_{i+1} to U_{f+1}; the nodes on U_i's side take the free numbers from below, the others from above; one number s
is held back on the way and given to a leaf of a later foot g. Their table (p. 249) for s and g, i <= (f+1)/2, W = i // 4:
Question asked here: is the result graceful, and is it an alpha-labelling (all numbers of one side below all numbers of the other)?
   python3 ttoe.py 60 6        f up to 60, t up to 6
   python3 ttoe.py gap         the two cases their table does not reach: 3 or 4 feet, 0 on U_2"""
import sys
def table(f,k,i):
    W,c=divmod(i,4)
    return [((f-W)*k,6*W),(W*k+1,6*W+2),(W*k+1,6*W+5),((f-W-1)*k,6*W+5)][c]
def build(f,t,i,s,g):
    k=t+1;n=f*k+2;lo=0;hi=n-1;U={};F={}
    def take(low):
        nonlocal lo,hi
        if low:
            if lo==s: lo+=1
            lo+=1; return lo-1
        if hi==s: hi-=1
        hi-=1; return hi+1
    for j in list(range(i,-1,-1))+list(range(i+1,f+2)):
        low=(j-i)%2==0
        U[j]=take(low)
        if 1<=j<=f: F[j]=[take(not low) for _ in range(t-(j==g))]+([s] if j==g else [])
    return n,U,F
def verdict(f,t,i,n,U,F):
    if not U or U[i]!=0: return 'bad'
    L=list(U.values())+[x for v in F.values() for x in v]
    E=[abs(U[j]-U[j+1]) for j in range(f+1)]+[abs(U[j]-x) for j in F for x in F[j]]
    if sorted(L)!=list(range(n)) or sorted(E)!=list(range(1,n)) or n-1 not in F[i]: return 'bad'
    P=[U[j] for j in U if (j-i)%2==0]+[x for j in F if (j-i)%2 for x in F[j]]
    return 'alpha' if sorted(P)==list(range(len(P))) else 'graceful'
if __name__!='__main__': pass
elif sys.argv[1]!='gap':
    from collections import Counter
    N,T=int(sys.argv[1]),int(sys.argv[2]); C=Counter(); bad=set()
    for f in range(1,N+1):
        for t in range(1,T+1):
            for i in range(1,(f+1)//2+1):
                s,g=table(f,t+1,i)
                if f==1: s,g=-1,-1          # a star: nothing to hold back
                r=verdict(f,t,i,*build(f,t,i,s,g)); C[r]+=1
                if r=='bad': bad.add((f,i))
    print(dict(C),'bad (feet, i):',sorted(bad))
else:
    for t in range(1,200):                  # 4 feet, U_2 on 0: a formula found here by search at t<=4
        U=dict(enumerate([1,3*t+5,0,2*t+3,t+2,2*t+4]))
        F={1:list(range(2,t+2)),2:list(range(3*t+6,4*t+6)),3:list(range(t+3,2*t+3)),4:list(range(2*t+5,3*t+5))}
        assert verdict(4,t,2,4*t+6,U,F)=='alpha'
    print('4 feet, U_2 on 0: alpha-labelling for t = 1..199 (formula)')
    # 3 feet, U_2 on 0: exhaustive. U_2=0 and the numbers of its side are 0..2t+2.
    def three(t,alpha):
        n=3*t+5; a=2*t+3; R=range
        for u0 in R(1,n):
         for u4 in R(u0+1,n):
          for u1 in R(1,n):
           for u3 in R(1,n):
            V={u0,u4,u1,u3,0}
            if len(V)<5 or (alpha and (max(u0,u4)>=a or min(u1,u3)<a)): continue
            D={abs(u0-u1),u1,u3,abs(u3-u4)}
            if len(D)<4: continue
            X=[x for x in R(n-1,0,-1) if x not in V]; c=[0,0,0]; h=(u1,0,u3)
            def go(q,D):
                if q==len(X): return True
                x=X[q]
                for w in ((1,) if x>=a else (0,2)) if alpha else (0,1,2):
                    d=abs(x-h[w])
                    if c[w]<t and d not in D:
                        c[w]+=1
                        if go(q+1,D|{d}): return True
                        c[w]-=1
                return False
            if go(0,frozenset(D)): return u0,u1,0,u3,u4
    for t in range(1,8): print('3 feet, t =',t,'U_2 on 0: alpha',three(t,True),' graceful',three(t,False),flush=True)

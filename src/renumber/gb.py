# G_b, b odd: all lines with c low (c <= b+1), by the formulas of WRITEUP section 2, and all lines with c high; which gaps are sorted, which of w, l are ready.
import sys
def fams(b):
    N=2*b+3; F=[]
    P=lambda c,*no:[y for y in range(1,c) if y not in no]
    c=b+1
    F.append(("F1",c,2*c,c//2,P(c,c//2)+[3*c//2]))
    for l in range(1,c):
        if 2*l!=c: F.append(("F2",c,2*c,l,P(c,l)+[2*c-l]))
    F.append(("F3",c,N,b+2,P(c)))
    F.append(("F4",c,N,1,P(c,1,b)+[2*c,c+1]))
    for k in range((b+1)//2,b+1): l=2*k-b; F.append(("F5",2,2*k+2,l,[2*i for i in range(2,k+1)]+[y for y in range(l+2,2*k+2-l+1,2)]))
    k=(b+1)//2
    for l in range(3,b+3,2): F.append(("F6",2,l+2*k,l,[1]+[2*i for i in range(2,k+1)]+[l+2*i for i in range(1,k)]))
    k=(b-1)//2
    F.append(("F7",4,2*b+2,2,[1,3]+[y for y in range(6,4*k+3,2)]))
    for l in (1,3): F.append(("F8",4,2*b+2,l,[2,4-l]+[4*i for i in range(2,k+1)]+[4*i-l for i in range(2,k+2)]))
    F.append(("F9",4,N,5,[1,2,3]+[4*i for i in range(2,k+1)]+[5+4*i for i in range(1,k)]))
    k=(b+1)//2
    F.append(("F0",4,N,1,[2]+[4*i for i in range(2,k+1)]+[1+4*i for i in range(1,k)]))
    return F
def brackets(b,c,w,l,B):
    N=2*b+3; A=[a for a in range(1,N+1) if a not in B and a not in(c,w,l)]
    E=[(0,a) for a in A+[w]]+[tuple(sorted((c,y))) for y in B]+[tuple(sorted((w,c))),tuple(sorted((w,l)))]
    return E if len(B)==b and len(set(B))==b and sorted(y-x for x,y in E)==list(range(1,N+1)) and max(w,l,*B)<=N else None
def gaps(E):
    N=len(E); o=[]
    for s in range(1,N+2):
        X=[y-x for x,y in E if x<s<=y]
        if not X or min(X)==N-len(X)+1: o.append((s,N+1-len(X)))
    return o
if __name__=="__main__":
    for b in range(5,int(sys.argv[1])+1,2):
        seen={}
        for nm,c,w,l,B in fams(b):
            E=brackets(b,c,w,l,B)
            if E is None: seen.setdefault(nm,[]).append((c,w,l,"BAD")); continue
            g=gaps(E); r=[]
            for s,d in g: r+= [s-d] if s-d>=0 else []; r+= [s+d-1] if s+d-1<=2*b+3 else []
            seen.setdefault(nm,[]).append((c,w,l,"gaps",g,"w" if w in r else "","L!!" if l in r else ""))
        if len(sys.argv)>2: 
            print("b",b)
            for k in seen: print(k,*seen[k][:6],sep="\n   ")
        print(b,"lines with c low:",len({(x[0],x[1],x[2],k) for k in seen for x in seen[k]}),"bad",sum(x[3]=="BAD" for k in seen for x in seen[k]),"l-ready",sum(x[-1]=="L!!" for k in seen for x in seen[k] if x[3]!="BAD"))

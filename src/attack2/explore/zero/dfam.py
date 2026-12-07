# Emit the trees D(a,b,L): w joined to the centres of stars K_{1,a}, K_{1,b}, plus a path of L edges from w;
# the vertex asked about is the far end of that path (w itself when L = 0).  Format for "zero pairs".
import sys
def tree(a,b,L):
    E=[]; w=0; c1=1; c2=2; E+=[(w,c1),(w,c2)]; n=3
    for _ in range(a): E.append((c1,n)); n+=1
    for _ in range(b): E.append((c2,n)); n+=1
    prev=w
    for _ in range(L): E.append((prev,n)); prev=n; n+=1
    return prev,n,E
if __name__=='__main__':
    smax=int(sys.argv[1]); Ls=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [0]
    for L in Ls:
        for s in range(2,smax+1):
            for b in range(1,s//2+1):
                a=s-b; v,n,E=tree(a,b,L)
                print(v,n,' '.join(f'{x} {y}' for x,y in E))

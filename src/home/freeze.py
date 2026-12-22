# The two lines of the doubled double star with c on different slots. D_b: v and c joined, b leaves on each. Doubling: a line on 0..m gives one on 0..2m+1,
# node on slot i goes to 2i and gets a new leaf on 2(m-i)+1. usage: freeze.py bmax rmax   checks both lines; freeze.py code b r prints the tree
import sys
def dbl(E,m): return [(2*i,2*j) for i,j in E]+[(2*i,2*(m-i)+1) for i in range(m+1)],2*m+1
def base(b,c):
    B=set(range(1,c))
    if c==b+3: B-={1,b+2}
    N=2*b+1;return [(0,c)]+[(0,y) for y in range(1,N+1) if y!=c and y not in B]+[(c,y) for y in B],N
def code(E,N,u=0,p=-1,mark=None):
    a=[[] for _ in range(N+1)]
    for i,j in E: a[i].append(j);a[j].append(i)
    def f(u,p): return "("+("*" if u==mark else "")+"".join(sorted(f(w,u) for w in a[u] if w!=p))+")"
    return f(u,p),a
if sys.argv[1]=="code":
    E,N=base(int(sys.argv[2]),int(sys.argv[2])+1)
    for _ in range(int(sys.argv[3])): E,N=dbl(E,N)
    print(code(E,N)[0]);sys.exit()
B,R=int(sys.argv[1]),int(sys.argv[2])
for b in range(2,B+1):
    L=[(base(b,b+1),b+1),(base(b,b+3),b+3)]
    for r in range(R+1):
        cs=[];hv=[]
        for (E,N),c in L:
            assert sorted(abs(i-j) for i,j in E)==list(range(1,N+1))
            s,a=code(E,N,mark=c);cs.append(s);assert len(a[0])==max(map(len,a))==len(a[c])==b+1+r
            H=set()  # heavy brackets: at least 2^r nodes below
            def size(u,p):
                k=1
                for w in a[u]:
                    if w!=p:
                        q=size(w,u);k+=q
                        if q>=2**r: H.add((min(u,w),max(u,w)))
                return k
            assert size(0,-1)==N+1;h=[sum(u in e for e in H) for u in range(N+1)];assert h[c]==b+1 and max(h[i] for i in range(1,N+1) if i!=c)==1;hv.append(H)
        assert cs[0]==cs[1];need=len(hv[0]-hv[1]);assert need>=b
        if r<2 and b<7: print("b",b,"r",r,"nodes",N+1,"c on",L[0][1],L[1][1],"heavy brackets that differ",need)
        L=[(dbl(E,N),2*c) for (E,N),c in L]
print("all checked")

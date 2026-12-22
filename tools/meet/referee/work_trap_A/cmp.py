"""cmp.py FAM LINES LO HI: do the families of allr (DUMP=1) at every r in LO..HI give exactly the lines of brute leave (DUMP=1)?"""
import sys,re,collections
lo,hi=int(sys.argv[3]),int(sys.argv[4]);B=collections.defaultdict(set)
for l in open(sys.argv[2]):
    if l[0]=='L':x=l.split();B[int(x[1])].add(tuple(map(int,x[2:])))
S=collections.defaultdict(set);nf=0
for l in open(sys.argv[1]):
    if l[0]!='F':continue
    nf+=1;h,b=l.split(' ',2)[2].split('|');a,z,m,c=map(int,h.split(','));b,row=b.split(' row');row=list(map(int,row.split()));sp=int(b.split()[0])
    N=[(int(p),int(x),int(y),int(d)) for p,x,y,d in re.findall(r'(-?\d+):\((-?\d+)\*R([+-]\d+)\)/(\d+)',b)]
    for R in range(max(a,lo-sp),min(z,hi-sp)+1):
        if R%m!=c:continue
        g=[]
        for p,x,y,d in N:
            assert (x*R+y)%d==0;g.append((x*R+y)//d)
        ins=sorted(g);old=[s+sum(1 for q in g if q<=s) for s in range(R)];pos={i:g[i]+k for k,i in enumerate(row)}
        L=[0]*(R+len(g));L[0]=-1;cur=0;l1,h1=0,R-1
        for k in range(1,R):
            if k%2:n=h1;h1-=1
            else:l1+=1;n=l1
            L[old[n]]=old[cur];cur=n
        for i,(p,*_) in enumerate(N):L[pos[i]]=0 if p==-1 else old[cur] if p==-2 else pos[p]
        S[R+sp].add(tuple(L))
bad=[r for r in range(lo,hi+1) if S[r]!=B[r]]
print(nf,'families;',sum(len(B[r]) for r in range(lo,hi+1)),'lines at r =',lo,'to',hi,'; r where the two sets differ:',bad)

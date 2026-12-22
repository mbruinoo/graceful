# table.py [json]: per-size results from out/*.ck and out/*.open, with completeness checks: block numbers 0..last all present, trees listed = number of rooted trees (own recursion),
# trees searched = number with that root degree (own recursion), degree 2 failures = the two-star trees of stars.py.
import glob,re,sys,json,os
from stars import sizes
M=32
r=[0,1]                                   # rooted trees, A000081, by the divisor-sum recursion
for n in range(1,M):
    r.append(sum(sum(d*r[d] for d in range(1,k+1) if k%d==0)*r[n-k+1] for k in range(1,n+1))//n)
def forests(kmax,nmax):                   # F[k][m] = multisets of k rooted trees with m nodes in all
    F=[[0]*(nmax+1) for _ in range(kmax+1)];F[0][0]=1
    from math import comb
    for s in range(1,nmax+1):
        G=[x[:] for x in F]
        for j in range(1,kmax+1):
            if j*s>nmax: break
            c=comb(r[s]+j-1,j)
            for k in range(kmax+1-j):
                for m in range(nmax+1-j*s):
                    if F[k][m]: G[k+j][m+j*s]+=F[k][m]*c
        F=G
    return F
F=forests(2,M-2)
def bydeg(n,d): return F[d][n-1]
# rows of statement 2: a rooted tree T' on m nodes with one node p marked, p not the root, root degree >= 3.  R = series of rooted trees; marked trees P = R + P R; the child with p, then >= 2 other children.
def mul(a,b): 
    c=[0]*M
    for i,x in enumerate(a[:M]):
        if x:
            for j in range(M-i): c[i+j]+=x*b[j]
    return c
Rs=(r+[0]*M)[:M];P=[0]*M
for i in range(M): P[i]=Rs[i]+sum(P[j]*Rs[i-j] for j in range(i))
Q=[Rs[i]-(i==1)-(Rs[i-1] if i else 0) for i in range(M)];ROWS=mul(P,Q)
def read(f):
    B={}
    for l in open(f):
        q=l.split()
        if q and q[-1]=="ok": B[int(q[0])]=[float(x) for x in q[1:-1]]
    return B
def opens(f): return sorted(set(l.strip() for l in open(f) if l.strip()))
rows=[]
def out(what,n,**k): rows.append(dict(what=what,n=n,**k))
for f in glob.glob("out/*.ck"):
    b=os.path.basename(f)[:-3];B=read(f)
    if not B: continue
    op=opens(f[:-3]+".open");S=[int(sum(x)) for x in zip(*B.values())]
    m=re.match(r"z(\d+)_(\d+)_(\d+)$",b)
    if m:
        n,d0,d1=map(int,m.groups());full=S[0]+1==r[n] or S[0]==r[n]
        want=bydeg(n,2) if d0==2 else r[n]-bydeg(n,1)-bydeg(n,2)
        ok=S[0]==r[n] and S[1]==want and sorted(B)==list(range(max(B)+1))
        e=dict(complete=ok,trees=S[1],hard=S[2],no_line=S[3],steps=S[4]/max(1,S[1]),left=op)
        if d0==2:
            N=n-1;g=sizes(N);D=sorted((N-2-x,x) for x in range(1,(N-2)//2+1) if x not in g and N-2-x not in g)
            got=sorted((max(a,c),min(a,c)) for a,c in (tuple(x.count("()") for x in re.fullmatch(r"\((\((?:\(\))+\))(\((?:\(\))+\))\) NONE",o).groups()) for o in op if re.fullmatch(r"\((\((?:\(\))+\))(\((?:\(\))+\))\) NONE",o)))
            e["pairs"]=got;e["as_stars"]=got==D and len(op)==len(got)
        out("zero"+m[2],n,**e)
    m=re.match(r"([rw])(\d+)$",b)
    if m:
        n=int(m[2]);want=r[n]-bydeg(n,1)-bydeg(n,2)-1
        out("R" if m[1]=="r" else "W3",n,complete=S[0]==r[n] and S[1]==want and (m[1]=="w" or sum(S[2:5])==ROWS[n-1]),trees=S[1],A=S[2],B=S[3],X=S[4],hard=S[5],no_line=S[6],steps=S[7]/max(1,S[1] if m[1]=="w" else sum(S[2:5])),left=op)
rows.sort(key=lambda x:(x["what"],x["n"]))
for x in rows:
    if len(sys.argv)>1:
        if x["complete"]: print(json.dumps(dict(kind="exhaust",tree=None,n=x["n"],data={k:v for k,v in x.items() if k!="n"})))
    else: print(" ".join("%s=%s"%(k,("%.0f"%v if isinstance(v,float) else v)) for k,v in x.items()))

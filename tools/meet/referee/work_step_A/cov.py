# tilt step: eigenvalues of Cov_lambda(Y) on W against q/(1400k) and 18q/k, with skewed pattern counts
import itertools,math,random,time
def eig(M):   # Jacobi, symmetric
    M=[r[:] for r in M]; n=len(M)
    for sweep in range(60):
        if sum(M[i][j]**2 for i in range(n) for j in range(n) if i!=j)<1e-20: break
        for p in range(n):
            for r in range(p+1,n):
                if abs(M[p][r])<1e-15: continue
                th=.5*math.atan2(2*M[p][r],M[r][r]-M[p][p]); c,s=math.cos(th),math.sin(th)
                for i in range(n):
                    a,b=M[i][p],M[i][r]; M[i][p]=c*a-s*b; M[i][r]=s*a+c*b
                for i in range(n):
                    a,b=M[p][i],M[r][i]; M[p][i]=c*a-s*b; M[r][i]=s*a+c*b
    return [M[i][i] for i in range(n)]
def basis(k):  # orthonormal basis of W
    B=[]
    for off in (0,k):
        for j in range(1,k):
            v=[0.0]*(2*k)
            for i in range(j): v[off+i]=1
            v[off+j]=-j; nv=math.sqrt(j*j+j); B.append([x/nv for x in v])
    return B
rng=random.Random(6); lo=9e9; hi=0; T=time.time(); runs=0
while time.time()-T<100:
    k=rng.randrange(2,9); d=rng.choice((1,2)); s=rng.choice((1,-1))
    P=list(itertools.product(range(k),repeat=d))
    # counts per pattern, as a fraction of q, within [1/(2k^d), 2/k^d], summing to 1
    half=set(rng.sample(range(len(P)),int(len(P)*2/3)))
    w=[0.5/len(P) if i in half else 2/len(P) for i in range(len(P))]
    w=[max(0.5/len(P),x/sum(w)) for x in w]
    lam=[rng.gauss(0,1) for _ in range(2*k)]
    for off in (0,k):
        m=sum(lam[off:off+k])/k
        for i in range(k): lam[off+i]-=m
    nl=math.sqrt(sum(x*x for x in lam)); r=rng.choice((0,.5,1))*0.1/math.sqrt(5); lam=[x*r/nl for x in lam]
    B=basis(k); D=len(B); C=[[0.0]*D for _ in range(D)]
    for z,wz in zip(P,w):
        vs=[]
        for y in range(k):
            v=[0]*(2*k); v[y]+=1
            for zi in z: v[k+(s*(y-zi))%k]+=1
            vs.append(v)
        e=[math.exp(sum(a*b for a,b in zip(lam,v))) for v in vs]; p=[x/sum(e) for x in e]
        pr=[[sum(a*b for a,b in zip(u,v)) for u in B] for v in vs]
        mu=[sum(p[y]*pr[y][i] for y in range(k)) for i in range(D)]
        for y in range(k):
            x=[pr[y][i]-mu[i] for i in range(D)]
            for i in range(D):
                for j in range(D): C[i][j]+=wz*p[y]*x[i]*x[j]
    E=eig(C); lo=min(lo,min(E)*1400*k); hi=max(hi,max(E)*k/18); runs+=1
print(runs,'cases, k 2..8: smallest lambda_min/(q/1400k) = %.1f (needs >=1); largest lambda_max/(18q/k) = %.3f (needs <=1)'%(lo,hi))

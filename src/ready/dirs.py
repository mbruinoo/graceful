# dirs.py SIZE CODE MAXD PAR.. : for the lines found so far with given parities: all clean directions with sets of up to MAXD leaves
import sys,re,itertools; sys.path.insert(0,'src/ready'); from skel import *
size,code,md=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]); par=[int(a) for a in sys.argv[4:]]; K,p=tree(code); free=[u for u in range(1,size) if u!=p]; best={}
for l in open(f'src/ready/out/skel{size}.txt'):
    c,x=l.rstrip().split(' |')
    if re.sub(r'\d','',c)!=code: continue
    w=x.split();y=int(w[-1]);X=[int(a.split(':')[0]) for a in w[:-1]];L=[[int(q) for q in a.split(':')[1].split(',')] if a[-1]!=':' else [] for a in w[:-1]]
    if [len(L[u])%2 for u in free]!=par: continue
    n=size;E=[(X[u],X[v]) for u in range(n) for v in K[u]]+[(X[u],q) for u in range(n) for q in L[u]]+[(X[p],y)]; N=len(E); B=[None]*(N+1)
    for a,b in E: B[abs(a-b)]=(min(a,b),max(a,b))
    A=[(q,abs(q-X[u]),u) for u in free for q in L[u]]; V=set(); val=[[(B[l][0]<q<B[l][1])-(e<l) for l in range(1,N+1)] for q,e,u in A]
    for k in range(1,md+1):
        for D in itertools.combinations(range(len(A)),k):
            if all(sum(t)==0 for t in zip(*[val[i] for i in D])):
                d=tuple(sum(A[i][2]==u for i in D) for u in free)
                V.add(d)
    # drop sums of others
    M={d for d in V if not any(tuple(a-b for a,b in zip(d,e)) in V for e in V if e!=d and all(b<=a for a,b in zip(d,e)))}
    best.setdefault(tuple(len(L[u]) for u in free),[]).append((sorted(M),x))
for a in sorted(best,key=lambda q:(sum(q),q))[:int(1e9)]:
    r=sorted(best[a],key=lambda t:-len(t[0]))[:2]
    print(a,' || '.join(str(t[0]).replace(' ','') for t in r),'|',r[0][1][:150])

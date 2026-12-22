# is there a line of T' + y (y leaf on the marked node), v on 0, y coming off alone?  codes on stdin; python3 sat.py seconds part parts
import sys; from ortools.sat.python import cp_model; from mono import parse,enc
def solve(s,sec,seed=1,wk=1):
    x=parse(s); par=[-1];mark=0;ch=[[]];cnt=[0]
    def g(q,i):
        nonlocal mark
        if q[0]: mark=i
        for c in q[1]:
            if not c[1] and not c[0]: cnt[i]+=1   # plain leaf
            else: ch.append([]);cnt.append(0);par.append(i);j=len(par)-1;ch[i].append(j);g(c,j)
    g(x,0); C=len(par); N=C-1+sum(cnt)+1   # +1 for y
    m=cp_model.CpModel(); P=[[m.NewBoolVar('') for _ in range(N+1)] for _ in range(C)]
    m.Add(P[0][0]==1); U={}; used=[[] for _ in range(N+1)]
    for c in range(C): m.AddExactlyOne(P[c])
    for a in range(N+1):
        used[a]+=[P[c][a] for c in range(C)]
    def link(E,c,other=None): # E[a][b] ordered pairs, a = slot of c
        for a in range(N+1): m.Add(sum(E[a][b] for b in range(N+1) if b!=a)==P[c][a])
    for c in range(1,C):
        q=par[c]; E=[[None]*(N+1) for _ in range(N+1)]
        for a in range(N+1):
            for b in range(N+1):
                if a!=b: E[a][b]=m.NewBoolVar(''); U.setdefault((min(a,b),max(a,b)),[]).append(E[a][b])
        link(E,q)
        for b in range(N+1): m.Add(sum(E[a][b] for a in range(N+1) if a!=b)==P[c][b])
    for c in range(C):
        if cnt[c]:
            E=[[None]*(N+1) for _ in range(N+1)]
            for a in range(N+1):
                for b in range(N+1):
                    if a!=b: E[a][b]=m.NewBoolVar(''); m.AddImplication(E[a][b],P[c][a]); U.setdefault((min(a,b),max(a,b)),[]).append(E[a][b]); used[b].append(E[a][b])
            for a in range(N+1): m.Add(sum(E[a][b] for b in range(N+1) if b!=a)==cnt[c]*P[c][a])
    Y=[m.NewBoolVar('') for _ in range(N+1)]; D=[None]+[m.NewBoolVar('') for _ in range(N)]; m.AddExactlyOne(Y); m.AddExactlyOne(D[1:]); m.Add(Y[0]==0)
    for a in range(N+1): m.AddExactlyOne(used[a]+[Y[a]])
    W={}
    for a in range(N+1):
        for d in range(1,N+1):
            z=[]
            for b in (a-d,a+d):
                if 0<=b<=N: w=m.NewBoolVar(''); z.append(w); m.AddImplication(w,Y[a]);m.AddImplication(w,D[d]);m.AddImplication(w,P[mark][b]);W[a,b]=w
    m.AddExactlyOne(list(W.values()))
    G=[m.NewBoolVar('') for _ in range(N+2)] # G[s]: y slot <= s-1 ... y < s
    m.Add(G[0]==0); m.Add(G[N+1]==1); L=[m.NewBoolVar('') for _ in range(N+2)]; m.Add(L[1]==0); m.Add(L[0]==0); m.Add(L[N+1]==1) # L[l]: d<l
    for s_ in range(N+1): m.Add(G[s_+1]==G[s_]+Y[s_])
    for l in range(1,N+1): m.Add(L[l+1]==L[l]+D[l])
    B={}
    for l in range(1,N+1): m.AddExactlyOne(sum([U.get((a,a+l),[]) for a in range(N+1-l)],[])+[D[l]])
    for (a,b),es in U.items():
        u=m.NewBoolVar(''); m.Add(sum(es)==u); B[a,b]=u; l=b-a
        m.AddBoolOr([u.Not(),L[l].Not(),G[b]]); m.AddBoolOr([u.Not(),L[l].Not(),G[a+1].Not()])   # longer than d: a < y < b
        m.AddBoolOr([u.Not(),L[l+1],G[b].Not(),G[a+1]])                                             # shorter: y < a or y > b
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=sec; S.parameters.num_workers=wk; S.parameters.random_seed=seed
    r=S.Solve(m); 
    line=[k for k,u in B.items() if S.Value(u)] if r in (2,4) else None
    if line:
        ys=[k for k,w in W.items() if S.Value(w)][0]
        assert sorted(b-a for a,b in line+[ (min(ys),max(ys)) ])==list(range(1,N+1))
        d=abs(ys[0]-ys[1]); assert all((b-a>d)==(a<ys[0]<b) for a,b in line)
        def code(u,p,mk): return ('[' if u==mk else '(')+''.join(sorted(code(w,u,mk) for w in adj[u] if w!=p))+(']' if u==mk else ')')
        adj={i:[] for i in range(N+1)}
        for a,b in line: adj[a].append(b);adj[b].append(a)
        assert code(0,-1,ys[1])==enc(x)
    return N+1,{2:'YES',4:'YES',3:'NO'}.get(r,'?'),line
if __name__=='__main__':
    sec,i,k=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    for j,s in enumerate(sys.stdin.read().split()):
        if j%k==i: a=solve(s,sec); print(a[0],a[1],s,flush=True)

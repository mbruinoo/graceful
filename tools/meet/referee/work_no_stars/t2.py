import random,itertools
def labs(N):
    par=list(range(N+1)); E=[]
    def find(a):
        while par[a]!=a: a=par[a]
        return a
    def rec(l):
        if l==0: yield E; return
        for a in range(N-l+1):
            x,y=find(a),find(a+l)
            if x!=y:
                par[x]=y; E.append((a,a+l))
                yield from rec(l-1)
                E.pop(); par[x]=x
    yield from rec(N)
def lhs(N,E,f):
    d=[-2]*(N+1)
    for a,b in E: d[a]+=1; d[b]+=1
    return sum(d[x]*f[min(x,N-x)] for x in range(N+1))
def run(N,E,st):
    m=N//2
    d=[-2]*(N+1)
    for a,b in E: d[a]+=1; d[b]+=1
    T=[min(x,N-x) for x in range(N+1)]
    for X in range(1,m+1):
        v=sum(d[x]*min(T[x],X) for x in range(N+1))
        if v>-X: st['viol']+=1
        if v==-X: st['tight']+=1
    # equality for phi=id  iff every edge straddles the middle
    v=sum(d[x]*T[x] for x in range(N+1))
    if (v==-m)!=all(2*a<=N<=2*b for a,b in E): st['eqbad']+=1
    # controls
    if sum(d[x]*T[x]**2 for x in range(N+1))>-m*m: st['convex']+=1
    if sum(d[x]*-max(0,T[x]-1) for x in range(N+1))>max(0,m-1): st['nonmono_dec']+=1
    hat=[min(t,2*1-t) for t in range(m+1)]  # concave, goes up then down
    if sum(d[x]*hat[T[x]] for x in range(N+1))>-hat[m]: st['nonmono_hat']+=1
    # hubs weighted by deg-2 vs leaves, average distance
    w=[(d[x],T[x]) for x in range(N+1) if d[x]>0]; lv=[T[x] for x in range(N+1) if d[x]<0]
    if w and sum(a*t for a,t in w)*len(lv)>sum(lv)*sum(a for a,t in w):
        st['hubs_farther']+=1; st.setdefault('ex',(N,list(E)))
for N in range(1,10):
    st=dict(n=0,viol=0,tight=0,eqbad=0,convex=0,nonmono_dec=0,nonmono_hat=0,hubs_farther=0)
    for E in labs(N): st['n']+=1; run(N,E,st)
    print('N',N,st,flush=True)
# large N: any graph with one edge of each length (need not be a tree)
random.seed(1); st=dict(viol=0,tight=0,eqbad=0,convex=0,nonmono_dec=0,nonmono_hat=0,hubs_farther=0)
for _ in range(3000):
    N=random.randint(10,120); mode=random.random()
    E=[]
    for l in range(1,N+1):
        if mode<.5: a=random.randint(0,N-l)
        else: a=random.choice([0,N-l,(N-l)//2])
        E.append((a,a+l))
    run(N,E,st)
print('random graceful graphs',st)

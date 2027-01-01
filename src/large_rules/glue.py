"""glue.py: checks the hole lemma. Random trees P (5 to 8 edges), nodes v, w, t = 1..3: find a hole by search, put in EVERY graceful tree on t+1
numbers (joint on 0), test the whole. Also the composition: P and T' both with holes."""
import random, sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
def graceful(E,n):
    if sorted(abs(a-b) for a,b in E)!=list(range(1,n)): return False
    p=list(range(n))
    def f(x):
        while p[x]!=x:x=p[x]
        return x
    for a,b in E:
        if f(a)==f(b): return False
        p[f(a)]=f(b)
    return True
def trees(n):
    def rec(l,E):
        if l==0:
            if graceful(E,n): yield E
            return
        for a in range(n-l): yield from rec(l-1,E+[(a,a+l)])
    return list(rec(n-1,[])) if n>1 else [[]]
def hole(adj,v,w,t,kmin=1,R=random):
    p=len(adj)-1;N=p+t+1; o=[v];par={v:None}
    def d(x):
        for y in adj[x]:
            if y!=par[x]: par[y]=x;o.append(y);d(y)
    d(v); K=[k for k in range(kmin,N) if k*t<N]; C=list(range(N)); R.shuffle(C)
    for k in K:
        for c in C:
            if (c==0)!=(w==v): continue
            for e in (1,-1):
                H={c+e*k*x for x in range(1,t+1)}
                if min(H)<1 or max(H)>=N: continue
                num=set(range(1,N))-H-{c}; ln=set(range(1,N))-{k*x for x in range(1,t+1)}; f={v:0,w:c}
                def go(i):
                    if i==len(o): return True
                    u=o[i];q=f[par[u]]
                    for x in ([c] if u==w else list(num)):
                        l=abs(x-q)
                        if l in ln and (u==w or x in num):
                            f[u]=x;num.discard(x);ln.discard(l)
                            if go(i+1): return True
                            ln.add(l)
                            if u!=w: num.add(x)
                    return False
                if go(1): return f,k,c,e
    return None
def rnd(n,R=random):
    adj=[[] for _ in range(n)]
    for i in range(1,n): j=R.randrange(i);adj[i].append(j);adj[j].append(i)
    return adj
def edges(adj): return [(a,b) for a in range(len(adj)) for b in adj[a] if a<b]
if __name__=="__main__":
    random.seed(4); G={t:trees(t+1) for t in range(1,5)}; n1=n2=0
    for _ in range(400):
        P=rnd(random.randint(6,9));v,w=random.randrange(len(P)),random.randrange(len(P));t=random.randint(1,3);h=hole(P,v,w,t)
        if not h: continue
        f,k,c,e=h; EP=[(f[a],f[b]) for a,b in edges(P)]
        for E in G[t]:
            assert graceful(EP+[(c+e*k*a,c+e*k*b) for a,b in E],len(P)+t); n1+=1
    for _ in range(4000):
        Q=rnd(random.randint(2,4));t2=random.randint(1,2);w2=random.randrange(len(Q));g=hole(Q,0,w2,t2)   # Q: joint node 0 on 0, hole at w2
        if not g: continue
        t=len(Q)-1+t2;P=rnd(random.randint(6,9));v,w=random.randrange(len(P)),random.randrange(len(P))
        if t>4: continue
        h=hole(P,v,w,t)
        if not h: continue
        f,k,c,e=h;g,k2,c2,e2=g
        for E in G[t2]:
            E2=[(f[a],f[b]) for a,b in edges(P)]+[(c+e*k*g[a],c+e*k*g[b]) for a,b in edges(Q)]
            cc=c+e*k*c2;E2+=[(cc+e*e2*k*k2*a,cc+e*e2*k*k2*b) for a,b in E]
            assert graceful(E2,len(P)+t);n2+=1
        if n2>1500: break
    print("hole lemma:",n1,"trees;  two steps:",n2,"trees; all graceful")

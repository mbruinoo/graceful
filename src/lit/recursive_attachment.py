"""Sethuraman and Murugan 2016 (Electron. Notes Discrete Math. 53, 133-147), re-programmed from the description:
hang a copy of a caterpillar at every non-leaf, again and again. Checks the alpha-labelling of every tree built.
Second part (ours): the copies need not be equal; two neighbours along the snake only need the arm they share to match.
python3 src/lit/recursive_attachment.py"""
import random
def label(order,leaves):
    """order: the non-leaves in snake order; leaves[v]: number of leaves at v. Zigzag numbers of the long caterpillar."""
    A=[];B=[]
    for i,v in enumerate(order):
        (B if i%2==0 else A).extend((v,q) for q in range(leaves[v])); (A if i%2==0 else B).append(v)
    N=len(A)+len(B)-1
    f={v:i for i,v in enumerate(A)}; f.update({v:N-i for i,v in enumerate(B)}); return f,len(A)
def is_alpha(edges,f,a):
    N=len(f)-1; E=edges
    return len(E)==N and sorted(f.values())==list(range(N+1)) and sorted(abs(f[u]-f[v]) for u,v in E)==list(range(1,N+1)) \
        and all(min(f[u],f[v])<a<=max(f[u],f[v]) for u,v in E)
def full(inner,leaves): return inner+[(v,(v,q)) for v in leaves for q in range(leaves[v])]
def connected(edges,f):
    g={v:[] for v in f}
    for u,v in edges: g[u].append(v); g[v].append(u)
    seen={next(iter(f))}; st=list(seen)
    while st:
        for w in g[st.pop()]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen)==len(f)
def cat(r): k=r.randint(2,4); return [r.randint(1,3) if i in(0,k-1) else r.randint(0,3) for i in range(k)]
def attach(order,inner,leaves,c,star):
    """a copy of caterpillar c (leaf counts along its spine), its spine node number star merged with every non-leaf"""
    no,ni,nl=[],[],{}; pos={}
    for j,v in enumerate(order):
        copy=[(v,'s',i) for i in range(len(c))]; pos[v]=copy[star]
        for i,w in enumerate(copy): nl[w]=c[i]+(leaves[v] if i==star else 0)
        ni+=list(zip(copy,copy[1:])); no+=copy if j%2==0 else copy[::-1]
    return no,ni+[(pos[u],pos[v]) for u,v in inner],nl
def varied(r):
    """spine u_0..u_t; arm X_j (a caterpillar, any size, may be empty) hangs once at u_{j-1} and once at u_j; leaves at the u_j free"""
    t=r.randint(1,6); order=[];leaves={};inner=[]; arms=[[r.randint(0,3) for _ in range(r.randint(0,4))] for _ in range(t+2)]
    for j in range(t+1):
        L=[(j,'l',i) for i in range(len(arms[j]))]; R=[(j,'r',i) for i in range(len(arms[j+1]))]; u=(j,'u')
        for i,w in enumerate(L): leaves[w]=arms[j][i]
        for i,w in enumerate(R): leaves[w]=arms[j+1][i]
        leaves[u]=r.randint(0,3); order+=L[::-1]+[u]+R
        for X in(L,R): inner+=list(zip([u]+X,X))
        if j: inner.append(((j-1,'u'),u))
    return order,inner,leaves
if __name__=="__main__":
    r=random.Random(1); big=0
    for _ in range(2000):
        c=cat(r); order=list(range(len(c))); inner=list(zip(order,order[1:])); leaves=dict(enumerate(c))
        for _ in range(r.randint(1,3)):
            d=cat(r); order,inner,leaves=attach(order,inner,leaves,d,r.randrange(len(d)))
        f,a=label(order,leaves); E=full(inner,leaves); assert is_alpha(E,f,a) and connected(E,f); big=max(big,len(f))
    print('published trees: 2000 random, 1 to 3 rounds, largest',big,'nodes: all alpha')
    bad=0
    for _ in range(5000):
        order,inner,leaves=varied(r); f,a=label(order,leaves); E=full(inner,leaves); assert connected(E,f); bad+=not is_alpha(E,f,a)
    print('matched arms, all different along the spine: 5000 random, not alpha:',bad)

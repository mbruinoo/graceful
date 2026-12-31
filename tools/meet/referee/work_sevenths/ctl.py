import random
exec(open('e2e.py').read().split('def run(')[0])
random.seed(3)
def rnd(G,z=None):
    c=colour(G,z if z is not None else next(iter(G)))
    lo=0 if z is not None or random.random()<.5 else 1
    A=[v for v in G if c[v]==lo];B=[v for v in G if c[v]!=lo];random.shuffle(A);random.shuffle(B)
    if z is not None: A.remove(z);A.insert(0,z)
    return {v:i for i,v in enumerate(A+B)}
for it in range(20000):
    G1=rtree(random.randrange(2,15));G2=rtree(random.randrange(2,15));m=len(G1)
    H=nx.relabel_nodes(G2,{v:v+m for v in G2})
    u=random.choice(list(G1));w=random.choice(list(H));f1=rnd(G1);f2=rnd(H)
    g=join(G1,f1,H,f2,u,w);U=nx.compose(G1,H);U.add_edge(u,w)
    assert chk(U,g)>=chk(G1,f1)+chk(H,f2)
    z=0;H=nx.relabel_nodes(G2,{v:(v+m if v else 0) for v in G2});f1=rnd(G1,0);f2=rnd(H,0)
    U=nx.compose(G1,H);assert chk(U,share(G1,f1,H,f2,0))>=chk(G1,f1)+chk(H,f2)
print("gluings ok 20000 each")
# control: identity pi for even k
s0=open('b3.py').read().replace("(m if k%2 else (m+1)%(3*k))","m")
exec(s0)
print("control identity pi, k even, s=0:",[(k,size(*build(k,0)),11*k//2-(k%4==0)) for k in (6,8,10,12)])

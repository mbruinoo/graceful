# random trees with few inner nodes and big hubs, deg v = d, every kind of p. python3 rnd.py seed count d
import sys,random; from mono import enc
R=random.Random(int(sys.argv[1]))
for _ in range(int(sys.argv[2])):
    d=int(sys.argv[3]); v=[False,[]]; inner=[]
    m=R.randint(1,4)
    for i in range(m):
        c=[v] if not inner else [v]*2+inner
        q=R.choice(c)
        if q is v and len(v[1])>=d: q=R.choice(inner)
        x=[False,[]]; q[1].append(x); inner.append(x)
    N=R.randint(18,34); left=N-m-1-(d-len(v[1])); w=[R.random()**3 for _ in inner]
    for i in range(left): R.choices(inner,w)[0][1].append([False,[]])
    while len(v[1])<d: v[1].append([False,[]])
    al=[]
    def g(x):
        for c in x[1]: al.append(c); g(c)
    g(v); kinds=[c for c in al if c[1]]+R.sample([c for c in al if not c[1]],2)
    p=R.choice(kinds); p[0]=True; print(enc(v))

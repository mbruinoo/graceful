# rebuild Statements.lean's Branch.graph; compare with an independent construction (sizes, tree, degree, junction joins)
import random
def L(s,x): return [[],[(s,s+1)],[(s,s+1),(s+1,s+2)],[(s,s+1),(s+1,s+2),(s+1,s+3)]][x]
def SE(s,w):
    if not w: return []
    if len(w)==1: return L(s,w[0])
    return L(s,w[0])+[(s,s+w[0]+1)]+SE(s+w[0]+1,w[1:])
nodes=lambda w:sum(x+1 for x in w)
order=lambda T: nodes(T[0]) if len(T)==1 else order(T[1])+order(T[2])+1+nodes(T[0])
root=lambda s,T: s if len(T)==1 else s+order(T[1])+order(T[2])+1+nodes(T[0][:-1])
def E(s,T):
    if len(T)==1: return SE(s,T[0])
    w,l,r=T; u=s+order(l)+order(r)
    return E(s,l)+E(s+order(l),r)+[(u,root(s,l)),(u,root(s+order(l),r)),(u,u+1)]+SE(u+1,w)
def code(E,n):   # canonical form of a tree
    a={i:[] for i in range(n)}
    for x,y in E: a[x].append(y); a[y].append(x)
    c=lambda v,p:"("+"".join(sorted(c(w,v) for w in a[v] if w!=p))+")"
    return min(c(v,None) for v in range(n)), max(map(len,a.values()))
def mine(T):     # own builder: returns root, fills edges
    ed=[];cnt=[0]
    def new(): cnt[0]+=1; return cnt[0]-1
    def st(w):
        sp=[]
        for x in w:
            v=new(); sp and ed.append((sp[-1],v)); sp.append(v)
            if x: 
                a=new(); ed.append((v,a))
                for _ in range(x-1): b=new(); ed.append((a,b))
        return sp
    def b(T):
        if len(T)==1: return st(T[0])[0]
        p,q=b(T[1]),b(T[2]); u=new(); ed.extend([(u,p),(u,q)]); s=st(T[0]); ed.append((u,s[0])); return s[-1]
    b(T); return ed,cnt[0]
def rnd(h):
    w=[random.randrange(4) for _ in range(random.randint(1,3))]
    return (w,) if h==0 else (w,rnd(h-1),rnd(random.randrange(h)))
for i in range(400):
    T=rnd(random.randint(1,3)); e=E(0,T); n=order(T); e2,n2=mine(T)
    assert n==n2 and len(set(e))==n-1; (c,d),(c2,_)=code(e,n),code(e2,n2); assert c==c2 and d<=3
print("400 trees: the Lean builder and mine agree; at most 3 edges per node")

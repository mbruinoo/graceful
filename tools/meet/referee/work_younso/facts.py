"""Checks of single statements in Younso's preprints, own code (python3 -I facts.py). Prints counts of failures."""
import itertools,random
from fractions import Fraction
def trees_lines(n):
    """all graceful lines of trees on n nodes, as edge lists (one edge of each length, acyclic)"""
    def go(d,E,c):
        if d==0: yield list(E); return
        for i in range(n-d):
            a,b=c[i],c[i+d]
            if a!=b:
                E.append((i,i+d)); yield from go(d-1,E,[a if x==b else x for x in c]); E.pop()
    yield from go(n-1,[],list(range(n)))
bad=[0]*4; cnt=[0]*4
for n in range(2,9):
    for E in trees_lines(n):
        deg=[0]*n
        for a,b in E: deg[a]+=1;deg[b]+=1
        for h in range(1,n):                       # throat between h-1 and h
            if all(a<h<=b for a,b in E):
                z=lambda v:h-1-v if v<h else v-h   # deficit = depth
                l,g=h,n-h; cnt[0]+=1
                bad[0]+= 2*sum((deg[v]-2)*z(v) for v in range(n)) != 2-(n+(l-g)**2)       # 2612.01789v4 Lemma 2, tip identity
                bad[1]+= 2*sum((2-deg[v])*(z(v)+1) for v in range(n)) != n+2+(l-g)**2     # notebook, README 35
        # 2612.01478v1 p.4: a slot opened at gap g keeps old lengths distinct iff crossing lengths are a suffix
        for g in range(n+1):
            new=[(b-a)+(a<g<=b) for a,b in E]; cr=sorted(b-a for a,b in E if a<g<=b)
            cnt[2]+=1; bad[2]+= (len(set(new))==len(new)) != (cr==list(range(n-len(cr),n)))
# marked-vertex lemma, 2611.01156v1 section 6, with a random graceful old line and a random new piece from a throat line
pool={n:list(trees_lines(n)) for n in range(1,8)}
random.seed(1)
al={n:[(E,h) for E in pool[n] for h in range(n+1) if all(a<h<=b for a,b in E)] for n in pool}
for _ in range(200000):
    I=random.randint(1,7);G=random.choice(pool[I]);B=random.randint(1,7);E,h=random.choice(al[B])
    # classes low/high of the throat line; index each class from the far end of the line -> edge sums 0..B-2
    f=lambda v:v if v<h else B-1-v
    side=random.randint(0,1); H=[v for v in range(B) if (v<h)==(side==0)]; D=[v for v in range(B) if v not in H]
    if B>1 and sorted(f(a)+f(b) for a,b in E)!=list(range(B-1)): bad[3]+=1;continue
    if not H: continue
    e=random.choice(H);v=random.randrange(I);  G2=G
    if random.random()<.5: G2=[(I-1-b,I-1-a) for a,b in G]
    k=len(D); lab=lambda x:k-1-f(x) if x in D else k+I+f(x)
    if f(e)>I-1: continue
    v=f(e); L=[abs(lab(a)-lab(b)) for a,b in E]+[b-a for a,b in G2]+[abs(k+v-lab(e))]
    V=[lab(x) for x in range(B)]+[k+x for x in range(I)]
    cnt[3]+=1; bad[3]+= sorted(L)!=list(range(1,I+B)) or sorted(V)!=list(range(I+B))
for s,c,b in zip(["tip identity (Younso)","depth law (notebook)","suffix criterion","bridge at marked vertices"],[cnt[0],cnt[0],cnt[2],cnt[3]],bad): print(f"{s}: {c} cases, {b} wrong")

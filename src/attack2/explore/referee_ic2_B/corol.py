from ic2test import *
from collections import Counter
def grace(e,n):
    return sorted(abs(a-b) for a,b in e)==list(range(1,n))
def remove_point(edges,p):
    # remove leaf-point p (degree 1 vertex) and relabel
    es=[(a,b) for a,b in edges if p not in (a,b)]
    f=lambda z: z-1 if z>p else z
    return [(f(a),f(b)) for a,b in es]
def run(pls,m,st):
    for pl in pls:
        E=[(pl[d],pl[d]+d) for d in range(1,m+1)]
        for g1 in range(m+2):
            for g2 in range(g1,m+2):
                gs=[g1,g2]; p=[g1,g2+1]
                base=[(shift(a,gs),shift(b,gs)) for a,b in E]
                end=(g1==0 or g2==m+1)
                for t1 in range(m+1):
                    for t2 in range(m+1):
                        e=base+[(shift(t1,gs),p[0]),(shift(t2,gs),p[1])]
                        if not grace(e,m+3): continue
                        o1=grace(remove_point(e,p[0]),m+2)
                        o2=grace(remove_point(e,p[1]),m+2)
                        st[(end,o1 or o2)]+=1
                        if end and not(o1 or o2): print('COUNTER',pl,gs,t1,t2)
                        # also: does single-leaf at end really always allowed (Lemma IC end) ok
st=Counter()
for m in range(1,8): run(all_placements(m),m,st)
print(st)
st=Counter(); random.seed(5)
for m in range(8,12): run([rand_placement(m) for _ in range(40)],m,st)
print(st)

from ic2test import *
from collections import Counter
def run(pls,m,st):
    for pl in pls:
        E=[(pl[d],pl[d]+d) for d in range(1,m+1)]
        for g1 in range(m+2):
            for g2 in range(g1,m+2):
                gs=[g1,g2]
                w=''.join(str(sum(1 for g in gs if pl[d]<g<=pl[d]+d)) for d in range(1,m+1))
                if not FORM.match(w): continue
                a=len(w)-len(w.lstrip('0')); b=len(w)-len(w.rstrip('2'))
                L=[a+1,m-b+2]; p=[g1,g2+1]
                res=[]
                for perm in (0,1):
                    l=[L[perm],L[1-perm]]
                    # leaf on point p_i attaches to new position p_i +- l_i, must be an old vertex
                    ok=[]
                    for i in range(2):
                        c=[q for q in (p[i]-l[i],p[i]+l[i]) if 0<=q<=m+2 and q not in p]
                        ok.append(bool(c))
                    res.append(all(ok))
                st[(any(res),g1==g2,g1==0 or g2==m+1)]+=1
                if not any(res): st["ex"]+=1; st[("pair",g1,g2==m+1)]+=1
st=Counter()
for m in range(1,8): run(all_placements(m),m,st)
print(st)
st=Counter(); random.seed(7)
for m in range(8,13): run([rand_placement(m) for _ in range(200)],m,st)
print('random',st)

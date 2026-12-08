from ic2ref import *
import collections
for m in range(1,9):
    C=collections.Counter()
    for lo in all_placements(m):
        E=[(lo[d],lo[d]+d) for d in range(1,m+1)]
        for g1 in range(m+2):
            for g2 in range(g1,m+2):
                sh=lambda z: z+(z>=g1)+(z>=g2); X,Y=g1,g2+1
                L=[sh(v)-sh(u) for u,v in E]
                if len(set(L))<m: continue
                old=[sh(z) for z in range(m+1)]
                if not any(set(L)|{abs(T1-X),abs(T2-Y)}==set(range(1,m+3)) for T1 in old for T2 in old):
                    C[(g1==0 and g2==m+1)]+=1
    print(m,dict(C))

import sys
from collections import Counter
S=sys.argv[1]; print('n | v with 3+ branches | impossible | some neighbour fails | largest fails | smallest fails'); D=Counter()
for n in range(7,int(sys.argv[2])+1):
    R=[[x.split(':') for x in l.split()[1:]] for l in open(f'{S}/top{n}')]; c=[0]*5; ex=[]
    for r in R:
        o=[int(x[2]) for x in r]; s=[int(x[0]) for x in r]
        if len(r)<3:
            if any(o) and not all(o): D[n,'two branches, equal'if s[0]==s[1] else 'two']+=1; ex+=[('2',[(x[1],x[2]) for x in r])]
            continue
        c[0]+=1; c[1]+=not any(o); c[2]+=not all(o); c[3]+=not any(q for q,z in zip(o,s) if z==max(s)); c[4]+=not any(q for q,z in zip(o,s) if z==min(s))
        if not all(o): ex.insert(0,('3+',[(x[1],x[2]) for x in r]))
    print(n,*c,sep=' | ')
    for e in ex[:5]: print('     ',*[f'{a}:{b}' for a,b in e[1]])

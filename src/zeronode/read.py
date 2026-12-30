import sys
S=sys.argv[1]
print('n | nodes v | v cannot be 0 | largest fails | smallest fails | both fail | every neighbour works')
for n in range(5,int(sys.argv[2])+1):
    R=[[x.split(':') for x in l.split()[1:]] for l in open(f'{S}/top{n}')]; c=[0]*5; ex=[]
    for r in R:
        o=[int(x[2]) for x in r]; s=[int(x[0]) for x in r]
        if not any(o): c[0]+=1; ex.append([x[1] for x in r]); continue
        L=any(q for q,z in zip(o,s) if z==max(s)); M=any(q for q,z in zip(o,s) if z==min(s)); c[1]+=not L; c[2]+=not M; c[3]+=not(L or M); c[4]+=all(o)
    print(n,len(R),*c,sep=' | '); print('   impossible:',ex[:3]) if ex else None

# plant2.py CMIN CMAX DEG k:j,k:j,... : every core with deg v = DEG, two different nodes other than v made hubs by k and j more leaves, both orders
import sys; from plant import trees,parse,enc
a,b,D=map(int,sys.argv[1:4]); P=[tuple(map(int,x.split(':'))) for x in sys.argv[4].split(',')]; S=set()
for n in range(a,b+1):
    for t in trees(n):
        ch=parse(t)
        if len(ch[0])==D:
            for k,j in P:
                for x in range(1,n):
                    for y in range(1,n):
                        if x!=y: S.add(enc(ch,0,{x:k,y:j}))
print('\n'.join(sorted(S)))

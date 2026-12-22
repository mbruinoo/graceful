import sys
M=[int(x) for x in sys.argv[2:]];K=sys.argv[1]
T={}
U=set()
for m in M:
    for a in range(2,m//2+1):
        for t in range(m-1): U.add((m,a,t))
    for l in open('out/t%s_%d'%(K,m)):
        x=l.split();S=T.setdefault(x[0],set())
        for z in x[1:]:
            z=int(z);a,t=z//1000,z%1000
            if min(a,m-a)>=2: S.add((m,min(a,m-a),t))
left=set(U);print(len(U),'cases',len(T),'patterns')
while left:
    k=max(T,key=lambda k:(len(T[k]&left),-len(k)));g=T[k]&left
    if not g: break
    left-=g;print(k,'total',len(T[k]),'new',len(g),'left',len(left))

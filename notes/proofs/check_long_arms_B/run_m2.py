"""grafts exactly on the size limit that need m = 2"""
exec(open(__file__.replace('run_m2','run_tests')).read().split("stat=collections.Counter(); rng={}")[0])
stat=collections.Counter(); random.seed(1); t=time.time()
while stat['trees']<20 and time.time()-t<400:
    bs=random.choice([26,28,30,34,40]); B=Stretch(mword(bs,exact=True),'last'); T=Stretch(mword(26,exact=True),'last')
    for i in range(3000):
        Z=mword(max(44,bs+18),exact=True)
        nodes,edges,sp=build_stretch(Z,0); col=colouring(nodes,edges,0)   # spine node s1 has colour 0 here
        s0=sum(col.values())                                              # colour 0 of the tree = other colour of s1
        b1=B.c[B.col[B.root]]
        if s0<b1+7: break
    else: continue
    G=Graft(T,B,Z)
    for e in range(5): G.lab_depth(e); assert G.used_m==2; stat['labellings']+=1
    stat['trees']+=1
print('m=2 at the size limit',dict(stat))

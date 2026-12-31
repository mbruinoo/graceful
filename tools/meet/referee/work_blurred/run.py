from ref import *
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
print("== K: cut, pair, layout, windows, y formulas (all asserted)")
for kind,n,D,s in [('random',100000,3,20),('random',100000,4,20),('random',100000,6,30),('ary',100000,4,20),('ary',60000,3,8),('comb',19998,4,20),('spider',20000,4,20),('path',20000,2,20),('random',300,4,8),('random',40,3,5)]:
    E,adj=tree(kind,n,D,rng)
    B=K_build(E,adj,D,s,rng); M=len(B['units'])
    order=list(range(M)); rng.shuffle(order)
    if M==0: print(kind,n,D,s,'no units'); continue
    C=max(1,n//40)
    conn,lab=K_check(E,B,n,D,s,order,C)
    cnt,sz=blocks(lab,E,n,C)
    print(kind,n,D,s,'M',M,'left',len(B['left']),'conn/unit %.2f q %d'%(len(conn)/M,B['q']),'blocks/C %.3f..%.3f'%(min(c/C for c,m in zip(cnt,sz) if m==C),max(c/C for c,m in zip(cnt,sz) if m==C)))

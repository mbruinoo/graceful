from ref import *
rng=random.Random(2)
print("== K section 4: exact densities level by level (one random dealing per level, no local lemma)")
for kind,n,D,s,g in [('random',400000,3,10,8),('ary',400000,4,10,8),('random',400000,4,10,30),('path',60000,2,10,8)]:
    E,adj=tree(kind,n,D,rng); B=K_build(E,adj,D,s,rng); M=len(B['units']); q=B['q']
    order=list(range(M)); rng.shuffle(order)
    conn,lab=K_check(E,B,n,D,s,list(range(M)),max(1,n//40))
    # connecting edges in unit numbers
    for mode in ('random','cut-order(control)'):
        o,iv,out,w=levels(M,conn,random.Random(5),g,'random' if mode=='random' else 'sorted')
        print(kind,n,D,'M',M,mode,'eta0 bound',4*q,' '.join('G=%d:%.2f/%.2f'%(G,a,b) for G,(a,b) in out),'final group',w)
        K_check(E,B,n,D,s,o,max(1,n//40))
        for C in (s*40,s*400):
            mx,bd=final_bound(conn,o,n,s,M,q,out[-1][1],w,C)
            print('    C=%d: max connecting per block %d, bound sum sup f*(C/s+2+2*width)=%.0f, %s'%(C,mx,bd,'ok' if mx<=bd else 'VIOLATED'))
print("== mean step: average density over dealings / (old density * P/(P-1))")
E,adj=tree('random',3000,3,rng); B=K_build(E,adj,3,6,rng); M=len(B['units'])
conn,_=K_check(E,B,3000,3,6,list(range(M)),75)
for o in (True,False):
    iv=[(0,M)]*M; f0=density(conn,iv,M,o); acc=[0]*len(f0); T=300
    G2=math.ceil(M**.75)
    for t in range(T):
        u=list(range(M)); rng.shuffle(u); k=M//G2; base,ex=divmod(M,k); pos=0; iv=[None]*M
        for i in range(k):
            l=base+(i<ex)
            for x in u[pos:pos+l]: iv[x]=(pos,l)
            pos+=l
        f=density(conn,iv,M,o); acc=[a+b/T for a,b in zip(acc,f)]
    top=max(f0)
    print('type',o,'M',M,'groups',M//G2,'max ratio where old>10%% of sup: %.3f'%max(a/b for a,b in zip(acc,f0) if b>0.1*top),'allowed',M/(M-1))

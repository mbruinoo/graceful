"""isl_par.pat (split by parity) against the outputs of topo (the plain search for shell patterns), point by point, at one size M"""
import sys,random,itertools
from isl_par import pat,isl
m,K,n=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);random.seed(2);L=open('out/t%d_%d'%(K,m)).read().splitlines();L=random.sample(L,min(n,len(L)))
bad=0
for l in L:
    x=l.split();S={(int(z)//1000,m-int(z)//1000,int(z)%1000) for z in x[1:]};S={p for p in S if min(p[0],p[1])>=2};S|={(b,a,t) for a,b,t in S}
    got=set()
    for cl in itertools.product((0,1),repeat=3):
        P=pat(x[0],cl);r=[]
        P.intersect(isl.Set('{[A,B,T]: 2A+%d+2B+%d = %d}'%(cl[0],cl[1],m))).foreach_point(lambda p:r.append([p.get_coordinate_val(isl.dim_type.set,i).to_python() for i in range(3)]))
        got|={(2*A+cl[0],2*B+cl[1],2*T+cl[2]) for A,B,T in r if min(2*A+cl[0],2*B+cl[1])>=2}
    bad+=got!=S
    if got!=S and bad<=3: print(x[0],'isl only',sorted(got-S)[:6],'search only',sorted(S-got)[:6])
print('M',m,'shells',K,'patterns',len(L),'different',bad)

"""the isl sets against the outputs of topo (two independent descriptions of the same patterns)"""
import random;from isl_cover import *
for m,K in ((41,3),(28,4)):
    n=bad=0;random.seed(1);L=open('out/t%d_%d'%(K,m)).read().splitlines()
    for l in (L if K==3 else random.sample(L,60)):
        x=l.split();S=sorted((int(z)//1000,m-int(z)//1000,int(z)%1000) for z in x[1:]);P=pattern(x[0]).intersect(isl.Set('{[a,b,t]: a+b=%d and 0<=t<=%d}'%(m,m-2)));n+=1;bad+=pts(P,m)!=S
    print('M',m,'K',K,'patterns',n,'different',bad)

from r5 import *
import collections,time
for s in (2,3,4,5,6):
    sk=skeletons(s); L=load(s); t=time.time(); bad=0; nl=0; seen=set(); mx=0
    dirs=collections.Counter()
    for n,c in L:
        f=check(c); bad+=bool(f)
        if f: print(n,f,c)
        k=canon(c['par'],c['p']); assert k in sk; seen.add(k)
        lo=least(c['par'],c['p'])
        nl+= (c['cnt'][0]!=lo[0] or c['cnt'][c['p']]!=lo[c['p']])
        mx=max(mx,len(edges(c)))
        if s<6:
            S,own=clean_sets(c)
            for D in S: 
                v=[0]*s
                for l in D: v[own[l]]+=1
                dirs[tuple(sorted(x for x in v if x))]+=1
    print(s,'skeletons',len(sk),'lines',len(L),'faulty',bad,'skeletons met',len(seen),'v/p not least',nl,'max nodes T',mx+1,dict(dirs),round(time.time()-t,1))

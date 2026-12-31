# W section 5: which n are covered by neither the large-n argument (h<=N/4) nor one block (C>=n-1)
import math
D,eps=4,0.5
for K in (400,4000,40000,400000):
    bad=[]
    for e in range(4,200):
        n=int(10**(e/10)); C=math.ceil(K*math.log(n))
        if C>=n-1: continue
        s=math.ceil(eps*C/20); q=int(D*math.log(s))+1; h=math.ceil(eps*C/(4*q))
        if h>(n//s)/4: bad.append(n)
    print('K=%d uncovered n from %.2g to %.2g'%(K,min(bad),max(bad)))

import sys, itertools, random, collections
from ff2_build import *
for J in range(5,402,2): check_core_hyp(J)
print('core hypotheses (T)(B)(S)(K)(P)(O) OK for all odd J in 5..401')
def exhaustive(J,lo,hi):
    res=collections.Counter(); fails=[]
    for sizes in itertools.combinations_with_replacement(range(lo,hi+1),J):
        cnt=collections.Counter(sizes)
        if sum(n%2 for n in cnt.values())!=1: continue
        r=run(J,list(sizes)); res[r]+=1
        if r not in('ok','excluded'): fails.append((sizes,r))
        if r=='excluded': res['ex:'+str(sizes)]+=0
    return res,fails
for J,hi in [(5,9),(7,6),(9,5),(11,4),(13,4),(15,3)]:
    res,fails=exhaustive(J,2,hi)
    print('J',J,'sizes 2..%d'%hi,{k:v for k,v in res.items() if not k.startswith('ex:')},'fails',fails[:3])

# test the remark: moving a row of length r from delta_b to delta_a gives Q(a,b)-compatible pair only for b=a+1, r=1 ?
from collections import Counter
def conj(l):
    return [sum(1 for x in l if x>=j) for j in range(1,(max(l) if l else 0)+1)]
res=[]
for a in range(1,13):
    for b in range(a+1,14):
        for r in range(1,b+1):
            lam=[x for x in range(1,b+1) if x!=r]; mu=list(range(1,a+1))+[r]
            pos=Counter(conj(lam))+Counter(conj(mu)); neg=Counter(lam)+Counter(mu)
            want=Counter(list(range(1,a+1))+list(range(1,b+1)))
            if pos==want and neg==want and sum(lam)+len(lam)*0>=0 and len(lam)+max(lam)==len(mu)+max(mu):
                res.append((a,b,r))
print(res)

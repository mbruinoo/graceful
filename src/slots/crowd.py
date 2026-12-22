# crowd.py : the family (((())L)()) : root b with a leaf z and a node w; w carries L leaves and x, x carries one leaf. Slots of b: 0 and f-1 only (Lemma 3); checked by full search
from fam import sets
ms=['((('+'())'+'()'*L+')())' for L in range(1,21)]
r=sets(ms);print(all(s=='1'+'0'*(f-2)+'1' for m,f,s in r),[(L,f,s) for L,(m,f,s) in zip(range(1,21),r)][-1])

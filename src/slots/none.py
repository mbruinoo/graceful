# none.py : at most 3 edges: marked branches with a slot but none left under the mark, exact numbers
from collections import Counter
c=Counter();ex={}
for l in open('out/m3_16.txt'):
    k,m,f,a,s=l.split()
    if k=='A':
        if a=='0' and s!='0': c['A',m.count('(')]+=1
        continue
    i=m.index('*');d=0;kids=0
    for ch in m[i+1:]:
        if ch=='(':
            kids+=d==0;d+=1
        else:
            d-=1
            if d<0: break
    if kids>1: continue                       # p is full: no leaf can be added
    if a=='0' and s!='0': q=('B leaf p' if not kids else 'B inner p',m.count('('));c[q]+=1;ex.setdefault(q,m)
print(sorted(c.items()))

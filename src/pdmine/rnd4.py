# rnd4.py N COUNT SEED: random trees on N nodes (attach to a random node; half of them preferring big nodes), rooted at a random node of degree >= 4 that is NOT of largest degree
import sys,random
sys.path.insert(0,'../pdfind')
from pdlib import canon
n,k,s=map(int,sys.argv[1:]);R=random.Random(s);out=set()
while len(out)<k:
    pref=R.random()<.5;E=[];d=[0]*n
    for i in range(1,n):
        p=R.choices(range(i),[d[j]**2+1 for j in range(i)])[0] if pref else R.randrange(i)
        E.append((p,i));d[p]+=1;d[i]+=1
    c=[v for v in range(n) if 4<=d[v]<max(d)]
    if c: out.add(canon(E,R.choice(c)))
print('\n'.join(sorted(out)))

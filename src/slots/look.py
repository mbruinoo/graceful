import sys
from collections import Counter,defaultdict
C=defaultdict(Counter);ex=defaultdict(list)
for l in open(sys.argv[1]):
    m,f,S,b,j=l.split();f,S,b,j=map(int,(f,S,b,j));n=len(m)//2;a=(1<<f)-1
    assert S&~b==0 and j&~S==0,l
    k='full' if S==a else 'none' if S==0 else 'mid' if f&1 and S==a^(1<<f//2) else 'other'
    c=C[n];c[k]+=1;c[k+' balance exact']+=(b==S);c['miss']+=bin(a&~S).count('1');c['miss explained']+=bin(a&~b).count('1')
    c['bal says none, '+k]+=b==0
    if b!=S: ex[n,k].append((m,f,bin(S),bin(b)))
    c['deg1 root' ]+=m.count('(')>1 and (lambda s:0)(0)
for n in C: print(n,dict(C[n]))
for k in ex:
    if k[0] in(6,7,8,9): print(k,len(ex[k]),ex[k][:14])

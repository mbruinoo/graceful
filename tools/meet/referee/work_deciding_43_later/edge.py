"""barely open words (one inner letter breaks the pattern) at 26-32 nodes, places as fact 3 asks them; own solver, complete answers"""
from small import *; import collections, time
random.seed(int(sys.argv[1])); r=collections.Counter(); t0=time.time()
while time.time()-t0<100:
    L=random.randint(7,14)
    if random.random()<.5: w=''.join(random.choice('13') for _ in range(L)); i=random.randint(3,L-4); w=w[:i]+random.choice('02')+w[i+1:]
    else: w=('02'*9)[random.randint(0,1):][:L]; i=random.randint(3,L-4); w=w[:i]+random.choice('13')+w[i+1:]; w=''.join(random.choice('0123') for _ in range(3))+w[3:-3]+''.join(random.choice('0123') for _ in range(3))
    if not 26<=nodes(w)<=32 or not gd(w): continue
    b=place1(w,0,random.randrange(cnt(w,0)[0])); x=solve(w,b.p['first'],b.p['last'],20); r[x if isinstance(x,str) else 'labelled']+=1
    if x=='none': print('COUNTEREXAMPLE',w,b.p)
print(dict(r))

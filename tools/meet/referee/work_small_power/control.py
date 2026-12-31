import random
from lemma import build
rng=random.Random(2); bad=0
for t in range(200):
    n=rng.randint(30,400); a=[[] for _ in range(n)]
    for i in range(1,n):
        p=rng.randrange(i); a[i].append(p); a[p].append(i)
    try: build(a,rng.choice([4,6,10]),rng,closure=False)
    except AssertionError: bad+=1
print('control (no lca closure): violates on',bad,'of 200')

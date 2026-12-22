import random
random.seed(5)
def w(L,s): return ''.join('0' if (i+s)%2==0 else random.choice('012') for i in range(L))
for _ in range(120): print(w(random.randint(7,12),random.randint(0,1)),w(random.randint(7,12),random.randint(0,1)))

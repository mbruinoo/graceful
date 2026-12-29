# Own lead: "mixed" can be replaced by Lemma 1's own window (letters fourth to fourth from the end), symmetric.
# Every comb below has ONE other letter, on the fourth place from one end, so none is "mixed" in the page's sense.
from ref import *
import random, collections
rng = random.Random(9)
def wide():
    while True:
        w = [rng.choice('13') for _ in range(rng.randrange(9, 14))]
        w[rng.choice([3, -4])] = rng.choice('02'); w = ''.join(w)
        if nn(w) >= 26: assert not good(w); return w
import ref; ref.good = lambda w: '000' not in w and nn(w) >= 26
C = collections.Counter(); n = 0
P = list(TABLE)
while n < 200:
    p = rng.choice(P); pre = (p + '13131313')[:8]; X = pre + wide()
    if not X.startswith(p): continue
    G, Y = wide(), wide()
    while rng.random() < .5 and nn(Y) < 70: Y += '3'; Y = Y if Y[-4] in '02' or Y[3] in '02' else wide()
    k, d = ref.theorem1(G, X, Y); C[k] += 1; n += 1
print(n, 'trees right', dict(C))

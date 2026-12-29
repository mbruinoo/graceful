# The direction of "mixed" in Theorem 3': X' = X minus its start, whose top stretch is read from u as the reverse.
from ref import *
import random
rng = random.Random(5)
def regular(w): return set(w) <= set('13')
P = next(p + '1'*(8-len(p)) for p in TABLE if len(p) >= 5 and set(p[4:]) & set('02'))
tail = list('13'*14); tail[-5] = '2'; tail = ''.join(tail)   # one other letter, fifth from the end
top_X = P + tail                       # X's top stretch read from X's root
R = top_X[::-1]; rest = top_X[len(start_of(top_X)):]
print('start', start_of(top_X), '| R good', good(R), '| tail good', good(top_X[8:]), '| R\' = reverse(rest) good', good(rest[::-1]), '| rest good', good(rest))
def leaf_str(n):
    while True:
        w = ''.join(rng.choice('0123') for _ in range(n))
        if good(w): return w
# children making the side conditions true, then the whole tree built and tested
def find(R_, tries=4000):
    for _ in range(tries):
        a = leaf_str(rng.randrange(14, 22)); b = leaf_str(rng.randrange(14, 40))
        if good(a[8:]) and side_cond(a, b) and good(R_): return (R_, a, b)
X = find(R)
while True:
    Y = leaf_str(rng.randrange(20, 140)); R2 = leaf_str(18)
    if side_cond(X, Y): break
T = (R2, X, Y)
for q in (0, K(T)):
    res = label(T, q); print('built and alpha from the definition:', len(res[0]), 'nodes, root on', q)

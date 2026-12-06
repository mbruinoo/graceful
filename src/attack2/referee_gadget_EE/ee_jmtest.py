# ee_jmtest.py -- is_JM against brute force over all permutations, D <= 7 (every achievable multiset + random others)
import sys, random
from itertools import permutations
from collections import Counter
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from ee_exact import is_JM
for D in range(1, 8):
    yes = set()
    for p in permutations(range(1, D + 1)):
        yes.add(tuple(sorted(Counter(p[i] - (i + 1) for i in range(D)).items())))
    for key in yes: assert is_JM(Counter(dict(key)))
    random.seed(D); neg = 0
    for _ in range(3000):
        X = [random.randint(-(D - 1), D - 1) for _ in range(D)]
        key = tuple(sorted(Counter(X).items()))
        assert is_JM(Counter(X)) == (key in yes); neg += key not in yes
    print("D=%d: %d JMs all accepted; 3000 random multisets agree (%d non-JM)" % (D, len(yes), neg))

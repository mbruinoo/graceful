# Independent check of cvsearch output: replay each witness with lib.py (every insertion checked
# against Lemma IC), check the seed is nested (caterpillar by end insertions), consecutive runs chain,
# and the final tree is isomorphic to the input tree.
import sys
from lib3 import replay, run_word, canon, norm
bad = ok = 0
inp = {}
if len(sys.argv) > 2:
    for l in open(sys.argv[2]):
        f = l.split(); inp[f[0]] = canon([tuple(map(int, x.split('-'))) for x in f[1:]])
for line in open(sys.argv[1]):
    f = line.split(); tag = f[0]; runs = int(f[1].split('=')[1].split('(')[0])
    if runs <= 0: continue
    wit = line.split(' ', 3)[3].strip()
    R = replay(wit); E = None
    seed = R[0][0]
    nested = all(seed[d - 1][0] <= seed[d - 2][0] and seed[d - 1][1] >= seed[d - 2][1] for d in range(2, len(seed) + 1))
    good = nested
    for P, g, r, word in R:
        if E is not None and P != E: good = False
        E, _ = run_word(P, g, r, word)
    good = good and canon(list(E)) == inp.get(tag, tag)
    ok += good; bad += not good
    if not good: print('BAD', tag)
print(f'{sys.argv[1]}: verified {ok}, bad {bad}')

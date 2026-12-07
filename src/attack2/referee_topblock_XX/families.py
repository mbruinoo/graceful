"""Verify B1-B5 for m <= 60, list their splits, negative controls."""
import random
from tb import *

fams = {'B1': (B1, lambda m: 2*m+1), 'B2': (B2, lambda m: 2*m+2), 'B3': (B3, lambda m: 3*m+2),
        'B4': (B4, lambda m: 4*m+1), 'B5': (B5, lambda m: 4*m+2)}
bad = 0
for name, (f, kk) in fams.items():
    for m in range(1, 61):
        if name == 'B3' and m % 2 == 0:
            continue
        b = f(m)
        ok, why = check(b, m)
        if len(b) != kk(m) or not ok:
            bad += 1; print("FAIL", name, m, why)
    print(name, "checked m=1..60", "(odd m only)" if name == 'B3' else "")
# B3 with the addendum's r=(m-1)/2
for m in range(1, 61, 2):
    assert check(B3(m, (m-1)//2), m)[0], m
print("B3 also valid with r=(m-1)/2 for odd m<=59")
# splits
for name, (f, kk) in fams.items():
    for m in [1, 2, 3, 4, 5, 7, 10]:
        if name == 'B3' and m % 2 == 0: continue
        b = f(m)
        print(name, "m=%d" % m, "splits:", splits(b, m))
# claimed splits for all m <= 60
for m in range(1, 61):
    assert is_split(B2(m), 2*m+1)
    assert is_split(B5(m), 3*m+1)
    for name, (f, kk) in fams.items():
        if name == 'B3' and m % 2 == 0: continue
        assert is_split(f(m), m + 2*kk(m))
print("ladder split 2m+1, B5 split 3m+1, top split: all m<=60")
# negative controls
for m in range(2, 61, 2):
    for r in range(m):
        assert not check(B3(m, r), m)[0]
print("NEG: B3 recipe fails for every even m<=60 and every rotation r")
random.seed(1)
caught = 0
for t in range(2000):
    name = random.choice(list(fams)); m = random.randrange(1, 30)
    if name == 'B3' and m % 2 == 0: m += 1
    b = fams[name][0](m)
    i = random.randrange(len(b)); u, v = b[i]
    mode = random.randrange(3)
    if mode == 0: b[i] = (v, u)            # swap inner/outer
    elif mode == 1: b[i] = (u + 1, v)
    else:
        j = random.randrange(len(b))
        if j == i: continue
        b[i], b[j] = (b[i][0], b[j][1]), (b[j][0], b[i][1])  # swap outers
        if b[i] == (u, v): continue
    if not check(b, m)[0]: caught += 1
    else: print("mutant accepted", name, m, mode)
print("NEG: mutants rejected:", caught)
print("bad", bad)

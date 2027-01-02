"""Section 2.4, "heads stay high", followed along single chains of heads far longer than any tree we can build:
l = 3^k-ish paths, k to 1000, exact integers, every cut at the top end 3G of its range. The chain goes from head l upwards
(head j was cut from head i = (j+1)//3, as cut number j-3i+2)."""
import random
def chain(l, F, D3, rng=None):
    js, j = [], l
    while j > 1: js.append(j); j = (j+1)//3
    h = 10**4*F//(2*D3)*(2*D3)
    for j in reversed(js):
        i = (j+1)//3; c = j-3*i+1               # c = 0, 1, 2 cuts of path i come before this one
        x = 3*i*F//l
        h -= (c+2)*x                            # c earlier cuts lower h by x each, this one by 2x
        assert 2*i <= j
    return h, len(js)
worst, longest = 10**9, 0
for k in list(range(1, 60))+[100, 300, 1000]:
    for d in (0, 1, -2, 3**(k//2)*3, -3**(k//2)*3):
        for l in (3**k+d, (3**(k+1)-1)//2+3*d):
            l -= (l-1) % 3
            if l < 1: continue
            s = 14*l+9; F = 2**226*s
            h, n = chain(l, F, 2**138); worst, longest = min(worst, h*1000//F/1000), max(longest, n)
            assert h >= 9980*F
print('lowest head / F:', worst, '; longest chain:', longest, 'heads')

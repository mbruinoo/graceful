# The constants: forests, broom construction, step 3, step 4, A0 and the final logarithm.
from math import log2, factorial, e
from itertools import combinations
import random

def lg(x):
    return log2(x)

worst = 9e9
for J in range(2, 400):
    C1 = (4 * J) ** J; C2 = (12 * J) ** J
    # step 3: e^k C1 + (k-1)^k <= C2, k <= J (e < 2.7183)
    for k in range(2, J + 1) if J < 30 else (2, J):
        assert 27183 ** k * C1 + (k - 1) ** k * 10000 ** k <= C2 * 10000 ** k
        m = max(k, 3)
        assert m ** m <= 2 * (3 * J) ** J                      # 1/c0
    n0bits = 2 * J * J * (14 + lg(J))
    assert n0bits > 4 * lg(J + 1) + 3 * J * lg(12 * J) + 1     # step 4
    assert n0bits > lg(4 * J) + 1                              # step 1
    logA0 = J * (J + 1) / 2 + J * lg(J) + 2 * J * lg(2 * J) + J * J / 2 + lg(8 * J) + 5 * J + J * J * lg(12 * J)
    tot = logA0 + J / 2 * lg(12 * J) + J * lg(3 * J)
    written = J * J * (1 + lg(12 * J)) + 4 * J * lg(J) + J / 2 * lg(12 * J) + 9.6 * J + 3 + lg(J)
    assert tot <= written <= J * J * (14 + lg(J))
    assert 2 * tot < n0bits
    assert (written - J * J * (1 + lg(12 * J))) / J ** 2 < 9.1 < 13 - lg(12)
    worst = min(worst, n0bits - 2 * tot)
print("constants pass for J = 2..399; least spare bits in n0:", round(worst, 1))

# broom and star are terms with one pair from each D_i, all nodes different
cnt = 0
for J in range(2, 13):
    for k in range(2, J + 1):
        for I in combinations(range(1, J + 1), k):
            if max(I) != J:
                continue
            star = [(("lo", 0), ("hi", i - 1)) for i in I]
            forests = [star]
            if k >= 4:
                br = star[:3]; x = I[2] - 1; side = "hi"
                for i in I[3:]:
                    y = i - 1 - x
                    other = "lo" if side == "hi" else "hi"
                    br.append(((side, x), (other, y)))
                    x, side = y, other
                forests.append(br)
            for E in forests:
                nodes = {v for ed in E for v in ed}
                assert len(nodes) == k + 1 and len(E) == k
                for (ed, i) in zip(E, I):
                    d = dict(ed)
                    assert d["lo"] + d["hi"] == i - 1 and d["lo"] >= 0 and d["hi"] >= 0
                deg = sorted(sum(v in ed for ed in E) for v in nodes)
                if E is not star:
                    assert deg == [1, 1, 1] + [2] * (k - 3) + [3]
                cnt += 1
print("star/broom constructions checked:", cnt)

# x_beta add up to at most s: all splits of e = k+s into blocks
def comps(n):
    if n == 0:
        yield []
    for a in range(1, n + 1):
        for r in comps(n - a):
            yield [a] + r
for k in range(2, 9):
    for s in range(0, 8):
        for c in comps(k + s):
            assert sum(max(a - k, 0) for a in c) <= s
print("excess-sum check passes")

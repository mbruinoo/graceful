# Independent check of dmine section 2: run-count formula for the two intermediates of a two-leaf (D) move,
# and "essential iff T5b condition".
import sys
from collections import Counter
from lines import graceful_lines
def remove(line, R):
    keep = [e for e in line if e[0] not in R and e[1] not in R]
    sh = lambda x: x - sum(1 for r in R if r < x)
    return [(sh(a), sh(b)) for a, b in keep]
def over(e, x):
    return min(e) < x < max(e)
def runs(s, ch):
    return sum(1 for i, c in enumerate(s) if c == ch and (i == 0 or s[i-1] != ch))
def defect(n1, ls):
    """number of doubled values if lengths are 1..n1-1 with some values doubled and equally many missing; else None"""
    c = Counter(ls)
    if any(x < 1 or x > n1 - 1 or c[x] > 2 for x in c): return None
    dbl = sum(1 for x in c if c[x] == 2); miss = sum(1 for x in range(1, n1) if c[x] == 0)
    return dbl if dbl == miss else None
def bands(n1, ls):
    """list of (doubled, missing) as the run picture predicts is checked separately: return sorted doubled, missing"""
    c = Counter(ls)
    return sorted(x for x in c if c[x] == 2), sorted(x for x in range(1, n1) if c[x] == 0)
N = int(sys.argv[1])
tot = dict(moves=0, bad=0, ess=0, essbad=0, parsebad=0, bandbad=0)
hist = Counter()
for n in range(3, N + 1):
    for line in graceful_lines(n):
        deg = Counter(v for e in line for v in e)
        leaves = [v for v in range(n) if deg[v] == 1]
        bylen = {abs(a - b): (a, b) for a, b in line}
        for i in range(len(leaves)):
            for j in range(i + 1, len(leaves)):
                u, v = leaves[i], leaves[j]
                both = remove(line, {u, v})
                if sorted(abs(a - b) for a, b in both) != list(range(1, n - 2)): continue
                eu = next(e for e in line if u in e); ev = next(e for e in line if v in e)
                du, dv = abs(eu[0]-eu[1]), abs(ev[0]-ev[1])
                if du < dv: x1, x2, d1, d2 = u, v, du, dv
                else: x1, x2, d1, d2 = v, u, dv, du
                tot['moves'] += 1
                J = int(over(bylen[d1], x2)); I = int(over(bylen[d2], x1))
                # parse the middle word (k values) into s, l, B
                ks = [(int(over(bylen[w], x1)), int(over(bylen[w], x2))) for w in range(d1 + 1, d2)]
                letters = []; strA = [str(J)]; strB = []
                p = 0; ok = True
                while p < len(ks):
                    a, b = ks[p]
                    if a + b == 1:
                        letters.append('s' if a else 'l'); strA.append('0' if a else '1'); strB.append('1' if a else '0'); p += 1
                    elif a + b == 0 and p + 1 < len(ks) and ks[p+1] == (1, 1):
                        letters.append('B'); strA += ['0', '1']; strB += ['0', '1']; p += 2
                    else:
                        ok = False; break
                if not ok: tot['parsebad'] += 1; continue
                strB.append(str(I))
                dA_pred = runs(strA, '1'); dB_pred = runs(strB, '0')
                # actual intermediates on n-1 dots
                A = [abs(a - b) for a, b in remove(line, {x2})]
                B = [abs(a - b) for a, b in remove(line, {x1})]
                dA, dB = defect(n - 1, A), defect(n - 1, B)
                if dA != dA_pred or dB != dB_pred:
                    tot['bad'] += 1; print('mismatch', line, x1, x2, strA, strB, dA, dB)
                # band positions for side A: each run p..q of drops (in length coordinates d1..d2-1) gives doubled p-1, missing q
                lens_ = list(range(d1, d2)); s = strA
                predd, predm = [], []
                for k in range(len(s)):
                    if s[k] == '1' and (k == 0 or s[k-1] == '0'): predd.append(lens_[k] - 1)
                    if s[k] == '1' and (k == len(s) - 1 or s[k+1] == '0'): predm.append(lens_[k])
                if bands(n - 1, A) != (sorted(predd), sorted(predm)): tot['bandbad'] += 1
                t = letters.count('l') + letters.count('B')
                ess = dA >= 1 and dB >= 1
                t5b = t >= 1 or (t == 0 and I == 0 and J == 1)
                tot['ess'] += ess
                if ess != t5b: tot['essbad'] += 1
                hist[(dA, dB)] += 1
    print(n, tot, flush=True)
print(sorted(hist.items())[:12])
# Direction of the bands: on each side, pair the doubled and missing values run by run and record which is larger.
if len(sys.argv) > 2:
    side = Counter()
    for n in range(3, int(sys.argv[2]) + 1):
        for line in graceful_lines(n):
            deg = Counter(v for e in line for v in e); leaves = [v for v in range(n) if deg[v] == 1]
            for i in range(len(leaves)):
                for j in range(i + 1, len(leaves)):
                    u, v = leaves[i], leaves[j]
                    if sorted(abs(a - b) for a, b in remove(line, {u, v})) != list(range(1, n - 2)): continue
                    du = abs(next(e for e in line if u in e)[0] - next(e for e in line if u in e)[1])
                    dv = abs(next(e for e in line if v in e)[0] - next(e for e in line if v in e)[1])
                    x1, x2 = (u, v) if du < dv else (v, u)
                    for name, gone in (('A(keep short)', x2), ('B(keep long)', x1)):
                        dbl, miss = bands(n - 1, [abs(a - b) for a, b in remove(line, {gone})])
                        for D, M in zip(dbl, miss):
                            side[(name, 'doubled<missing (down)' if D < M else 'doubled>missing (up)')] += 1
    print(dict(side))

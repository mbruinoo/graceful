# Independent check of bandfix B1-B5, the sorted-matching lemma, and the top-band corollary.
import sys
from lines import graceful_lines, band_lines, insert
def classify(n1, ls):
    # ls: lengths of a line on n1 dots
    want = list(range(1, n1))
    s = sorted(ls)
    if s == want: return ('G',)
    from collections import Counter
    c = Counter(s)
    if any(x < 1 or x > n1 - 1 for x in s): return ('X',)
    dbl = [x for x in c if c[x] == 2]; miss = [x for x in want if c[x] == 0]
    if len(dbl) == 1 and len(miss) == 1 and all(c[x] <= 2 for x in c):
        D, M = dbl[0], miss[0]
        return ('down', D, M) if D < M else ('up', D, M)
    return ('X',)
def run(N):
    stats = dict(B1=0, B2=0, B12bad=0, lemmabad=0, topband=0, toprepaired=0, B45=0, B45bad=0, gracefulB45=0, downmade=0, upmade=0)
    for n in range(2, N + 1):
        # one-band lines: B1, B2, lemma, corollary
        for D, M, line in band_lines(n):
            L = [abs(a - b) for a, b in line]
            for g in range(n + 1):
                sh = [ (min(a,b) < g <= max(a,b)) for a, b in line ]
                # sorted-matching lemma
                order = sorted(range(n - 1), key=lambda i: (L[i], sh[i]))
                newl = [L[i] + sh[i] for i in order]
                if any(newl[i] > newl[i+1] for i in range(n - 2)): stats['lemmabad'] += 1
                for p in range(n):
                    e = abs(g - (p if p < g else p + 1))
                    nl = [L[i] + sh[i] for i in range(n - 1)] + [e]
                    actual = sorted(nl) == list(range(1, n + 1))
                    S = [L[i] for i in range(n - 1) if sh[i]]
                    U = [L[i] for i in range(n - 1) if not sh[i]]
                    if D < M:
                        pred = (e >= M + 1 and S.count(D) == 1 and U.count(D) == 1
                                and all(x in S for x in range(D + 1, M)) and all(x not in U for x in range(D + 1, M))
                                and all((x >= e) == True for x in S if not (D <= x <= M - 1))
                                and all(x < e for x in U if not (D <= x <= M - 1)))
                        if M == n - 1:
                            stats['topband'] += 1
                            if actual: stats['toprepaired'] += 1
                    else:
                        pred = (e <= M and S.count(D) == 1 and U.count(D) == 1
                                and all(x in U and x not in S for x in range(M + 1, D))
                                and all(x >= e for x in S) and all(x < e for x in U if not (M + 1 <= x <= D)))
                    stats['B1' if D < M else 'B2'] += 1
                    if actual: stats['rep_down' if D < M else 'rep_up'] = stats.get('rep_down' if D < M else 'rep_up', 0) + 1
                    if pred != actual: stats['B12bad'] += 1
        # graceful lines: B4, B5
        for line in graceful_lines(n):
            L = [abs(a - b) for a, b in line]
            for g in range(n + 1):
                S = set(L[i] for i in range(n - 1) if min(line[i]) < g <= max(line[i]))
                for p in range(n):
                    e = abs(g - (p if p < g else p + 1))
                    nl = [abs(a - b) for a, b in insert(n, line, g, p)]
                    act = classify(n + 1, nl)
                    Top = set(range(e, n))
                    pred = ('X',)
                    if S == Top: pred = ('G',)
                    elif S <= Top:
                        hole = sorted(Top - S)
                        if hole == list(range(hole[0], hole[-1] + 1)):
                            pred = ('down', hole[0], hole[-1] + 1)
                    elif S >= Top:
                        extra = sorted(S - Top)
                        if extra == list(range(extra[0], extra[-1] + 1)):
                            pred = ('up', e if False else None, None)
                            pred = ('up', extra[-1] + 1, extra[0])  # D = top of block + 1, M = bottom
                    stats['B45'] += 1
                    if act[0] == 'down': stats['downmade'] += 1
                    if act[0] == 'up': stats['upmade'] += 1
                    if pred != act: stats['B45bad'] += 1; print('B45 mismatch', n, line, g, p, pred, act)
        print(n, stats, flush=True)
run(int(sys.argv[1]))

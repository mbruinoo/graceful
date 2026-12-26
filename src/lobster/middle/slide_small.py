"""The counting step behind the four-piece statement, with no table and no Statement T.
Slide the window M' = [i, j): the shortest one from i with more than p nodes on side 0. It is light: at most q nodes on side 1.
i is GOOD if some M = [i, k) has exactly p nodes on side 0 and at most q-1 on side 1.
How long can a run of light windows without a good one be?  Letters at both ends are chosen by an adversary.
State: side of the letter i, side of the letter j, over = a(M')-p (1 or 2), room = q-b(M') (0.. , 4 stands for more), last letters of M' while the count stays the same."""
import sys
from collections import defaultdict
def cn(l, side): own, oth = (1, 0) if l == 0 else (1, 1) if l == 1 else (2, 1); return (own, oth) if side == 0 else (oth, own)
CAP = 4
def good(over, room, tail, sj):  # tail: last letters of M', newest last; sj side of the next letter after M'
    a, b, s = over, -room, sj
    for l in reversed(tail):
        s ^= 1; x, y = cn(l, s); a -= x; b -= y
        if a < 0: return False
        if a == 0 and b <= -1: return True
    return False
def grow(over, room, tail, sj):  # add letters until more than p
    out, st = [], [(over, room, tail, sj)]
    while st:
        o, r, t, s = st.pop()
        if o >= 1: out.append((o, r, t, s)); continue
        for l in (0, 1, 2):
            if l == 0 and t[-2:] == (0, 0): continue
            x, y = cn(l, s); st.append((o + x, r - y, (t + (l,))[-4:], s ^ 1))
    return out
# start: every light window
start = {(si, sj, o, r, t) for si in (0, 1) for sj in (0, 1) for r in range(CAP + 1) for o in (1, 2)
         for t in [(a, b, c, d) for a in range(3) for b in range(3) for c in range(3) for d in range(3)] if (0, 0, 0) not in (t[:3], t[1:]) and cn(t[-1], sj ^ 1)[0] >= o}
bad = {s for s in start if not good(s[2], s[3], s[4], s[1])}
E = defaultdict(set); lab = {}
for s in bad:
    si, sj, o, r, t = s
    for l in (0, 1, 2):  # the letter i leaves
        x, y = cn(l, si)
        for o2, r2, t2, sj2 in grow(o - x, r + y, t, sj):
            if r2 < 0: continue  # heavy
            n = (si ^ 1, sj2, o2, min(r2, CAP), t2)
            if n in bad: E[s].add(n); lab[s, n] = l
# states on cycles or between them
alive = set(bad); ch = True
while ch: ch = False; k = {s for s in alive if not (E[s] & alive)}; ch = bool(k); alive -= k
back = defaultdict(set)
for s in E:
    for n in E[s]: back[n].add(s)
ch = True
while ch: k = {s for s in alive if not (back[s] & alive)}; ch = bool(k); alive -= k
sys.setrecursionlimit(10000); memo = {}
def far(s):
    if s in alive: return 0
    if s not in memo: memo[s] = 1 + max([far(n) for n in E[s]], default=0)
    return memo[s]
print("light windows without a good M:", len(bad), "states; longest run outside endless slides:", max(map(far, bad)))
print("endless slides:", len(alive), "states; letters leaving on the left:", sorted({(s[0], lab[s, n]) for s in alive for n in E[s] & alive}), "(side, letter); last letters of the window:", sorted({(s[1], s[4]) for s in alive}))
# the longest run without a good window in a word with no S equal 1s and no S alternating 2 0 2 0 .. in a row (seen on the left end of the window)
def step(c, l):  # c = (length of the 1-stretch, length of the 2 0-stretch, last letter)
    return (c[0] + 1 if l == 1 else 0, 0 if l == 1 else c[1] + 1 if c[2] in (0, 2) and c[2] != l else 1, l)
def longest(S):
    memo, on = {}, set()
    def f(s, c):
        k = (s, c)
        if k in on: return 10**6
        if k not in memo:
            on.add(k); b = 0
            for l in (0, 1, 2):
                d = step(c, l)
                if max(d[:2]) >= S: continue
                for n in E[s]:
                    if (s, l, n) in edges: b = max(b, f(n, d))
            on.discard(k); memo[k] = b + 1
        return memo[k]
    return max(f(s, (0, 0, None)) for s in bad)
edges = set()
for s in bad:
    si, sj, o, r, t = s
    for l in (0, 1, 2):
        x, y = cn(l, si)
        for o2, r2, t2, sj2 in grow(o - x, r + y, t, sj):
            n = (si ^ 1, sj2, o2, min(r2, CAP), t2)
            if r2 >= 0 and n in bad: edges.add((s, l, n))
for S in (6, 8, 10): print("no stretch of", S, "letters: at most", longest(S), "windows in a row without a good one")

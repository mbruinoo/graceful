"""Lemma W from the committed list: every labelling tested from the definition, then every surrounding of every off-spine node
must offer four neighbouring kappa.   python3 lemmaw.py ../check_lobster_every/lemmaW.txt"""
import sys, itertools
def build(word):
    colour, edges, start, prev = [], [], [], None
    for i, ch in enumerate(word):
        s = i & 1; v = len(colour); start.append(v); colour.append(s)
        if prev is not None: edges.append((prev, v))
        prev = v
        if ch != '0':
            m = len(colour); colour.append(1 - s); edges.append((v, m))
            for _ in range(int(ch) - 1): edges.append((m, len(colour))); colour.append(s)
    return colour, edges, start
windows = {}; count = 0
for line in open(sys.argv[1]):
    word, x, typ, kap, a, *pl = line.split(); x, typ, kap, a = map(int, (x, typ, kap, a)); pl = list(map(int, pl))
    colour, edges, start = build(word); n = len(colour)
    assert len(pl) == n and '000' not in word
    size = [colour.count(0), colour.count(1)]
    for s in (0, 1): assert sorted(pl[v] for v in range(n) if colour[v] == s) == list(range(size[s]))
    assert sorted(pl[u] + pl[v] for u, v in edges) == list(range(n - 1))
    off = x - start[a]; assert 1 <= off <= int(word[a])
    after = start[a] + int(word[a]) + 1
    outside = [v for v in range(n) if colour[v] == colour[x] and (v >= after or (typ == 0 and v < start[a]))]
    assert pl[x] - len(outside) == kap and -7 <= kap <= 5
    first, last = start[0], start[-1]
    assert (pl[first] if typ == 0 else size[colour[first]] - 1 - pl[first]) <= 8 and pl[last] <= 8
    assert n - (int(word[a]) + 1) <= 18
    # no side of B has more than 15 nodes, or 12 outside v's letter (used in the size bounds)
    inside = [colour[v] for v in range(start[a], after)]
    assert max(size) <= 15 and max(size[s] - inside.count(s) for s in (0, 1)) <= 12
    count += 1
    windows.setdefault((word[a], off, typ), []).append((word[:a][::-1], word[a + 1:], kap))
readings = 0
def close(letter, off, typ, left, right):          # left, right: letters read outward from v's letter
    global readings
    got = {k for l, r, k in windows[letter, off, typ] if left.startswith(l) and right.startswith(r)}
    if any(all(k + j in got for j in range(4)) for k in got): readings += 1; return
    weigh = lambda s: sum(int(c) + 1 for c in s)
    assert weigh(left) + weigh(right) < 40, ('open', letter, off, typ, left, right)
    grow_left = weigh(left) <= weigh(right)
    for c in '0123':
        l, r = (left + c, right) if grow_left else (left, right + c)
        if '000' not in l[::-1] + letter + r: close(letter, off, typ, l, r)
for letter, off in (('1', 1), ('2', 1), ('2', 2), ('3', 1), ('3', 2)):   # (3, 3) is the twin of (3, 2)
    for typ in (0, 1): close(letter, off, typ, '', '')
print('Lemma W: %d labellings tested, %d readings, 0 open; no side of a window has more than 15 nodes (12 outside v\'s letter)' % (count, readings))

#!/usr/bin/env python3
"""Route C, the case "W is inside" with the shift by one (notes/zero_middle_case.md, section 1),
carried out as written.  Tree near v: q0 = v, q1, ..., q_m have degree 2 (so W = {q0..q_m}),
v's other neighbour t and every other node have odd degree.  Path rule of opening_B section 6:
place in turn h = x+y; next path node goes on right y and pays x+y, the one after on left x+1
and pays x+1+y; if right y is used, h is paid separately, by a spare of a branch node on left
u <= 0.3h put on right h-u.  The only nodes with a spare are the q_i with i > m."""

def run(m, ell=1000):
    left, right = {0: 0}, {}          # number -> path index (or 't', 'filler', 'spare')
    num = {0: ('L', 0)}
    x = y = 0
    i = 0                             # last path node placed
    shifted = False
    spent = set()
    while i < 2 * ell - 1:
        nxt = i + 1
        h = x + y if nxt % 2 else x + 1 + y
        if nxt == m and not shifted:
            # v pays the place in turn with t on right h
            assert h not in right
            right[h] = 't'; shifted = True
            if nxt % 2:               # q_m would have gone right y
                if y not in right:
                    right[y] = 'filler'
                y += 1
            else:                     # q_m would have gone left x+1
                x += 1; left[x] = 'filler'
            continue
        if nxt % 2:                   # goes right
            if y in right:            # "if right y is used, pay h separately and raise y"
                cand = [u for u, k in sorted(left.items())
                        if isinstance(k, int) and k > m and u <= .3 * h
                        and u not in spent and h - u not in right and h - u >= y]
                if not cand:
                    return ('NO SPARE', h, y)
                u = cand[0]; spent.add(u); right[h - u] = 'spare'; y += 1
                continue
            right[y] = nxt; num[nxt] = ('R', y)
        else:
            x += 1; left[x] = nxt; num[nxt] = ('L', x); y += 1
        i = nxt
    N = (m + 1 + 1) % 2               # N = |W|+1 mod 2
    tot = sum(a if s == 'L' else N - a for k, (s, a) in num.items() if k <= m)
    return ('done', 'sum over W even' if tot % 2 == 0 else 'sum over W ODD')

def unshifted_sum(m):
    N = m % 2
    return sum((k // 2) if k % 2 == 0 else N - k // 2 for k in range(m + 1)) % 2

if __name__ == '__main__':
    bad, good = [], []
    for m in range(1, 200):
        if unshifted_sum(m) == 0:
            continue                  # no shift needed
        r = run(m)
        (bad if r[0] == 'NO SPARE' or 'ODD' in r[1] else good).append((m, r))
    print('m with an odd sum, m < 200: %d fail, %d go through' % (len(bad), len(good)))
    print('first failures:', bad[:6])
    print('largest failing m:', max((m for m, _ in bad), default=None))

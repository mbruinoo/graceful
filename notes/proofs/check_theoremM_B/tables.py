#!/usr/bin/env python3
"""Reads the starts printed in section 4 of theoremM_B.md and checks each line as printed: ends filled,
the edges pay 0, 1, 2, ... in the printed order, f's next slot pays the next place."""
import re
txt = open('../theoremM_B.md', encoding='utf-8').read(); n = 0
for line in txt.splitlines():
    m = re.match(r'\| ([^{|]*)\{(.*?) \\\| (.*?)\} \| (.*)', line)
    if not m: continue
    name = m[1].strip(); L = [x.strip() for x in m[2].split(',')]; R = [x.strip() for x in m[3].split(',')]
    edges = next(c for c in m[4].split(' | ') if re.search(r'\w′?–', c))
    X = L.index('f'); Y = len(R); left = {x: i for i, x in enumerate(L)}; right = {x: i for i, x in enumerate(R)}
    assert '–' not in L[:X] and (L[0] == 'v' or R[0] == 'v'), name
    if 'paid but' in edges: places = [left['f'] + right['v']]
    else:
        places = []
        for e in edges.split(', '):
            a, b = e.strip(' |').split(' ')[0].split('–')
            if a in right: a, b = b, a
            places.append(left[a] + right[b])
    if name == '5Ap': pass
    assert places == list(range(X + Y)), (name, places, X + Y); n += 1
print(f'{n} starts on the page pass as printed')

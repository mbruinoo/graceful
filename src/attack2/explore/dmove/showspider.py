# showspider.py FILE [TAG...] : for spider builds found by dfind, print the final labelling leg by leg
# (labels from the centre outwards) and the step list with which legs each D step feeds.
import sys
from collections import defaultdict

def legs_of(tree):
    E = [tuple(map(int, e.split('-'))) for e in tree]
    A = defaultdict(list)
    for a, b in E: A[a].append(b); A[b].append(a)
    c = max(A, key=lambda v: len(A[v]))
    L = []
    for w in A[c]:
        seq = [w]; prev = c
        while len(A[seq[-1]]) == 2:
            nx = [x for x in A[seq[-1]] if x != prev][0]; prev = seq[-1]; seq.append(nx)
        L.append(seq)
    return c, L

for line in open(sys.argv[1]):
    p = line.split(); tag = p[0]
    if len(sys.argv) > 2 and tag not in sys.argv[2:]: continue
    if 'status=found' not in line: print(tag, 'not found'); continue
    F = dict(t.split('=', 1) for t in p[1:] if '=' in t and not t.startswith('tree'))
    tree = line.split('tree=')[1].split()
    fm = list(map(int, F['final'].split(',')))
    lab = {v: i for i, v in enumerate(fm)}
    c, L = legs_of(tree); m = len(fm) - 1
    print(f'{tag}  m={m}  centre label {lab[c]}')
    for k, seq in enumerate(L):
        print(f'  leg {k} (len {len(seq)}):', ' '.join(str(lab[v]) for v in seq))
    print('  steps:', F['steps'])

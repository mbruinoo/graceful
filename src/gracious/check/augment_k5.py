"""Add to the k=5 list the piece it lacks (two 2-edge legs at one node, one leaf at another),
with labellings found by brute force, to see whether the list then closes.  Writes to $OUT."""
import os, gzip, json, sys
from brute_label import search
from check_a import check_line
from common import load
cuts = [(0, '(())(())'), (1, '()')]
d = {'k': 5, 'cuts': [[0, '(())(())', 0], [1, '()', 1]],
     'lab': {str(t): search(5, cuts, (0, t)) for t in range(5)}, 'repair': {}}
check_line(5, d, {'lab': 0, 'rep': 0})
with gzip.open(os.path.join(os.environ['OUT'], 'cert_k5_aug.jsonl.gz'), 'wt') as f:
    for x in load('../cert_k5.jsonl.gz') + [d]:
        f.write(json.dumps(x) + '\n')
print('added line', json.dumps(d))

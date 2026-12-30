"""Delete lines from a list and see that (B) reports failure."""
import sys, gzip, json, os, subprocess
from common import load
k = int(sys.argv[1])
texts = [['(())(())(())'], ['()()()()()()'], ['()()()()'], ['()()()()()']][int(sys.argv[2])]
out = os.path.join(os.environ['OUT'], 'mut.jsonl.gz')
src = load(os.environ.get('SRC') or '../cert_k%d.jsonl.gz' % k)
kept = [d for d in src if not (len(d['cuts']) == 1 and d['cuts'][0][1] in texts)]
with gzip.open(out, 'wt') as f:
    f.writelines(json.dumps(d) + '\n' for d in kept)
print('removed %d line(s) %s from k=%d' % (len(src) - len(kept), texts, k), flush=True)
subprocess.run([sys.executable, 'centroid.py', str(k)], env=dict(os.environ, CERT=out))

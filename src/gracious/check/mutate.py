"""Controls: plant a fault in a list and see that the check meant to catch it fails.
usage: OUT=/some/dir python3 mutate.py K [MAXEDGES]     (exits 1 if any control does not fail)"""
import sys, gzip, json, os, subprocess, copy
from common import load, parse_forest, size

k = int(sys.argv[1]); maxe = int(sys.argv[2]) if len(sys.argv) > 2 else k + 3
out = os.path.join(os.environ['OUT'], 'mut%d.jsonl.gz' % k)
src = load(os.environ.get('SRC') or '../cert_k%d.jsonl.gz' % k)
edges = lambda d: sum(size(b) for c in d['cuts'] for b in parse_forest(c[1]))

def spoil(field):
    lines = copy.deepcopy(src)
    d = next(d for d in lines if d.get(field))
    key = sorted(d[field])[0]
    L = d['lab'][key] if field == 'lab' else d['repair'][key][1][0]
    L[0] = (L[0] + 1) % k
    return lines, 1

def drop(test):
    lines = [d for d in src if not test(d)]
    return lines, len(src) - len(lines)

controls = [('one %s number changed' % f, spoil(f), ['check_a.py', str(k), out], 1, ', 1 bad lines')
            for f in ('lab', 'repair') if any(d.get(f) for d in src)]
controls += [('one-node lines removed', drop(lambda d: len(d['cuts']) == 1), ['small.py', str(k), str(maxe)], 2, 'FAILS'),
            ('lines taking %d edges removed' % k, drop(lambda d: edges(d) == k), ['small.py', str(k), str(maxe)], 2, 'FAILS')]
if k in (2, 3):
    controls.append(('first line removed, all sizes', drop(lambda d: d is src[0]), ['centroid.py', str(k)], 2, 'large sizes not settled'))
failed = 0
for cmd in (['check_a.py', str(k), '../cert_k%d.jsonl.gz' % k], ['small.py', str(k), str(maxe)]):   # untouched list
    r = subprocess.run([sys.executable] + cmd, env=dict(os.environ, CERT=cmd[-1] if cmd[0] == 'check_a.py' else '../cert_k%d.jsonl.gz' % k), capture_output=True, text=True)
    failed += r.returncode != 0
    print('k=%d, untouched list, %s: %s' % (k, cmd[0], 'passes' if r.returncode == 0 else 'FAILS\n' + r.stdout[-600:] + r.stderr[-600:]), flush=True)
for name, (lines, changed), cmd, code, mark in controls:
    assert changed > 0, 'control "%s" plants nothing' % name
    with gzip.open(out, 'wt') as f:
        f.writelines(json.dumps(d) + '\n' for d in lines)
    r = subprocess.run([sys.executable] + cmd, env=dict(os.environ, CERT=out), capture_output=True, text=True)
    ok = r.returncode == code and mark in r.stdout
    failed += not ok
    print('k=%d, %s (%d line(s)), %s: %s' % (k, name, changed, cmd[0], 'fails as it should' if ok else 'NOT CAUGHT\n' + r.stdout[-600:] + r.stderr[-600:]), flush=True)
os.remove(out)
sys.exit(1 if failed else 0)

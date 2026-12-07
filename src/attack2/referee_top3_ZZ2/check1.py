from common import *
import itertools, os
Z='/tmp/claude-0/zz/'
for m in (1,2,3,4):
    k = 2*m+1
    fn = Z+f'b_{m}_{k}.txt'
    if not os.path.exists(fn): print('missing', fn); continue
    blocks = read_blocks(fn)
    S = cp(m)
    print(f'm={m} k={k}: enumerated={len(blocks)} #CP={len(S)} CP^2={len(S)**2}')
    n = 2*m+1
    B = list(range(m+1, 3*m+2)); C = list(range(3*m+2, 5*m+3)); A = list(range(5*m+3, 7*m+4))
    bad = 0; seen = set(); pairs = set()
    for bl in blocks:
        assert valid(bl, m)
        ok = all(x2 < x3 < x1 for (x1,x2,x3) in bl)  # zigzag: up, down, up
        ok &= sorted(l[1] for l in bl) == B and sorted(l[2] for l in bl) == C and sorted(l[0] for l in bl) == A
        ok &= sorted(abs(l[1]-l[2]) for l in bl) == B and sorted(abs(l[0]-l[1]) for l in bl) == C
        # extract sigma,tau
        d = {l[1]: l for l in bl}
        sig = tuple(d[m+i][2]-2*m-i for i in range(1,n+1)); tau = tuple(d[m+i][0]-4*m-1-i for i in range(1,n+1))
        ok &= sig in set(S) and tau in set(S)
        if not ok: bad += 1
        pairs.add((sig,tau)); seen.add(tuple(sorted(bl)))
    print('  form failures', bad, 'distinct (sig,tau) pairs from blocks', len(pairs))
    # converse
    conv = 0; Sset = set(S)
    built = set()
    for sg in S:
        for ta in S:
            bl = block_from(m, sg, ta)
            if not valid(bl, m): conv += 1
            built.add(tuple(sorted(bl)))
    print('  converse invalid blocks', conv, 'built distinct', len(built), 'equal to enumerated set:', built == seen)

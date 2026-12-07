"""Independent cross-check: rebuild every k with referee AA's own families and merge (referee_topblock4_AA/ref.py:
H2, H5, H8, merge) from this folder's stored bases only, and check with AA's valid() and replay().
usage: python3 crosscheck.py m K"""
import sys, os, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'referee_topblock4_AA'))
import ref
m, K = int(sys.argv[1]), int(sys.argv[2])
B = json.load(open(os.path.join(HERE, 'bases5.json')))
Hf = {2: ref.H2, 5: ref.H5, 8: ref.H8}
def block(e, T):
    st = B[f"{m}:{e}"]
    if str(T) in st: return [tuple(x) for x in st[str(T)]]
    ep = 2 - e
    for s in (1, 4, 7):
        Tp, r = divmod(T - s - ep, 3)
        if r == 0 and Tp % 3 == (-ep) % 3:
            return ref.merge(block(ep, Tp), Tp, 2*Tp + ep, Hf[s + 1](Tp), 2*Tp + s)
bad = []
for k in range(2*m + 1, K + 1):
    if str(k) in B.get(f"{m}:direct", {}): L = [tuple(x) for x in B[f"{m}:direct"][str(k)]]; T = None
    else:
        e = [e for e in (1, -1, 3) if (k + (m - e)//2) % 3 == (-e) % 3][0]; T = k + (m - e)//2
        L = block(e, T)
    ok = len(L) == k and ref.valid(m, L) is True and ref.replay(m, L) is True and (T is None or ref.split_ok(L, T))
    if not ok: bad.append(k)
print(f"m={m} k={2*m+1}..{K} with referee AA's families/merge/checkers:", "all valid" if not bad else f"FAIL {bad[:20]}")

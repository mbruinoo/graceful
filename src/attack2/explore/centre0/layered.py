# Search the "layered deal" shape for S(J,2,M) with centre at 0 (independent of M):
# mids = top J labels; slot cells J+k (k=1..J) get first leaf of hub k at distance d_k (leaf lengths d_k + J*i);
# a hub sitting in a slot cell displaces that slot's first leaf, which flips to the hub's other side.
import sys, itertools
def matching(hs, J):
    # need a permutation a of 1..J with J + a_k - h_k a permutation of 1..J
    res = []
    def bt(i, usedA, usedL, cur):
        if i == len(hs): res.append(list(cur)); return True
        for a in range(1, J+1):
            if a in usedA: continue
            L = J + a - hs[i]
            if 1 <= L <= J and L not in usedL:
                usedA.add(a); usedL.add(L); cur.append(a)
                if bt(i+1, usedA, usedL, cur): return True
                usedA.discard(a); usedL.discard(L); cur.pop()
        return False
    bt(0, set(), set(), [])
    return res[0] if res else None
J = int(sys.argv[1]); out = 0
for d in itertools.permutations(range(1, J+1)):
    h = [J + k + 1 - d[k] for k in range(J)]   # k = 0..J-1, slot J+k+1
    if len(set(h)) < J: continue
    if sum(h) != J*J: continue
    bottom = set(x for x in h if x <= J)
    ok = True; flips = {}
    for x in h:
        if x > J:
            kp = x - J - 1
            f = h[kp] - d[kp]
            if f < 1 or f > J or f in bottom: ok = False; break
            bottom.add(f); flips[kp] = f
    if not ok or len(bottom) != J: continue
    a = matching(h, J)
    if a is None: continue
    out += 1
    if out <= int(sys.argv[2]) if len(sys.argv) > 2 else True:
        print("d", d, "hubs", h, "flips", flips, "mid offsets", a)
print("total", out)

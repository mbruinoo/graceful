"""Rebuild every k in [2m+1, K] by the rule (stored direct block, else class block by the recursion) and check
each from the definition (tb5.check) and by the replay checker; class blocks must have their split and excess.
Also prints the closure data: L_e, the stored range needed per class, and an index-only reachability count.
usage: python3 check5.py m K [Kindex]"""
import sys
import tb5
m, K = int(sys.argv[1]), int(sys.argv[2]); KI = int(sys.argv[3]) if len(sys.argv) > 3 else 0
B = tb5.BASES; es = tb5.classes(m)
L = {e: min(map(int, B[f"{m}:{e}"])) for e in es}
print("m =", m, "stored class blocks:", {e: sorted(map(int, B[f"{m}:{e}"])) for e in es})
print("direct:", sorted(map(int, B.get(f"{m}:direct", {}))))
print("L:", L)
for e in es:
    p = tb5.partner(e); thr = 3*L[p] + p - 2
    need = [T for T in range(L[e], thr + 1) if T % 3 == (-e) % 3]
    miss = [T for T in need if str(T) not in B[f"{m}:{e}"]]
    print(f"class e={e}: recursion takes over from T' >= {thr+1} (source >= L_{p} = {L[p]}); stored needed "
          f"{L[e]}..{thr} in class: missing {miss}")
bad = []
for k in range(2*m + 1, K + 1):
    try: Lg, ct = tb5.build(m, k)
    except Exception as ex: bad.append((k, 'build')); continue
    ok = len(Lg) == k and tb5.check(m, Lg) and tb5.replay(m, Lg)
    if ok and ct is not None:
        e, T = ct; ok = tb5.is_split(Lg, T) and m + 2*k - 2*T == e
    if not ok: bad.append(k)
print(f"m={m}: k={2*m+1}..{K}:", "all valid (definition + replay), class blocks have split and excess" if not bad else f"FAIL {bad[:20]} ({len(bad)})", flush=True)
if KI:
    st = lambda e, T: str(T) in B[f"{m}:{e}"]
    memo = {}
    def reach(e, T):
        if st(e, T): return True
        if (e, T) in memo: return memo[(e, T)]
        ep, Tp, s = tb5.source(m, e, T)
        r = Tp >= 1 and Tp < T and reach(ep, Tp)
        memo[(e, T)] = r; return r
    sys.setrecursionlimit(10000)
    miss = []
    for k in range(2*m + 1, KI + 1):
        if str(k) in B.get(f"{m}:direct", {}): continue
        e = [e for e in es if tb5.Tof(m, e, k) % 3 == (-e) % 3][0]
        if not reach(e, tb5.Tof(m, e, k)): miss.append(k)
    print(f"index reachability k={2*m+1}..{KI}: missing {miss[:30]} ({len(miss)})")

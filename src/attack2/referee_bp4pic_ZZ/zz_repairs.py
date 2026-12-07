"""Referee ZZ: given only the 8 mirrors of a table, what is left, and how forced are the repairs?

At a large K, remove the mirrors' sources/targets/displacements from U, V_o, V_e, D_o, D_e,
print the leftovers in landmark form (nearest multiple of K/2 plus offset), list for each
leftover source the admissible arcs (part p, target v in leftover V_p, v-u in leftover D_p),
and count all ways to complete (exact cover by single arcs).
Usage: python3 zz_repairs.py table.json [K]
"""
import json, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from zz_index import sets


def lm(x, K):
    best = min(range(-2, 10), key=lambda c: abs(x - c * K / 2))
    off = x - best * K // 2 if best % 2 == 0 else x - (best * K) / 2
    lab = {0: "0"}.get(best, f"{best}/2K" if best % 2 else f"{best//2}K")
    return f"{lab}{off:+g}"


def main(path, K):
    tab = json.load(open(path)); K0, D = tab["K0"], tab["D"]
    assert (K - K0) % D == 0
    i = (K - K0) // D
    U, Vo, Ve, Do, De = (set(x) for x in sets(tab.get("kind", "J3"), K))
    V = {"o": Vo, "e": Ve}; Dd = {"o": Do, "e": De}
    from collections import Counter
    Dc = {"o": Counter(Do), "e": Counter(De)}
    for p, s, v, n, a_s, a_v, a_n in tab["blocks"]:
        if not a_n:
            continue
        s += i * a_s; v += i * a_v; n += i * a_n
        for j in range(n):
            u, w = s + j, v + n - 1 - j
            U.remove(u); V[p].remove(w); Dc[p][w - u] -= 1
    for p in "oe":
        assert all(c >= 0 for c in Dc[p].values())
    Dl = {p: sorted(x for x, c in Dc[p].items() for _ in range(c)) for p in "oe"}
    print(f"K = {K}: leftover sources {len(U)}")
    print("  U :", [lm(x, K) for x in sorted(U)])
    for p in "oe":
        print(f"  V_{p}:", [lm(x, K) for x in sorted(V[p])])
        print(f"  D_{p}:", [lm(x, K) for x in Dl[p]])
    opts = {}
    for u in sorted(U):
        opts[u] = [(p, w) for p in "oe" for w in sorted(V[p]) if Dc[p][w - u] > 0]
        print(f"  u={lm(u,K):10s} options:", [(p, lm(w, K), lm(w - u, K)) for p, w in opts[u]])
    # count exact covers
    sols = []
    order = sorted(U, key=lambda u: len(opts[u]))
    usedV = set(); cnt = {p: Counter(Dc[p]) for p in "oe"}

    def rec(k, cur):
        if len(sols) > 1000:
            return
        if k == len(order):
            sols.append(list(cur)); return
        u = order[k]
        for p, w in opts[u]:
            if (p, w) in usedV or cnt[p][w - u] <= 0:
                continue
            usedV.add((p, w)); cnt[p][w - u] -= 1; cur.append((u, p, w))
            rec(k + 1, cur)
            cur.pop(); cnt[p][w - u] += 1; usedV.discard((p, w))
    rec(0, [])
    print(f"  completions by single arcs: {len(sols)}{'+' if len(sols) > 1000 else ''}")
    return sols


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 101)

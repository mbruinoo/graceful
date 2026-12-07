import sys, json, random
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/graceful/src/attack2/explore/topblock5')
import tb5
D = json.load(open('/home/user/graceful/src/attack2/explore/topblock5/bases5.json'))
N = 300000

def valid(m, legs):
    k = len(legs)
    tgt = list(range(m+1, m+2*k+1))
    labs = []; nums = []
    for (u, v) in legs:
        d = abs(u - v)
        if not (0 < d < u): return False
        labs += [u, v]; nums += [u, d]
    return sorted(labs) == tgt and sorted(nums) == tgt

def eqs(legs):
    out = []
    for (u, v) in legs:
        d = abs(u - v)
        if v < u: out.append((v, d, u))      # v + d = u
        else: out.append((u, d, v))          # u + d = v
    return out
def split_at(legs, T):
    return all(((a > T) + (b > T)) == (c > T) for a, b, c in eqs(legs))

# ---- Part 1
print("PART 1")
fail = 0
for m in (3, 5):
    stored = {e: sorted(int(t) for t in D[f"{m}:{e}"]) for e in (1, -1, 3)}
    L = {e: stored[e][0] for e in stored}
    print("m", m, "L", L, "stored max", {e: stored[e][-1] for e in stored})
    ks = {}
    for e in (1, -1, 3):
        p = 2 - e
        S = set(stored[e])
        for Tp in range(L[e], N+1):
            if (Tp + e) % 3: continue
            if Tp in S: continue
            cands = []
            for s in (1, 4, 7):
                x = Tp - p - s
                if x % 3 == 0:
                    T = x // 3
                    if (T + p) % 3 == 0: cands.append((s, T))
            if len(cands) != 1: fail += 1; print("nocand", m, e, Tp, cands); continue
            s, T = cands[0]
            if not (T >= L[p] and T < Tp): fail += 1; print("range fail", m, e, Tp, s, T)
            # also source must itself be stored or recursively reachable -> checked by induction ascending: T in class set
        # reachability closure (ascending)
    # full closure set
    reach = {e: set(stored[e]) for e in stored}
    for Tp in range(1, N+1):
        for e in (1, -1, 3):
            if Tp >= L[e] and (Tp+e) % 3 == 0 and Tp not in reach[e]:
                p = 2-e
                for s in (1, 4, 7):
                    x = Tp-p-s
                    if x % 3 == 0 and (x//3 + p) % 3 == 0 and (x//3) in reach[p]:
                        reach[e].add(Tp)
    for e in (1,-1,3):
        miss = [T for T in range(L[e], N+1) if (T+e)%3==0 and T not in reach[e]]
        print(" class", e, "missing", miss[:5], len(miss))
        fail += len(miss)
    # coverage of k
    direct = set(int(k) for k in D[f"{m}:direct"])
    cov = {}
    for e in (1,-1,3):
        for T in reach[e]:
            k = T + (e-m)//2
            cov.setdefault(k, []).append(e)
    unc = [k for k in range(2*m+1, N+1) if k not in cov and k not in direct]
    print(" uncovered k:", unc[:10], len(unc))
    fail += len(unc)
    # which k from which class (min k per class and the direct list)
    for e in (1,-1,3):
        ksE = sorted(T + (e-m)//2 for T in reach[e])
        print("  class", e, "k min", ksE[0], "residue k mod 3", {k%3 for k in ksE}, "k-set = all k>=min with that residue:", ksE == list(range(ksE[0], N+1-0, 3))[:len(ksE)] )
    dup = [k for k, v in cov.items() if len(v) > 1]
    print("  k in more than one class:", dup[:5])
    print("  direct", sorted(direct), " direct ks also class-covered:", sorted(k for k in direct if k in cov))
    # source-lemma threshold
    for e in (1,-1,3):
        p = 2-e
        thr = 3*L[p] + p - 1
        top = 3*L[p] + p - 2
        sset = set(stored[e])
        rng = [T for T in range(L[e], top+1) if (T+e)%3==0]
        print("  e",e,"p",p,"thr 3Lp+p-1 =",thr,"; stored covers [L_e,%d]:"%top, all(T in sset for T in rng), "max stored", max(sset), "first nonstored >=L_e:", next(T for T in range(L[e],10**6) if (T+e)%3==0 and T not in sset))
        # for T' >= thr class, source>=L_p?
        bad = []
        for Tp in range(thr, thr+3000):
            if (Tp+e)%3: continue
            for s in (1,4,7):
                x = Tp-p-s
                if x%3==0 and (x//3+p)%3==0 and x//3 < L[p]: bad.append(Tp)
        print("   thr check bad:", bad[:5], "; and thr-3 target below threshold sources:", [ (Tp,[(Tp-p-s)//3 for s in (1,4,7) if (Tp-p-s)%3==0 and ((Tp-p-s)//3+p)%3==0]) for Tp in range(thr-9,thr) if (Tp+e)%3==0])
print("part1 fail", fail)

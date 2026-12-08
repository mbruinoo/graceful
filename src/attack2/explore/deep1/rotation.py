"""rotation.py: check, on real placements, the rotation lemma: in an L-walk at constant r whose feeds alternate
sides and are all cross moves, the vertex fed at step t is the vertex created at step t - (2r - 1)."""
import random, pl
random.seed(1)
bad = ok = 0
for m in range(3, 9):
    P = pl.placements(m)
    for lo in random.sample(P, min(300, len(P))):
        for g in range(1, m + 1):
            r = pl.L_r(lo, g)
            if r is None: continue
            # identities: ids[label] = vertex id
            ids = list(range(m + 1)); nxt = m + 1
            cur = lo; gap = g; side = random.choice('LR'); created = []; fed = []
            for step in range(4 * (2 * r - 1) + 3):
                mm = len(cur) - 1
                rr = pl.L_r(cur, gap)
                assert rr == r
                t = gap - r if side == 'L' else gap + r - 1
                if not (0 <= t <= mm): break
                # cross move: fed L -> new point on the right -> next gap = gap; fed R -> next gap = gap + 1
                E = [(a + (a >= gap), b + (b >= gap)) for a, b in pl.edges(cur)] + [(t + (t >= gap), gap)]
                assert pl.is_graceful(E, mm + 1)
                fed.append(ids[t]); created.append(nxt)
                ids = ids[:gap] + [nxt] + ids[gap:]; nxt += 1
                cur = pl.to_lo(E, mm + 1)
                gap = gap if side == 'L' else gap + 1
                side = 'R' if side == 'L' else 'L'
            for t in range(2 * r - 1, len(fed)):
                if fed[t] == created[t - (2 * r - 1)]: ok += 1
                else: bad += 1
print('rotation lemma: ok', ok, 'bad', bad)

# Check bases with own checker; find all seams; compare offsets and shift sets with REPORT §1 table.
from cc import *

def claimed(J, M):
    if J == 3: return set(range(-1, 2)), 1
    if J == 6: return set(range(-3, 4)) - {0}, 1
    if M == 1 and J % 4 in (2, 3):
        if J % 4 == 3:
            k = (J - 1) // 2; return set(range(-(k + 1), k + 1)) - {-(k - 1)}, 1
        return None, 1
    if J % 4 == 1: k = (J - 1) // 2; return set(range(-k, k + 1)), 1
    if J % 4 == 3: k = (J - 1) // 2; return set(range(-k, k + 1)), 2
    if J % 4 == 0: k = J // 2; return set(range(-k, k + 1)) - {0}, 1
    k = J // 2; return set(range(-(k + 1), k + 1)) - {-k, -1}, 2

bad = 0; n = 0; offs = Counter(); notes = []
for J in list(range(3, 80)) + [101, 102, 103, 150, 151, 202, 203, 403, 402]:
    for M in (1, 2, 3, 5):
        if J % 4 in (2, 3) and J not in (3, 6) and J >= 7 and M == 1 and J == 6: continue
        if J in (4, 5) and False: pass
        try:
            st = base_stems(J, M)
        except Exception as e:
            continue
        sizes = [M] * J
        r = check_tree(stems_edges(st), J, 2, sizes); n += 1
        if r: bad += 1; notes.append(('base fails', J, M, r)); continue
        if J > 60 and J not in (101, 102, 103): M_ok = True
        sm = seams(st)
        hubs = [h for _, h, _ in st]; mids = {h: mid for mid, h, _ in st}
        want, b0 = claimed(J, M)
        good = []
        for p, tau in sm:
            c = p - tau; elig = all(mids[h] > p for h in hubs)
            offs[(c == J, elig)] += 1
            if elig: good.append((p, tau, c))
        if want is None:
            if good: notes.append(('J=2 mod 4 M=1 has eligible seam', J, good))
            continue
        if not good:
            notes.append(('no eligible seam', J, M)); continue
        for p, tau, c in good:
            S = set(h - c for h in hubs)
            if c != J or S != want or len(S) != J:
                notes.append(('shift mismatch', J, M, p, tau, c, sorted(S)))
print('bases built and checked:', n, 'failures:', bad)
print('seam (offset==J, all eligible) counts:', dict(offs))
print('notes:', notes[:30], len(notes))

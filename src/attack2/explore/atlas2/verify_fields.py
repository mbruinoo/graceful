# verify_fields.py DATA M : recompute receivers, D receivers, removable leaves, canonical map in Python, compare.
import sys; sys.path.insert(0, '.'); import atlasq
A = atlasq.Atlas(sys.argv[1]); bad = 0; tot = 0
for m in range(1, int(sys.argv[2]) + 1):
    cntL = 0
    for P in A.placements(m, cls='G'):
        tot += 1; cntL += bool(P.flags & 1)
        if sorted(set(u for g, r, u in P.Lmoves)) != P.receivers: bad += 1
        if sorted(set(x for g1, g2, u, v in P.Dmoves for x in (u, v))) != P.Dreceivers: bad += 1
        if len(P.Dmoves) != P.nD: bad += 1
        rem = [l for l in P.leaves() if m >= 2 and P.remove([l]) is not None]
        if rem != P.removable: bad += 1
        remB = [l for l in rem if A.is_buildable(P.remove([l]), m - 1)]
        if remB != P.removableB: bad += 1
        if m >= 3 and len(P.removable_pairs()) != P.nRemPairs: bad += 1
        if m >= 3 and len(P.removable_pairs(True)) != P.nRemPairsB: bad += 1
        if P.cedges != P.tree.edges: bad += 1
    print('m', m, 'L-reachable', cntL)
print('checked', tot, 'bad', bad)

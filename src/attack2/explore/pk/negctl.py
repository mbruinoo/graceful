# negative controls: perturb an explicit P(k) (swap the leaves of two pairs) and check every checker rejects.
import random, sys
sys.path.insert(0, '../a4even')
import construct, treecheck, pk, verify_pk
rnd = random.Random(1); n = acc = 0
for k in [k for k in range(8, 120) if pk.classes(k)]:
    P = pk.pairs(k)
    for _ in range(5):
        Q = list(P); a, b = rnd.sample(range(len(Q)), 2)
        if Q[a][0] == Q[b][0]: continue
        Q[a], Q[b] = (Q[a][0], Q[b][1]), (Q[b][0], Q[a][1])
        n += 1
        ok1 = pk.check(k, Q) == 'ok'
        core = construct.core(2*k, Q)
        ok2 = treecheck.hyp(2*k, core) == 'ok'
        ok3 = verify_pk.check_tree(2*k, 3, *verify_pk.mytree(2*k, core, 3)) == 'ok'
        acc += ok1 or ok2 or ok3
print(n, 'perturbed pairings; accepted by some checker:', acc)

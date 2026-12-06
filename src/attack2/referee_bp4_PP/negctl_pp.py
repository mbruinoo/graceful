# negctl_pp.py: negative controls for core_pp.py.  Perturb a correct core (swap c1, c2, delta or a
# bottom leaf between two random stems) and confirm the hypothesis check and the tree check both reject.
import random, sys
import core_pp as C

random.seed(1)
J = int(sys.argv[1]) if len(sys.argv) > 1 else 55
core0 = C.build(J)
stats = {"both_reject": 0, "disagree": 0, "both_accept": 0}
for trial in range(400):
    core = [list(r) for r in core0]
    a, b = random.sample(range(J), 2)
    f = random.choice(["c1", "c2", "d", "leaf"])
    if f == "c1": core[a][0], core[b][0] = core[b][0], core[a][0]
    elif f == "c2": core[a][1], core[b][1] = core[b][1], core[a][1]
    elif f == "d": core[a][4], core[b][4] = core[b][4], core[a][4]
    else:
        la = [x for x in core[a][3] if x[0] == "bot"]; lb = [x for x in core[b][3] if x[0] == "bot"]
        if not la or not lb: continue
        core[a][3] = [x for x in core[a][3] if x != la[0]] + [lb[0]]
        core[b][3] = [x for x in core[b][3] if x != lb[0]] + [la[0]]
    core = [tuple(r) for r in core]
    try: C.check_hyp(J, core); h = True
    except AssertionError: h = False
    try: t = all(C.tree_check(J, core, M) for M in (2, 3, 4))
    except AssertionError: t = False
    key = "both_accept" if h and t else "both_reject" if not h and not t else "disagree"
    stats[key] += 1
print(J, stats)

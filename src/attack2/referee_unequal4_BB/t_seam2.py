import random
exec(open("t_seam.py").read().split("bad = 0")[0])
certs = load_even_certs("../explore/a4even/certs_A4even.jsonl")
rnd = random.Random(9)
res = Counter()
for J, core0 in [(5, odd_core(5)), (7, odd_core(7)), (9, odd_core(9)), (8, certs[8]), (14, certs[14])]:
    for M in (2, 3, 5):
        # equal rows: d = M-2 on all hubs, use block of all hubs via dealing: take U6/U7-free: use per-hub sizes from deal of identical rows
        # simple: deal M-2 copies of 'every hub once' row built from perm found by CP-SAT
        shifts = [c[3] - 2 * J for c in core0]
        res_p = find_perm(shifts)
        rows = []
        for _ in range(M - 2): rows.append([(i, res_p[0][i], res_p[1][i]) for i in range(J)])
        dealt = apply_rows(J, core0, rows)
        edges, m = build_edges(J, core0, dealt)
        D = len(dealt); B = 4 * J
        assert check_placement(J, [M] * J, edges, m) is None
        hubs = [c[3] for c in core0]
        for (p, tau) in seams(edges, m):
            el = eligible_hubs(edges, m, p, hubs)
            region = "dealt" if B <= p <= B + D else "outside"
            res[(J, M, region, len(el) > 0, len(el) == J)] += 1
for k_, v in sorted(res.items()): print(k_, v)

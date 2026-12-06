# table.py: the 32 blocks of bp4 REPORT.md section 4, transcribed by hand from the REPORT's
# tables (not from fam_K1mod4.json).  Row = (s, v, n, a_s, a_v, a_n) at i = 0, K = 13 + 4i.
EVEN = [  # aligned part, image y = 2v+1, shift 2(v-u)
    (4, 11, 3, 0, 2, 2), (12, 6, 2, 2, 0, 2), (15, 5, 1, 4, 0, 0), (19, 10, 1, 6, 2, 0),
    (20, 8, 1, 6, 2, 0), (22, 9, 1, 6, 2, 0), (25, 28, 1, 8, 8, 0), (29, 29, 2, 8, 8, 0),
    (35, 48, 1, 10, 14, 0), (37, 49, 1, 10, 14, 0), (44, 50, 5, 12, 14, 2), (49, 44, 4, 14, 12, 2),
    (54, 43, 1, 16, 12, 0)]
ODD = [  # anti part, image y = 2v, shift 2(v-u)-1
    (0, 3, 1, 0, 0, 0), (7, 18, 3, 2, 6, 0), (10, 21, 2, 2, 6, 0), (14, 4, 1, 4, 0, 0),
    (17, 24, 2, 4, 6, 2), (21, 17, 1, 6, 6, 0), (23, 15, 2, 6, 4, 2), (26, 40, 1, 8, 12, 0),
    (27, 27, 1, 8, 8, 0), (28, 32, 1, 8, 8, 0), (31, 26, 1, 8, 8, 0), (32, 38, 2, 8, 10, 2),
    (34, 36, 1, 10, 10, 0), (36, 23, 1, 10, 6, 0), (38, 35, 1, 10, 10, 0), (39, 37, 1, 10, 10, 0),
    (40, 33, 2, 10, 8, 2), (43, 42, 1, 12, 12, 0), (53, 41, 1, 16, 12, 0)]
BLOCKS = [("e",) + r for r in EVEN] + [("o",) + r for r in ODD]


def blocks_at(i):
    """(part, s, v, n) at step i."""
    return [(p, s + i * a, v + i * b, n + i * c) for p, s, v, n, a, b, c in BLOCKS]


if __name__ == "__main__":
    import json, sys
    D = json.load(open(sys.argv[1]))
    js = sorted(tuple(b) for b in D["blocks"])
    print("K0, D =", D["K0"], D["D"], "| table == json:", js == sorted(BLOCKS), "| blocks:", len(BLOCKS))

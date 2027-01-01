"""Second program: rebuild the whole tree (pile included) for every solution and check it.
usage: verify.py DIR file...   (reads the R ... found and S lines of scan)"""
import sys, json

def full_check(c, k, x, vals):
    m = c["r"] + k
    f = [x] + list(vals)
    used = set(f)
    if len(used) != len(f) or not used <= set(range(m + 1)) or f[c["v"]] != 0: return False
    pile = [z for z in range(m + 1) if z not in used]
    if len(pile) != k: return False
    lengths = [abs(f[i] - f[c["par"][i]]) for i in range(1, len(f))] + [abs(z - x) for z in pile]
    return sorted(lengths) == list(range(1, m + 1))

if __name__ == "__main__":
    d = sys.argv[1]
    rs = {c["id"]: c for c in json.load(open(d + "/rests.json"))}
    n = bad = 0
    for fn in sys.argv[2:]:
        for ln in open(d + "/" + fn):
            p = ln.split()
            if p[0] == "R" and p[3] == "found": i, k, x, vals = int(p[1]), int(p[2]), int(p[4]), p[5:]
            elif p[0] == "S": i, k, x, vals = int(p[1]), int(p[2]), int(p[4]), p[5:]
            else: continue
            n += 1
            bad += not full_check(rs[i], k, x, list(map(int, vals)))
    print("labellings rebuilt and checked:", n, " wrong:", bad)
    sys.exit(bad > 0)

# view.py: print a solution (list of (b,l,t)) grouped into mirror runs: consecutive minima b, b+2, ...
# with equal gap and shift stepping by -4.
import json, sys


def runs(prs):
    d = {b: (l, t) for b, l, t in prs}
    out = []; seen = set()
    for b in sorted(d):
        if b in seen: continue
        r = [b]; seen.add(b)
        while r[-1] + 2 in d and d[r[-1] + 2][0] - r[-1] - 2 == d[r[-1]][0] - r[-1] and d[r[-1] + 2][1] == d[r[-1]][1] - 4:
            r.append(r[-1] + 2); seen.add(r[-1])
        out.append([(x, d[x][0], d[x][1]) for x in r])
    return out


def show(prs, Q=None):
    if Q: print("Q", Q)
    for r in runs(prs):
        b, l, t = r[0]; g = l - b
        tg = [(x + tt, y + tt) for x, y, tt in r]
        print(f"src {r[0][0]}..{r[-1][1]}  g={g} n={len(r)}  t={r[0][2]}..{r[-1][2]}  tgt {tg[-1][0]}..{tg[0][1]}")


if __name__ == "__main__":
    D = json.load(open(sys.argv[1])); show([tuple(p) for p in D["prs"]], D.get("Q"))

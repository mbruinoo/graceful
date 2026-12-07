"""Referee ZZ: read walk_oddK18.txt symbolically (pieces a*K + b, K odd >= 13).

For each chain: first piece starts at the chain's lower end, each piece starts one step
past the previous end (identity in K), last piece ends at the upper end; every piece has
a length >= 1 at K = 13 and a K-coefficient >= 0 in its length (so >= 1 for all K >= 13);
step-2 pieces have end points of one parity class for every odd K.
Then: the chains' union is the stated set (exact, K = 13..401 odd), and the pieces are
exactly the blocks of the json (lettered pieces = growing blocks, r-pieces = repairs).
"""
import json, re, sys
from fractions import Fraction as F
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from zz_index import sets


def expr(s):
    s = s.replace(" ", "")
    a = F(0); b = F(0)
    for sign, num, kk in re.findall(r"([+-]?)([0-9/]*)(K?)", s):
        if not num and not kk:
            continue
        c = F(num) if num else F(1)
        if sign == "-":
            c = -c
        if kk:
            a += c
        else:
            b += c
    return (a, b)


def parse(path):
    out = {}; cur = None
    for line in open(path):
        if re.match(r"^(U|Vo|Ve|Do|De):", line):
            cur = line.split(":")[0]; out[cur] = []; continue
        m = re.match(r"^\s+\[(.+?) \.\. (.+?)\] step (\d):\s+(.*)$", line)
        if not m:
            continue
        lo, hi, st, rest = expr(m.group(1)), expr(m.group(2)), int(m.group(3)), m.group(4)
        pieces = []
        for name, br, body in re.findall(r"([A-Hr])([\(\[])([^\)\]]*)[\)\]]", rest):
            if br == "(":
                x = expr(body); pieces.append((name, x, x))
            else:
                p, q = body.split(".."); pieces.append((name, expr(p), expr(q)))
        out[cur].append((lo, hi, st, pieces))
    return out


def ev(x, K):
    v = x[0] * K + x[1]; assert v.denominator == 1; return int(v)


def main(walk, js):
    W = parse(walk); notes = []; ok = True
    for name, chains in W.items():
        for lo, hi, st, pcs in chains:
            pos = lo
            for nm, a, b in pcs:
                if a != pos:
                    ok = False; notes.append(f"{name}: piece {nm}{a} does not abut {pos}")
                # length = (b - a)/st + 1
                la = ((b[0] - a[0]) / st, (b[1] - a[1]) / st + 1)
                if la[0] < 0 or la[0] * 13 + la[1] < 1:
                    ok = False; notes.append(f"{name}: piece {nm} length {la}")
                # parity: (b-a) even for all odd K when st = 2: a*K+b even for K odd
                if st == 2:
                    d = (b[0] - a[0], b[1] - a[1])
                    if any(ev(d, K) % 2 for K in (13, 15)):
                        ok = False; notes.append(f"{name}: piece {nm} odd span")
                if la[0] == 0 and la[1] == 1 and a != b:
                    notes.append(f"{name}: {nm} single but a != b")
                pos = (b[0], b[1] + st)
            if (pos[0], pos[1] - st) != hi:
                ok = False; notes.append(f"{name}: chain ends at {pos} not {hi}")
    # union equals the set, and pieces equal the blocks
    tab = json.load(open(js))
    idx = {"U": 0, "Vo": 1, "Ve": 2, "Do": 3, "De": 4}
    for K in range(13, 402, 2):
        S = sets("J3", K)
        for name, chains in W.items():
            got = []
            for lo, hi, st, pcs in chains:
                for nm, a, b in pcs:
                    got += list(range(ev(a, K), ev(b, K) + 1, st))
            if sorted(got) != sorted(S[idx[name]]):
                ok = False; notes.append(f"{name} union wrong at K={K}")
        # block pieces
        i = (K - 13) // 2
        letters = {}; rep = {"U": [], "Vo": [], "Ve": [], "Do": [], "De": []}
        for nm in W:
            for lo, hi, st, pcs in W[nm]:
                for L, a, b in pcs:
                    seg = list(range(ev(a, K), ev(b, K) + 1, st))
                    if L == "r":
                        rep[nm] += seg
                    else:
                        letters.setdefault(L, {})[nm] = seg
        grow = []; rr = {"U": [], "Vo": [], "Ve": [], "Do": [], "De": []}
        for p, s, v, n, a_s, a_v, a_n in tab["blocks"]:
            s += i * a_s; v += i * a_v; n += i * a_n
            src = list(range(s, s + n)); tgt = list(range(v, v + n))
            dis = list(range(v - s - n + 1, v - s + n, 2))
            T, Dd = ("Vo", "Do") if p == "o" else ("Ve", "De")
            if a_n:
                grow.append({"U": src, T: tgt, Dd: dis})
            else:
                rr["U"] += src; rr[T] += tgt; rr[Dd] += dis
        lt = sorted(sorted((k, tuple(v)) for k, v in d.items()) for d in letters.values())
        gt = sorted(sorted((k, tuple(v)) for k, v in d.items()) for d in grow)
        if lt != gt:
            ok = False; notes.append(f"letters != growing blocks at K={K}")
        for nm in rep:
            if sorted(rep[nm]) != sorted(rr[nm]):
                ok = False; notes.append(f"r-pieces of {nm} != repairs at K={K}")
    print("walk ok:", ok)
    for n in notes[:40]:
        print("  ", n)
    # lengths of lettered pieces
    for name, chains in W.items():
        for lo, hi, st, pcs in chains:
            for nm, a, b in pcs:
                if nm != "r":
                    la = ((b[0] - a[0]) / st, (b[1] - a[1]) / st + 1)
                    print(f"  {name} {nm}: length {la[0]}K + {la[1]}  (= {la[0]*13+la[1]} at K=13)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

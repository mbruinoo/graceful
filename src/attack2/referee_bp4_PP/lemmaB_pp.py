# lemmaB_pp.py: bp3 Lemma B (zigzag matching), recoded from the bp3 REPORT text.
# B0 = {1,3,6} u odd[7, 2J-1]; need b -> (s, w), b = s + w, {s} = [1,J-1] u {J+1}, {w} = [0,J-1].
def match(J):
    out = {1: (1, 0), 3: (2, 1)}
    if J % 2:
        k = (J - 1) // 2; out[6] = (4, 2)
        for m in range(1, k): out[4 * m + 3] = (2 * m + 1, 2 * m + 2)
        for m in range(2, k + 1): out[4 * m + 1] = (2 * m + 2, 2 * m - 1)
    else:
        k = J // 2; out[6] = (3, 3)
        for m in range(1, k): out[4 * m + 3] = (2 * m + 3, 2 * m)
        for m in range(2, k): out[4 * m + 1] = (2 * m, 2 * m + 1)
    return out


def ok(J):
    B0 = sorted({1, 3, 6} | set(range(7, 2 * J, 2)))
    mt = match(J)
    return (sorted(mt) == B0 and all(b == s + w for b, (s, w) in mt.items())
            and sorted(s for s, w in mt.values()) == list(range(1, J)) + [J + 1]
            and sorted(w for s, w in mt.values()) == list(range(J)))


if __name__ == "__main__":
    bad = [J for J in range(5, 3001) if not ok(J)]
    print("Lemma B fails for J in 5..3000:", bad)

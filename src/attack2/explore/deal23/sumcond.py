# For every size vector in a range: is it deal-reachable?  does some assignment satisfy the
# sum condition  sum_t t*(M - b0) = 0 ?  Report vectors where the two disagree.
import sys
from cov import bases_for
from reach import reach, multisets, distinct_perms
def sum_ok(S, b0, sz):
    if min(sz) < b0: return False
    return any(sum(t*(M-b0) for t, M in zip(S, a)) == 0 for a in distinct_perms(sz))
if __name__ == "__main__":
    J, lo, H = map(int, sys.argv[1:4])
    B = bases_for(J); n = r = s = 0; dis = []
    for sz in multisets(J, lo, H):
        n += 1
        a = any(reach(S, b0, sz) for _, S, b0 in B)
        b = any(sum_ok(S, b0, sz) for _, S, b0 in B)
        r += a; s += b
        if a != b: dis.append(sz)
    print(f"J={J} sizes {lo}..{H}: {n} vectors, reach {r}, sum-condition {s}, disagree {len(dis)}: {dis[:12]}")

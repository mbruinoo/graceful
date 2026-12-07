"""Pictures of reduced solutions: p, A, k -> legs. Gap [p, p+w-1]; R = A u [p,w-1] u (w + [0,p-1] minus A)."""
import sys
from dump import solve
def R_of(p, A, k):
    w = 2*k; return set(A) | set(range(p, w)) | {w+j for j in range(p) if j not in A}
def pic(p, A, k, legs):
    w = 2*k; row = {}
    for i, (a, b) in enumerate(sorted(legs)): row[a] = 'n'; row[b] = 'f'
    return ' '.join('%s%d' % (row[c], c) for c in range(p, p+w))
if __name__ == "__main__":
    p, k = int(sys.argv[1]), int(sys.argv[2])
    for mask in range(0, 1 << p, 2):
        A = [j for j in range(1, p) if mask >> j & 1]
        L = solve(0, p, 2*k, R_of(p, A, k))
        print("A=%s" % A, sorted((a, b, abs(a-b)) for a, b in L) if L else None)

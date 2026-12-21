# roots.py N [S]: every rooted tree on N dots whose root has at least S (default 2) leaf children, as "0 -1 a-b ..." lines (root 0): all rooted trees on N-S dots
# (Beyer-Hedetniemi level sequences) plus S leaves on the root. brackets(): the same tree as a bracket string.
import sys
def levels(n):
    L = list(range(n)); yield L
    while True:
        p = n - 1
        while p > 0 and L[p] == 1: p -= 1
        if p <= 0: return
        q = p - 1
        while L[q] != L[p] - 1: q -= 1
        L = L[:p]
        for i in range(p, n): L.append(L[i - (p - q)])
        yield L
if __name__ == '__main__':
    N = int(sys.argv[1]); S = int(sys.argv[2]) if len(sys.argv) > 2 else 2; b = N - S
    for L in levels(b):
        st = []; E = []
        for i, d in enumerate(L):
            st = st[:d]
            if d: E.append('%d-%d' % (st[-1], i))
            st.append(i)
        print(0, -1, ' '.join(E + ['0-%d' % (b + i) for i in range(S)]))

# k = 1 mod 4, option X'.  Upper (i,j) template with leftover hook solved by DFS.
import sys
def upper_data(k):
    I = list(range(1, k-3)) + [k-2, k, (3*k-3)//2]
    J = [0] + list(range(2, k))
    S = [s for s in range(3, 2*k-2, 2) if s != (3*k+7)//2] + [k+5, 2*k]
    return I, J, S
def template(k, T, E):
    a = (k-9)//4; c0 = (3*k+1)//4
    P = [(i, i+1) for i in range(1, a+1)] + [((k-3)//2, 0), (c0, a+2), (c0+4, a+3), ((3*k-3)//2, (k+3)//2)]
    P += [(i, i+3) for i in range(a+1, T+1) if i != (k-3)//2 and not (i >= c0 and (i-c0) % 4 == 0)]
    P += [(i, i-5) for i in range(c0+8, E+1, 4)]
    return P
def leftover(k, P):
    I, J, S = upper_data(k)
    I = list(I); J = set(J); S = set(S)
    for i, j in P:
        if i not in I or j not in J or i+j not in S: return None
        I.remove(i); J.discard(j); S.discard(i+j)
    return I, sorted(J), sorted(S)
def dfs(I, J, S, cap=200000):
    I = list(I); J = set(J); out = []; cnt = [0]
    def rec(t):
        cnt[0] += 1
        if cnt[0] > cap: return False
        if t == len(S): return True
        s = S[t]
        for i in sorted(set(I)):
            j = s - i
            if j in J:
                I.remove(i); J.discard(j); out.append((i, j))
                if rec(t+1): return True
                I.append(i); J.add(j); out.pop()
        return False
    return out if rec(0) else None
if __name__ == "__main__":
    for k in map(int, sys.argv[1:]):
        c0 = (3*k+1)//4; res = []
        for T in range(k-14, k-3):
            for E in range(c0+8, k+1, 4):
                P = template(k, T, E); lo = leftover(k, P)
                if lo is None or len(lo[0]) > 9: continue
                s = dfs(*lo)
                if s is not None: res.append((T-k, E-k, sorted(s)))
        print(k, (k % 16), c0 % 4, len(res))
        for T, E, s in res[:6]: print('   T=k%+d E=k%+d hook' % (T, E), [(i-k, j-k, i+j-2*k) for i, j in s])
        sys.stdout.flush()

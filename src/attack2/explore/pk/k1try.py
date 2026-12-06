import pk
def ij_k1(k):
    # k = 1 mod 4: mirrored upper pairs (i, j)
    R = lambda a, b: range(a, b+1, 2)
    P = [(i, i+1) for i in R(1, (k-11)//2)] + [(i, i+1) for i in R(2, (k-5)//2)]
    P += [(i, i+5) for i in R((k-7)//2, (k-3)//2)] + [(i, i+6) for i in R((k-1)//2, (k+3)//2)]
    P += [((k+1)//2, k-4)] + [(i, i-5) for i in R((k+5)//2, (k+9)//2)] + [(i, i+4) for i in R((k+11)//2, k-5)]
    P += [(i, i-6) for i in R((k+13)//2, k-8)] + [(k-6, 0)] + [(i, i-8) for i in R(k-4, k+2)] + [(k, k-2)]
    return P
def pairs_k1(k):
    L = [(h, 2*k-h) for h in range(k+1, (3*k+3)//2+1)] + [(h, 2*k-1-h) for h in range((3*k+5)//2, 2*k-1)]
    L.append(((5*k-5)//2, (k-5)//2))
    U = [(3*k+1-i, 3*k+1+j) for i, j in ij_k1(k)]
    return sorted(L + U)
for k in range(9, 200, 4):
    print(k, pk.check(k, pairs_k1(k)), end='; ')

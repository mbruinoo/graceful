# famgen.py J LMIN LMAX AMAX NMAX: v with J spares, a path of L edges to c, c joined to two hubs with a and b leaves (L = 1 is F(J; a, b))
import sys
J, L0, L1, X, N = map(int, sys.argv[1:])
for L in range(L0, L1 + 1):
    for a in range(0, X + 1):
        for b in range(max(a, 1), N):
            if J + L + 3 + a + b > N: break
            print('(' + '()' * J + '(' * L + '(' + '()' * b + ')(' + '()' * a + ')' + ')' * L + ')')

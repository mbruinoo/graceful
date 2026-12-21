# legs.py N J: v with J spares, stem of s >= 0 edges to c (s = 0: c = v), two bare legs of a <= b edges on c, N = 1 + J + s + a + b dots; a >= 1, and a >= 2 when s = 0
import sys
N, J = int(sys.argv[1]), int(sys.argv[2]); R = N - 1 - J
for s in range(0, R - 1):
    for a in range(1 if s else 2, (R - s) // 2 + 1):
        b = R - s - a; g = lambda k: '(' * k + ')' * k
        print('(' + '()' * J + ('(' * s + g(b) + g(a) + ')' * s) + ')')

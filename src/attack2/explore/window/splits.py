"""Splits of the E(m,u) blocks: T with [a>T]+[b>T]=[c>T] for every leg equation a+b=c."""
import sys
from even import E_legs

def eqs(legs):
    out = []
    for u, v in legs:
        d = abs(u-v)
        out.append((v, d, u) if u > v else (u, d, v))   # a + b = c
    return out

def splits(m, k, legs):
    E = eqs(legs); N = m+2*k
    return [T for T in range(m, N+1) if all((a > T) + (b > T) == (c > T) for a, b, c in E)]

if __name__ == '__main__':
    for m in range(1, int(sys.argv[1])+1):
        for u in range(0, m+2):
            k = 4*m+2+2*u; N = m+2*k
            sp = splits(m, k, E_legs(m, u))
            print(m, u, 'k', k, 'splits', [(T, N-2*T) for T in sp if T < N])

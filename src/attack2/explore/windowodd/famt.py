"""Top-line families in the W3 frame (same frame and legs as famg.py, other parameters).
T1(m): k = 6m-1, m even.  t = 3m-2, B = 4m-2, R = 9m, gadget rel (1, m+2, 4m)."""
import sys

def legs_from(m, t, beta, ar, br):
    B = m+t; R = 3*t+6; cr = 2*t+7-m-ar-br
    legs = []
    for p, x in beta.items():
        legs.append((B+p-x, B+p)); legs.append((x+B+R+1-p, x))
    a, b, c = B+ar, B+br, B+cr
    legs += [(a+b, a), (b+c, b), (c+a, c)]
    return legs

def T1_beta(m):
    assert m % 2 == 0 and m >= 2
    t = 3*m-2; b = {}
    for i in range(m):
        b[m+3+2*i] = m+1+i                      # bottom wing, D = i+2
    for i in range(1, m-1):
        b[4*m+1+i] = 3*m-1-i                    # core (identity CP), D = m+2+2i
    for j in range(m//2):
        b[8*m-2-4*j] = 4*m-3-2*j                # mu(m+3+4j), D = 4m+1-2j
        b[8*m-4-4*j] = 4*m-2-2*j                # mu(m+5+4j), D = 4m-2-2j
    return t, b

def T1_legs(m):
    t, b = T1_beta(m)
    return legs_from(m, t, b, 1, m+2)

if __name__ == '__main__':
    from check import is_top_block
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    bad = []; cnt = 0
    for m in range(2, M+1, 2):
        ok, why = is_top_block(m, 6*m-1, T1_legs(m)); cnt += 1
        if not ok: bad.append((m, why))
    print(f"T1 (k = 6m-1, m even): checked {cnt} blocks, 2 <= m <= {M}; failures: {bad[:5]} ({len(bad)})")

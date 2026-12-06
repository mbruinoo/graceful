# symtab.py -- print the upper table of pk4 symbolically (i ranges and d as a*v+b), by matching v and v+2.
import pk4
def sym(x1, x2, v1):
    a = (x2 - x1)//2; b = x1 - a*v1
    s = ('' if a == 0 else ('v' if a == 1 else ('-v' if a == -1 else '%dv' % a)))
    return s + ('%+d' % b if (b and s) else ('' if s else str(b)))
def show(r, v1=40):
    k1 = 8*v1 - 2 if r == 0 else 8*v1 + 2; k2 = k1 + 16
    B1, B2 = pk4.upper_mirror(k1), pk4.upper_mirror(k2)
    assert len(B1) == len(B2)
    rows = []
    for (n, I1, d1), (_, I2, d2) in zip(B1, B2):
        lo, hi = sym(I1[0], I2[0], v1), sym(I1[-1], I2[-1], v1)
        rows.append(('[%s, %s]' % (lo, hi) if lo != hi else lo, sym(d1, d2, v1)))
    return rows
if __name__ == "__main__":
    for r in (0, 1):
        print('u %s: k = %s, N = 3u = %s, k-2 = %s' % ('even, u=2v' if r == 0 else 'odd, u=2v+1', '8v-2' if r == 0 else '8v+2', '6v' if r == 0 else '6v+3', '8v-4' if r == 0 else '8v'))
        # sanity: the same symbolic rows at v = 40 and v = 41 (other parity of v)
        assert show(r, 40) == show(r, 41) == show(r, 100), r
        for a, b in show(r): print('   i in %-16s d = %s' % (a, b))

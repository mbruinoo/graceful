# Table 1 columns "Thm 21.5" and "F/G (new)" recomputed from the statements.
from t4_rules import *
def t215(J, v):
    vs, n, N = profile(v)
    if J % 2 == 1:
        if sum(x % 2 for x in n) != 1: return False
        if J % 4 == 3 and J >= 7 and vs[-1] < 2: return False
        return True
    if J % 4 == 0 or J == 6: return all(x % 2 == 0 for x in n)
    return False
ranges = {3: 8, 4: 7, 5: 6, 6: 5, 7: 5, 8: 4, 9: 4, 10: 6, 11: 4, 12: 3, 13: 3, 14: 4, 15: 3}
for J, hi in ranges.items():
    a = b = 0
    for v in vectors(J, 1, hi):
        x = t215(J, v); a += x
        if not x:
            fg = (J % 4 == 2 and J >= 10 and thmF_case(J, v) is not None) or (J % 4 == 3 and J >= 7 and thmG_ok(J, v))
            b += bool(fg)
    print('J=%d sizes 1..%d: Thm21.5 %d, F/G new %d' % (J, hi, a, b))

# Print a block family symbolically: source/target intervals and value ranges as affine forms in (p,q).
from fractions import Fraction as Fr
def aff(c0, cp, cq):
    s = []
    for coef, name in ((cp, "p"), (cq, "q")):
        if coef == 0: continue
        if coef == 1: s.append("+" + name)
        elif coef == -1: s.append("-" + name)
        else: s.append(("+" if coef > 0 else "-") + str(abs(coef)) + name)
    if c0 != 0 or not s: s.append(("+" if c0 >= 0 else "-") + str(abs(c0)))
    out = "".join(s)
    return out[1:] if out.startswith("+") else out
class A:
    def __init__(s, c0, cp=0, cq=0): s.v = (Fr(c0), Fr(cp), Fr(cq))
    def __add__(s, o): o = o if isinstance(o, A) else A(o); return A(*[a+b for a, b in zip(s.v, o.v)])
    def __sub__(s, o): o = o if isinstance(o, A) else A(o); return A(*[a-b for a, b in zip(s.v, o.v)])
    def __rsub__(s, o): return A(o) - s
    def __mul__(s, k): return A(*[a*k for a in s.v])
    def __str__(s): return aff(*s.v)
def show(kinds, lengths, order):
    K = len(kinds); n = A(0, 1, 1); W = n*2 + 1
    u = []; cur = A(1)
    for l in lengths: u.append(cur); cur = cur + l
    w = [None]*K; cur = A(1)
    for i in order: w[i] = cur; cur = cur + lengths[i]
    for i in range(K):
        l = lengths[i]; a, b = u[i], u[i] + l - 1; c, d = w[i], w[i] + l - 1
        if kinds[i] == 'A':
            v1 = W - (a + c); v2 = W - (b + d)
            print("B%d A  len %-10s [%s, %s] -> [%s, %s]   values %s .. %s" % (i, l, a, b, c, d, v1, v2))
        else:
            v1 = c - a + l - 1 if True else None   # tau(a) = d
            disp_a = d - a; disp_b = c - b
            print("B%d D  len %-10s [%s, %s] -> [%s, %s] rev  displacements %s .. %s" % (i, l, a, b, d, c, disp_a, disp_b))
if __name__ == "__main__":
    k = A(Fr(-1, 2), Fr(1, 2))   # (p-1)/2
    h = A(0, Fr(1, 2))           # p/2
    q = A(0, 0, 1)
    print("Family A (p=2k+1)"); show("ADDA", [k+1, q*2-k-1, k, k+1-q], [1, 2, 0, 3])
    r = k - q*2 + 2
    print("Family B (p=2k+1, r=k-2q+2)"); show("AADDAA", [q*2-1, r, A(1), q*2-2, r, q-1], [1, 2, 3, 4, 0, 5])
    r = h - q*4 + 3
    print("Family C (p=2h, r=h-4q+3)"); show("DADDAA", [q*2-1, h, A(1), q*2-2, r, q-1], [1, 2, 3, 4, 0, 5])
    print("Family D (p=2h)"); show("ADDDDA", [h, q*4-h-3, q*4-h-2, h-q*2+1, h-q*2+2, h-q*3+2], [1, 4, 0, 2, 3, 5])
    print("Family E (p=2h)"); show("ADDADA", [q*4-h*3-3, h*2-q*2+2, q*2-h-2, h*4-q*4+3, q*4-h*3-2, h*3-q*3+2], [2, 4, 3, 0, 1, 5])

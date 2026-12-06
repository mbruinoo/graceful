import pk
def table2(k):
    m = k//2
    if k % 12 == 6: h = (k+3)//3
    elif k % 12 == 2: h = (k+7)//3
    else: raise ValueError
    x = (h-3)//4
    T = [('A', pk.rng(k+1, 3*k//2), 2*k), ('B', pk.rng(3*k//2+1, 2*k-2), 2*k-1), ('C', [5*k//2-1], 3*k-2),
         ('U1', [t for t in pk.rng(5*k//2, 3*k) if t not in (3*k-1, 3*k+1-h)], 6*k+1),
         ('U2', [3*k-1], 6*k+2*h-3), ('U3', [3*k+1-h], 7*k+4-2*h), ('U4', [2*k+1], 5*k+h+1),
         ('U5', pk.rng(2*k+1, 5*k//2-2, 2) + pk.rng(5*k//2+1-2*x, 5*k//2-3, 2), 6*k),
         ('U6', pk.rng(2*k+4, 5*k//2-1-2*x, 2), 6*k+4)]
    return T
for k in range(6, 400, 4):
    if k % 12 not in (2, 6): continue
    try:
        T = table2(k); P = sorted((h, c-h) for _, hs, c in T for h in hs)
        print(k, pk.check(k, P))
    except Exception as e: print(k, 'err', e)

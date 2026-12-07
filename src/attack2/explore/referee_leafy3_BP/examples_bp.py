# Referee BP: the two worked examples of leafy3/REPORT.md, rebuilt by BP's own rules and compared
# label by label with the placements printed in leafy3/examples.out.
from bp import canon, star3
from three_bp import s2r_prime, t3, t3_ds

def P(s): return sorted(tuple(sorted(map(int, e.split('-')))) for e in s.split())
def S(E): return sorted(tuple(sorted(e)) for e in E)

B, seed, k = s2r_prime(1, 4, 4, 4)
print('Ex1 seed matches :', S(seed[0]) == P('4-5 4-6 4-7 4-8 3-8 2-8 1-8 0-8'))
print('Ex1 final matches:', S(B.E) == P('4-5 5-7 5-8 11-15 10-15 9-15 5-12 5-13 6-15 4-14 4-15 4-16 3-16 2-16 1-16 0-16'),
      ' runs', k, ' right tree', canon(B.E) == canon(star3(1, (4, 4, 4))))
print('Ex1 ops (gap neighbours, fed):', [(o[2]) for o in B.ops])
print('ds for beta=1, s3=3:', t3_ds(1, 3))
B, seed, k, p = t3(1, 3, 3, 3, 0)
print('Ex2 params', p)
print('Ex2 seed matches :', S(seed[0]) == P('2-3 2-4 1-4 0-4 0-5'))
print('Ex2 final matches:', S(B.E) == P('10-11 10-12 2-5 2-6 2-7 4-10 3-10 0-8 0-9 2-12 1-12 0-12 0-13'),
      ' right tree', canon(B.E) == canon(star3(1, (3, 3, 3))))
print('Ex2 fed sequence:', [o[2] for o in B.ops])

"""Section 10 as logic, and the definition of omega. (1) Which constants of the list depend on the tree
through a real number, as written and after the repair. (2) Item 5 with omega fixed in advance, in exact
fractions with the proof's constants. (3) The case split on random degree sequences on both sides of the bound."""
from fractions import Fraction as Fr
from math import floor
import random
list1 = {'supplies': ['eta', 'beta_in', 'd'], 'c0': ['supplies'], 'delta': ['c0', 'd'], 'L': ['delta'], 'g': ['L'], 'ell': ['g'],
 'K1': ['ell'], 'q': ['L', 'ell'], 'alpha': ['q', 'K1', 'theta*_in'], 'theta': ['alpha'], 'D*': ['theta'],
 'K0': ['theta'], 'ladder': ['K0', 'omega', 'L'], 'beta_out': ['ladder']}
for name, om in (('as written', ['c0', 'delta', 'Q/H of the tree']), ('repaired', ['c0', 'delta', 'q', 'alpha'])):
    dep = dict(list1, omega=om)
    def tree(x): return x == 'Q/H of the tree' or any(tree(y) for y in dep.get(x, []))
    print(name, '- continuum, many hubs:', [x for x in dep if tree(x)])
    if tree('beta_out'): dep['beta_in'] = ['beta_out_of_the_first_pass']; dep['beta_out_of_the_first_pass'] = ['Q/H of the tree']
    print(name, '- continuum, one hub:  ', [x for x in list1 if tree(x)])
worst = {}
for eta in (Fr(1, 3), Fr(1, 50)):
  for delta in (Fr(1, 2), Fr(1, 30)):
    for c0 in (Fr(1, 2), Fr(1, 1000)):
      L = max(64, 4*(-(-floor(5/delta)//4)+1)); Lp = 30*L
      alpha = Fr(1, 1000)*Fr(1, 10**4); n = 10**60; S = floor(alpha*n); H = n-S
      # B
      q = Fr(1, 10*L); om = Fr(9, 10)*c0*delta**2*q*alpha
      g = max(Fr(2*10**6*L*L), 5*10**4*L*L/(c0*delta**3))
      assert om*H <= c0*delta**2*q*S
      worst['B sites'] = max(worst.get('B sites', 0), 27*S/g/(om*H))
      worst['B numbers'] = max(worst.get('B numbers', 0), 4050*L*S/g/(delta*om*H))
      # A
      q = Fr(1, 10); om = Fr(9, 10)*c0*delta**2*q*alpha
      rho = max(400*Lp/delta, 1000*Lp/(c0*delta**3))
      assert om*H <= c0*delta**2*q*S
      worst['A sites'] = max(worst.get('A sites', 0), 15*S/rho/(om*H))
      worst['A numbers'] = max(worst.get('A numbers', 0), 75*Lp*S/rho/(delta*om*H))
for k, v in worst.items(): print(k, 'bound / allowed =', round(float(v), 4)); assert v <= 1
rng = random.Random(1); cnt = [0, 0]
for _ in range(20000):
    th = Fr(1, rng.randrange(5, 60)); n = rng.randrange(200, 2000)
    d = [1]*n; left = n-2
    while left > 0:
        k = min(left, rng.choice([1, 1, 1, 2, 2, 5, 40, 300])); d[rng.randrange(n)] += k; left -= k
    even = [x for x in d if x % 2 == 0]
    if len(even) <= th*n/3: cnt[0] += 1
    else:
        cnt[1] += 1; assert sum(x <= floor(12/th) for x in even) > th*n/6
print('even case', cnt[0], 'saved node', cnt[1], '- degree bound always met')

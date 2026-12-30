# Own lead: the lower condition on X - Y.  Page: 2S + 6v.  S + 5v still builds every place asked; S does not.
import random
s = open('extreme.py').read().split('for mode, n, seed in')[0]
exec(s.replace('lo, hi = 2*S + 6*v,', 'lo, hi = LO(S, v),'))
for label, LO in (('X - Y from S + 5v', lambda S, v: S + 5*v), ('control, from S', lambda S, v: S)):
    print(label); run(60, 7, 'asstated')

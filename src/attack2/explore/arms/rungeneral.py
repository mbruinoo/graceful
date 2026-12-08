import sys
from recipe import general
from verify import check
for spec in sys.argv[1:]:
    b, s, k = map(int, spec.split(','))
    lab, E, L = general(b, s, k)
    try: r = check(lab, E, L, b, s, k)
    except AssertionError as e: r = 'FAIL ' + str(e)
    print(f'F(beta={b},s={s},k={k}) n={len(lab)}: {r}', flush=True)

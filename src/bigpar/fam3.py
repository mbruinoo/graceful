# fam3.py HEAD N1 N2 [J]: v with J spares, bare stem, HEAD (bracket string), for every total N1..N2
import sys
H = sys.argv[1]; J = int(sys.argv[4]) if len(sys.argv) > 4 else 2
for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
    st = n - 1 - J - H.count('(')
    if st >= 0: print('(' + '()' * J + '(' * st + H + ')' * st + ')')

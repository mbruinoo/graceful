# tochk.py: output of ug / rug run with SHOW=1 -> the row format of pchk.py (separate check)
import sys
from split_lib import parse
for i,l in enumerate(sys.stdin):
    if ' missing 0 ' not in l: continue
    h,_,o=l.partition('|')
    if not o.strip(): continue
    P,_=parse(l.split()[0]);print('FOUND',i,0,'|',*('%d-%d'%(P[j],j) for j in range(1,len(P))),'|',o.strip())

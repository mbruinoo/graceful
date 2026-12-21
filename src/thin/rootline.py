# rootline.py: bracket strings -> "0 -1 a-b ..." (root 0), input of parg
import sys
from split_lib import parse
for l in sys.stdin:
    P,_=parse(l.split()[0]);print(0,-1,*('%d-%d'%(P[i],i) for i in range(1,len(P))))

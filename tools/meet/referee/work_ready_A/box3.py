"""The hard skeleton (()()[()]) again, the direct box only, 160 past the least numbers in each of the 3 directions."""
import sys; sys.argv=['x','5','2','160']
import cover
from base import *
S=skeletons(5); c=next(c for c in S if cover.show(c)=='(()()[()])'); r=cover.job((*S[c],[x for x in load(5) if canon(x[1],x[2])==c])); print('box points',r[7],'missed',r[8],r[5],r[6])

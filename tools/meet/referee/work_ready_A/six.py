"""The six 6-node skeletons that cover.py 6 leaves open only because its inequalities use independent directions alone: with one further direction as a new start."""
import sys; sys.argv=['x','6','2','14']
import cover; cover.EXTRA=True
from base import *
names=['(()[()()()])','(()[()(())])','((())[(())])','(()[((()))])','(([()(())]))','(((()[()])))']
S=skeletons(6); by={}
for x in load(6): by.setdefault(canon(x[1],x[2]),[]).append(x)
J=[(*S[c],by[c]) for c in S if cover.show(c) in names]; assert len(J)==6
if __name__=='__main__':
    with cover.Pool(4) as po:
        for r in po.imap_unordered(cover.job,J,1): print(cover.show(r[0]),r[5][:50],r[6],'missed',r[8],flush=True)

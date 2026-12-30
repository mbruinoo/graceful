# Every single triple left out of the polyhedra: a labelling by search (at most three pieces per leg), or, failing that,
# an exhaustive proof that there is none (brute3.py).
import glob, subprocess
from brute3 import has
pts=set()
for f in glob.glob('cert/short/*.txt'):
    for l in open(f):
        if l.startswith('point'): pts.add(tuple(int(x) for x in l.split('|')[1].split()))
# all three equal and even are outside the region of the (0,0,0) classes; c < 14 is outside the family 2, 2, c
pts|={(a,a,a) for a in range(2,27,2)}|{(2,2,c) for c in list(range(2,14))+[18]}
exceptions=[]
for t in sorted(pts):
    if t[0]==t[2] and t[0]>=18:            # equal even legs, 18..26: the two arrangements of equal.py are much faster
        from equal import ARR
        if any(subprocess.run(['./side3','-one',l]+[str(x) for x in t],capture_output=True,text=True,timeout=900).stdout.startswith('cuts') for l in ARR): continue
    o=subprocess.run(['./side3','3']+[str(x) for x in t],capture_output=True,text=True,timeout=900).stdout
    if o.startswith('NONE'):
        assert has(t) is False, t
        exceptions.append(t)
print(len(pts),"points checked; without any labelling:",len(exceptions),exceptions)

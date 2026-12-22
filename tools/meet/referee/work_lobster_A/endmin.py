# (1) end node: is K >= 5m-4 the exact limit of the RECIPE?  (2) one arm each: the rotation argument, all f,h,g by brute force
from build import *;import itertools
for m in range(2,6):
    bad={}
    for a in itertools.product(range(1,6 if m<4 else 4),repeat=m):
        for K in range(0,5*m+3):
            if endpiece(K,a) is None:bad[K]=a
    print('end node m =',m,'recipe fails for some arms at K up to',max(bad),'example',bad[max(bad)],' bound 5m-4 =',5*m-4)

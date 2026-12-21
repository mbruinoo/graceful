# cbr.py: edge lists on stdin -> the tree plus " | x-y ..." = all outer brackets at a centroid (one per symmetry class of neighbour), for ends.cpp
import sys
from centroid import info
sys.setrecursionlimit(99999)
for s in sys.stdin:
    s=s.strip()
    if not s: continue
    E,A,c,b=info(s)
    def enc(x,p): return '('+''.join(sorted(enc(y,x) for y in A[x] if y!=p))+')'
    out={}
    for x in c:
        for y in A[x]: out.setdefault(tuple(sorted((enc(x,y),enc(y,x)))),(x,y))
    print(s,'|',*('%d-%d'%e for e in out.values()))

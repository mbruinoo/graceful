# Cross-check: the rooted codes that cannot carry 0, from zero.cpp (per-pair search) and zeroglobal.cpp
# (enumeration of all graceful labelled trees), must coincide for every n both cover.
import re, glob
from collections import defaultdict
A=defaultdict(set); B=defaultdict(set); Bn=set()
for f in glob.glob('zero_*.out'):
    for l in open(f):
        m=re.match(r'FAIL n=(\d+) .*rooted=(\S+)',l)
        if m: A[int(m.group(1))].add(m.group(2))
for f in glob.glob('zeroglobal_*.out'):
    cur=[]
    for l in open(f):
        m=re.match(r'\s*unreached rooted tree .*: (\S+)',l)
        if m: cur.append(m.group(1)); continue
        m=re.match(r'n=(\d+) ',l)
        if m: n=int(m.group(1)); B[n]|=set(cur); Bn.add(n); cur=[]
for n in sorted(Bn):
    print(f"n={n}: per-pair search {len(A[n])} failing orbits, global enumeration {len(B[n])}, identical sets: {A[n]==B[n]}")
# Lemma 1 (leaf peel) seen in the data: a rooted tree whose root is a leaf, "(" + X + ")", fails on n vertices
# exactly when X (its neighbour, in the tree minus the leaf) fails on n-1 vertices.
def single_child(c):
    depth=0
    for i,ch in enumerate(c[1:-1]):
        depth+= 1 if ch=='(' else -1
        if depth==0: return i==len(c)-3
    return False
for n in sorted(A):
    if n-1 not in A: continue
    leafroot={c for c in A[n] if single_child(c)}
    print(f"n={n}: failing leaf-rooted orbits {len(leafroot)}; = failing orbits at n-1 wrapped by one leaf: {leafroot=={'('+x+')' for x in A[n-1]}}")

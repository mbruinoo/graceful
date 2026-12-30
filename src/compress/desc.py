"""Describe trees: from the node with most equal non-leaf branches, list the branches. python3 desc.py FILE (MISS lines or edge lines)
L = leaf, P2/P3 = hanging path of 2/3 nodes, *k = a node with k leaves, (..) = a node with these branches."""
import sys
from collections import Counter
def read(line):
    t=[int(a) for a in line.replace('MISS','').split()]; g={}
    for a,b in zip(t[::2],t[1::2]): g.setdefault(a,[]).append(b); g.setdefault(b,[]).append(a)
    return g
def br(g,v,p):
    k=[br(g,w,v) for w in g[v] if w!=p]
    if not k: return 'L'
    if all(x=='L' for x in k): return 'P2' if len(k)==1 else '*%d'%len(k)
    if k==['P2']: return 'P3'
    return '('+fmt(k)+')'
def fmt(k):
    c=Counter(k); return ' '.join(('%dx%s'%(m,x) if m>1 else x) for x,m in sorted(c.items(),key=lambda z:(-z[1],z[0])))
def describe(g):
    def score(v):
        c=Counter(br(g,w,v) for w in g[v]); return (max([m for x,m in c.items() if x!='L'] or [0]),len(g[v]))
    v=max(g,key=score); return fmt([br(g,w,v) for w in g[v]])
if __name__=="__main__":
    for l in open(sys.argv[1]):
        if l.startswith('rule') or l.startswith('GAVE'): continue
        g=read(l); print(len(g),'nodes:',describe(g))

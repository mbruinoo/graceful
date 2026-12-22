# w2.py < w3beam output : to the format of find (YES / ?).  That finder may take off a leaf that a symmetry of (T,v) exchanges with y; then the mark is moved to that leaf, after checking that the two marked codes are equal.
import sys
from lib import *
for l in sys.stdin:
    t=l.split(); s=t[0]
    if t[2]!='FOUND': print(s,'?'); continue
    x=list(map(int,t[3:])); par,tag=flat(s); E=[(x[i],x[par[i]]) for i in range(1,len(par))]; c0=enc(parse(s)); pl=s.replace('[','(').replace(']',')'); done=False
    if not check(s,x):
        pos=[i for i,c in enumerate(pl) if c=='(']
        for u in range(1,len(par)):
            if u not in par and comes_off(E,x[u]):
                q=pl[:pos[u]]+'[]'+pl[pos[u]+2:]
                if enc(parse(q))==c0: s=q; break
    print(s,'YES',','.join(map(str,x)))

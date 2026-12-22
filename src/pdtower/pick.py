#!/usr/bin/env python3
"""pick.py K SEED < lines with a tree in them: K random lone marked leaves per tree; for v without leaves of its own etc. nothing special"""
import sys,random,subprocess
K=int(sys.argv[1]);R=random.Random(int(sys.argv[2]))
sys.argv=['mark.py','lone'];sys.stdin_=sys.stdin
src=open('mark.py').read().split("for l in sys.stdin")[0];exec(src)
for l in sys.stdin:
    t=[w for w in l.split() if w[0]=='(']
    if t:
        q=sorted(marks(parse(t[0])))
        for x in R.sample(q,min(K,len(q))):print(x)

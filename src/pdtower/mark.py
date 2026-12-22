#!/usr/bin/env python3
"""mark.py [lone] < trees: every tree once per leaf class not on v, that leaf marked *. lone: only leaves that are the only leaf on their node (the others follow by the clone lemma)."""
import sys
sys.setrecursionlimit(5000)
def parse(s):
    st=[[]]
    for c in s:
        if c=='(':st.append([])
        else:x=st.pop();st[-1].append(x)
    return st[0][0]
def code(t): return '('+''.join(sorted(map(code,t)))+')'
def marks(t,top=True):
    out=set();ks=[code(x) for x in t]
    for i,x in enumerate(t):
        rest=ks[:i]+ks[i+1:]
        if not x:
            if not top and (not lone or ks.count('()')==1): out.add('('+''.join(sorted(rest+['(*)']))+')')
        else:
            for q in marks(x,False): out.add('('+''.join(sorted(rest+[q]))+')')
    return out
lone='lone' in sys.argv
for l in sys.stdin:
    if l.strip():
        for q in sorted(marks(parse(l.split()[0]))):print(q)

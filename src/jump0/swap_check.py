# Reads the DUMP lines of swap.cpp and checks each from the definition. python3 swap_check.py < dump
import sys
good=bad=0
for l in sys.stdin:
    if not l.startswith('L '): continue
    a,b=l[2:].split(' E '); lab=list(map(int,a.split())); E=[tuple(map(int,t.split('-'))) for t in b.split(' r=')[0].split()]; n=len(lab)
    ok=sorted(lab)==list(range(n)) and len(E)==n and len({x for e in E[:2] for x in e})==4
    ln=[abs(lab[x]-lab[y]) for x,y in E]
    for drop in (0,1):  # both trees: spanning, and every length once
        F=[e for i,e in enumerate(E) if i!=drop]; c=list(range(n))
        for x,y in F: c=[c[x] if z==c[y] else z for z in c]
        ok=ok and len(set(c))==1 and sorted(k for i,k in enumerate(ln) if i!=drop)==list(range(1,n))
    good+=ok; bad+=not ok
print('checked from the definition: good',good,'bad',bad)

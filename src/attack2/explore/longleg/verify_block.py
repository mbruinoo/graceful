# Verify an own_tb "SAT (..) (..)" line independently: labels and lengths each exactly m+1..m+N, lengths strictly decreasing outward.
import sys,re,subprocess
def check(m,legs):
    out=subprocess.run(['./own_tb',str(m)]+[str(x) for x in legs],capture_output=True,text=True).stdout.splitlines()[0]
    if not out.startswith('SAT'): return out
    L=[list(map(int,g.split())) for g in re.findall(r'\(([^)]*)\)',out)]
    N=sum(legs); labs=[x for l in L for x in l]; lens=[]
    for l in L:
        prev=0; last=10**9
        for x in l:
            d=abs(x-prev); lens.append(d); assert d<last,'not decreasing'; last=d; prev=x
    assert sorted(labs)==list(range(m+1,m+N+1)) and sorted(lens)==list(range(m+1,m+N+1)),'bad'
    assert sorted(len(l) for l in L)==sorted(legs)
    return 'SAT verified'
for spec in sys.argv[1:]:
    a=list(map(int,spec.split(','))); print(spec, check(a[0],a[1:]))

# stats.py -- replay a placement with ../../folds/lib.replay, check rule 33 with ../../folds/verify_rule.obeys,
# and measure the unused set over time: number of runs, holes (=runs other than the longest), largest hole.
import sys, os, bisect
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','..','folds'))
import lib
from verify_rule import obeys
def first_break(n,steps):
    ok,why=obeys(n,steps,33)
    if ok: return None,''
    lo,hi=1,len(steps)            # smallest prefix length that fails
    while lo<hi:
        mid=(lo+hi)//2
        if obeys(n,steps[:mid],33)[0]: lo=mid+1
        else: hi=mid
    return lo,obeys(n,steps[:lo],33)[1]     # step number lo (1-based, = bracket length n-1-lo)
def analyse(n,E,lab,full=True):
    f=[l+1 for l in lab]; steps=lib.replay(n,E,f)
    # run statistics, from the 'runs' field of lib.replay (state before each step) plus the final state
    mr=0; mh=0; ml=0; trace=[]
    for s in steps:
        R=s['runs']; L=sorted((b-a+1 for a,b in R),reverse=True)
        mr=max(mr,len(R)); mh=max(mh,L[1] if len(L)>1 else 0); ml=max(ml,sum(1 for x in L if x>=2))
        trace.append(len(R))
    fb,why=first_break(n,steps)
    return dict(ok=fb is None,first=fb,why=why,t=(n-1-fb) if fb else None,maxruns=mr,maxhole=mh,maxlong=ml,steps=steps)

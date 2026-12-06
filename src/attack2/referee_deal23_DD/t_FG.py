import sys, itertools, random, time
sys.path.insert(0,'.')
from rows import *
def vectors(J, lo, hi):
    return itertools.combinations_with_replacement(range(hi,lo-1,-1), J)
def runF(J, lo, hi):
    tot=ok=skip=0; fails=[]; cases={'a':0,'b':0,'c':0}
    for v in vectors(J,lo,hi):
        v=list(v)
        try:
            res=thmF(J,v)
        except ConstructionError as e:
            fails.append((v,'CE '+str(e))); continue
        if res is None: skip+=1; continue
        st,case=res; cases[case]+=1
        tot+=1
        r=check(st,v)
        if r: fails.append((v,r))
        else: ok+=1
    return tot,ok,skip,fails,cases
def runG(J, lo, hi):
    tot=ok=skip=0; fails=[]
    for v in vectors(J,lo,hi):
        v=list(v)
        if min(v)!=1: continue
        try:
            st=thmG(J,v)
        except ConstructionError as e:
            fails.append((v,'CE '+str(e))); continue
        if st is None: skip+=1; continue
        tot+=1
        r=check(st,v)
        if r: fails.append((v,r))
        else: ok+=1
    return tot,ok,skip,fails
if __name__=='__main__':
    for J,hi in [(10,7),(14,6),(18,5),(22,4),(26,4),(30,3),(34,3),(38,3)]:
        t=time.time(); r=runF(J,2,hi); print('F J=%d sizes<=%d  built&ok=%d/%d  hyp-fail(skipped)=%d  fails=%s cases=%s  %.1fs'%(J,hi,r[1],r[0],r[2],r[3][:3],r[4],time.time()-t)); sys.stdout.flush()
    for J,hi in [(7,7),(11,6),(15,5),(19,4),(23,4),(27,3),(31,3),(35,3)]:
        t=time.time(); r=runG(J,1,hi); print('G J=%d sizes<=%d  built&ok=%d/%d  hyp-fail(skipped)=%d  fails=%s  %.1fs'%(J,hi,r[1],r[0],r[2],r[3][:3],time.time()-t)); sys.stdout.flush()

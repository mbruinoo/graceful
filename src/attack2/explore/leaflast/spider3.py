# The 3-leg spiders whose centre can carry 0 but admits no L/D/P/T build with 0 pinned (zerobuild/REPORT.md):
# does a whole leg go on last (branch step at 0, remainder graceful after closing up)?  First layer only.
import sys
sys.argv=[sys.argv[0],'120']
exec(open('branchk.py').read().split('def forked')[0])
for legs in [(14,6,1),(15,5,1),(16,6,1),(17,7,1),(20,5,3),(20,6,3),(21,4,4),(21,7,1)]:
    E=spider(legs); res=[]
    for S in sorted(branches(E,0),key=len):
        r=solve(E,0,S); res.append('leg of %d last: %s'%(len(S),r))
    print('S%s n=%d: %s'%(legs,len(E)+1,'; '.join(res)),flush=True)

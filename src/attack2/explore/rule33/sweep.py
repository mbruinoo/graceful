# sweep.py -- task 1: which section-20 builds obey rule 33?  J <= 40, M <= 30 (default).
# Prints one summary line per family: obeys for which (J,M); else the first breaking step and its reason,
# and the maximum number of runs / largest hole over all (J,M) tested.
import sys, families as F, stats as S
from collections import defaultdict
JMAX=int(sys.argv[1]) if len(sys.argv)>1 else 40; MMAX=int(sys.argv[2]) if len(sys.argv)>2 else 30
rows=[]
def run(name,J,M,pl):
    n,E,lab=F.tree_and_labels(pl)
    assert len(pl[1])==J
    r=S.analyse(n,E,lab)
    rows.append((name,J,M,n,r['ok'],r['first'],r['t'],r['why'],r['maxruns'],r['maxhole'],r['maxlong']))
for J in (4,5,8,9,12,13):
    for i,seq in enumerate(F.osk_seqs(J)):
        for M in range(1,MMAX+1):
            run('skolem20.1#%d'%i,J,M,F.skolem(J,M,seq)); run('skolem20.1#%d+1'%i,J+1,M,F.plus1(F.skolem(J,M,seq),M))
for J in range(4,JMAX+1):
    if J==6: continue
    hk=J%4 in (2,3)
    for M in range(2 if hk else 1,MMAX+1):
        run('hubset20.%d'%(7 if hk else 6),J,M,F.hubset(J,M))
        if J+1<=JMAX: run('hubset20.%d+1'%(7 if hk else 6),J+1,M,F.plus1(F.hubset(J,M),M))
for J in (3,6,7):
    for M in range(1,MMAX+1):
        run('hooked20.3',J,M,F.hooked(J,M)); run('hooked20.3+1',J+1,M,F.plus1(F.hooked(J,M),M))
for M in range(2,MMAX+1):
    run('ruleU',3,M,F.ruleU(M)); run('ruleU+1',4,M,F.plus1(F.ruleU(M),M))
    if M%2==0: run('ruleE',3,M,F.ruleE(M))
import pickle; pickle.dump(rows,open(sys.argv[3] if len(sys.argv)>3 else '/dev/null','wb'))
fam=defaultdict(list)
for r in rows: fam[r[0]].append(r)
for k,v in fam.items():
    good=[(r[1],r[2]) for r in v if r[4]]; bad=[r for r in v if not r[4]]
    print('%-18s cases=%4d obey=%4d  maxruns=%d maxhole=%d maxlongruns=%d'%(k,len(v),len(good),max(r[8] for r in v),max(r[9] for r in v),max(r[10] for r in v)))
    if bad:
        reasons=defaultdict(int)
        for r in bad: reasons[r[7]]+=1
        print('    break reasons:',dict(reasons),' first-break step range %d..%d'%(min(r[5] for r in bad),max(r[5] for r in bad)))
        ex=bad[0]; print('    e.g. J=%d M=%d n=%d breaks at step %d (bracket length %d): %s'%(ex[1],ex[2],ex[3],ex[5],ex[6],ex[7]))
    if good and bad: print('    obeys at:',good[:40])

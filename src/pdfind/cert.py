# cert.py PREFIX [-sorted] < TREES: for each tree without a line, write formula and proof (solver glucose4) and have them checked by out/rup
import sys,subprocess
from pysat.solvers import Solver
from exact import model
for l in sys.stdin:
    s=l.split()[0];nv,cl,_,m=model(s,'-sorted' in sys.argv);p=sys.argv[1]
    with Solver('glucose4',bootstrap_with=cl,with_proof=True) as S:
        if S.solve(): print(s,'has a line');continue
        open(p+'.cnf','w').write(f'p cnf {nv} {len(cl)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cl));P=S.get_proof();open(p+'.drup','w').write('\n'.join(P)+'\n')
    print(s,m,'nodes',len(P),'proof lines',subprocess.run(['./out/rup',p+'.cnf',p+'.drup'],capture_output=True,text=True).stdout.replace('\n',' '),flush=True)

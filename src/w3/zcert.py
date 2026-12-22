# zcert.py < trees with y marked []: "no graceful line with v on 0 lets y come off alone" as a formula (model of ../pdfind/exact.py), refutation by glucose4, every step checked by ../pdfind/rup.cpp
import sys,subprocess,os; sys.path.insert(0,'../pdfind'); import exact; from chk import tree; from pysat.solvers import Solver
for l in sys.stdin:
    s=l.split()[0]; t=s.replace('[','(').replace(']',')'); n=len(s)//2; y=[i for i in range(1,n) if tree(s,i)==tree(s,None)]
    exact.classes=lambda par:[y]          # only this kind of leaf has to come off, alone
    nv,cl,_,m=exact.model(t,False,True); p=f'out/z{os.getpid()}'
    with Solver('glucose4',bootstrap_with=cl,with_proof=True) as S:
        if S.solve(): print(s,n,'has a line',flush=True); continue
        P=S.get_proof()
    open(p+'.cnf','w').write(f'p cnf {nv} {len(cl)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cl)); open(p+'.drup','w').write('\n'.join(P)+'\n')
    print(s,n,'nodes, proof lines',len(P),subprocess.run(['out/rup',p+'.cnf',p+'.drup'],capture_output=True,text=True).stdout.replace('\n',' '),flush=True); os.remove(p+'.cnf'); os.remove(p+'.drup')

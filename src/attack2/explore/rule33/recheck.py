# recheck.py FILE... -- re-check found files ('FOUND stems K A M n=.. labels ...') with the folds checker
# (lib.replay + verify_rule.obeys(.,.,33)) on the tree built by gen_stems.py (not by f33sat.tree), and print run statistics.
import sys, os, gen_stems
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','..','folds'))
import lib; from verify_rule import obeys
for p in sys.argv[1:]:
    w=open(p).read().split(); K,A,M=map(int,w[2:5]); lab=list(map(int,w[w.index('labels')+1:]))
    E=gen_stems.stems(K,A,M); n=len(E)+1; assert len(lab)==n
    st=lib.replay(n,E,[l+1 for l in lab]); ok,why=obeys(n,st,33)
    mr=max(len(s['runs']) for s in st); nh=max(sum(1 for a,b in s['runs'] if a==b) for s in st)
    print(os.path.basename(p),'n=%d'%n,'rule33' if ok else 'FAILS '+why,'max runs %d, max single-cell holes %d'%(mr,nh),'centre label',lab[0])

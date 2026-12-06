# save_found.py RESULTS TREES IDX K A M : take tidy's labeling (1..n) of tree IDX, re-check it with ../../f33sat/f33sat.check
# (lib.replay + verify_rule.obeys 33) and write ../../f33sat/found/stems_K_A_M.txt in the format of the other found files.
import sys, os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','..','f33sat'))
import f33sat
res,trees,idx=sys.argv[1],sys.argv[2],int(sys.argv[3]); K,A,M=sys.argv[4:7]
lab=None
for l in open(res):
    if l.startswith('T %d '%idx) and 'labels:' in l: lab=[int(x)-1 for x in l.split('labels:')[1].split()]
assert lab, 'no labeling'
n,E=f33sat.tree(['stems',K,A,M])
line=open(trees).read().split('\n')[idx]; t=list(map(int,line.split())); assert list(zip(t[::2],t[1::2]))==E, 'tree differs'
f33sat.check(n,E,lab,rule=True)
out=os.path.join(H,'..','..','f33sat','found','stems_%s_%s_%s.txt'%(K,A,M))
open(out,'w').write('FOUND stems %s %s %s n=%d labels %s\n'%(K,A,M,n,' '.join(map(str,lab))))
print('ok, written',out)

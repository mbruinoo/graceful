# starcores.py C J1 J2 ..: every rooted tree on C nodes, v (outermost) of degree >= 4, with J extra leaves hung on one node w other than v (w up to symmetry); one tree per line
import sys,subprocess
sys.path.insert(0,'../pdfind')
from pdlib import parse,kids
c=int(sys.argv[1]);J=[int(a) for a in sys.argv[2:]];out=set()
for s in subprocess.run(['out/trees',str(c),'r'],capture_output=True,text=True).stdout.split():
    K=kids(parse(s))
    if len(K[0])<4: continue
    for j in J:
        for w in range(1,c):
            f=lambda u:'('+''.join(sorted([f(k) for k in K[u]]+(['()']*j if u==w else [])))+')'
            out.add(f(0))
for t in sorted(out): print(t)

# holes.py SIZE CODE.. : what is still uncovered (after skel.py), by parity
import sys,re; sys.path.insert(0,'src/ready'); from skel import *; from collections import Counter
size=int(sys.argv[1])
for code in sys.argv[2:]:
    s=Sk(code)
    for l in open(f'src/ready/out/skel{size}.txt'):
        c,x=l.rstrip().split(' |')
        if re.sub(r'\d','',c)==code: s.add(x)
    h=s.holes(); h.sort(key=lambda q:(sum(q),q)); print(code,'mins',s.mn,'free',s.free,'top',s.top,'holes',len(h),Counter(tuple(x%2 for x in q) for q in h)); print(h[:30],h[-5:])
    far=[(C,x) for (C,x) in s.C.values() if sum(v==9 for v in C[1].values())<=2*len(C[2]) and h and all((C[0][u]-h[0][i])%2==0 for i,u in enumerate(s.free))]
    for C,x in far[:12]: print(C,x)

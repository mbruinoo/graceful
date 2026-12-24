# out/b18..b30.txt -> out/bad.txt : one line per unsettled pair, "word" + N/L (spine node / leaf) + step from 0
import sys
s=set()
for n in range(18,31):
    try: f=open('out/b%d.txt'%n)
    except OSError: print('missing',n);continue
    for l in f:
        p=l.split()
        if p and p[0]=='BAD' and len(p)>=7:
            w=p[1];v=int(p[2]);L=len(w)
            lf=[i for i in range(L) if w[i]=='1']
            s.add(w+('N%d'%v if v<L else 'L%d'%lf[v-L]))
open('out/bad.txt','w').write('\n'.join(sorted(s))+'\n');print(len(s),'pairs')

# a hub with the given arms (comma separated words), built by the argument (arms one at a time, last one without a throat) and tested from the definition
from build_B import *
v0,ar='0',sys.argv[2].split(',');w=v0+ar[0];E2=edges(w,0,None);m=nn(w)
for a in ar[1:]: E2+=edges(a,m,0);m+=nn(a)
for t in range(5):
    l=line(w,side(w)-1-t);n=nn(w)
    if not l: continue
    r=l
    for b in ar[1:-1]:
        r=r and swallow(r[0],r[1],0,b,n);n+=nn(b)
    if not r: continue
    A,Bn=r;a=ar[-1];M=nn(a);d=len(A)-1-A.index(0)
    for s in (d,M-1-d):
        z=line(a,s) if 0<=s<side(a) else None
        if z:
            o=[q+n for q in z[0]+z[1][::-1]];o=o[::-1] if s==d else o;o=A+o+Bn[::-1];print(m,'nodes, test',check(o,E2));print('brackets',' '.join(f'{min(o.index(x),o.index(y))}-{max(o.index(x),o.index(y))}' for x,y in E2),'; v on slot',o.index(0));raise SystemExit

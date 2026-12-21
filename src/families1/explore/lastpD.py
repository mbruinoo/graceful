import sys
from blocks2 import ok_line
from lastp import C1
def single(L,a):
    core=C1(L-1); s=(L+5)//3; ln=core[:s]+['x']*a+core[s:]
    return [g for g in range(len(ln)+1) if ok_line(ln[:g]+['p%d'%L]+ln[g:],L)]
def dstep(L,a):
    core=C1(L-1); s=(L+5)//3; ln=core[:s]+['x']*(a-1)+core[s:]; m=len(ln); out=[]
    for g1 in range(m+2):
        for g2 in range(m+2):
            if g1==g2: continue
            nl=list(ln)
            for v,g in sorted([('p%d'%L,g1),('x',g2)],key=lambda z:z[1]): nl.insert(g,v)
            if ok_line(nl,L): out.append((g1,g2))
    return out
if __name__=="__main__":
  for L in [int(z) for z in sys.argv[1].split(',')]:
    print(L, ' '.join('%d:%s%s'%(a,'S' if single(L,a) else '', 'D' if a>0 and dstep(L,a) else '') for a in range(0,15)))

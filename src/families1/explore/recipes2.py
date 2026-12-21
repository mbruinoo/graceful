import sys
from blocks2 import configs2, ok_line
from blocks import zz
def base(qt,rev,L):
    P=['p%d'%i for i in range(1,L+1)]
    Q=(['A','w'] if qt=='Aw' else ['B','w'])+P
    return zz(Q[::-1] if rev else Q)
def apply(line,ins):
    for v,(side,i) in ins:
        g=i if side=='L' else len(line)-i
        line=line[:g]+[v]+line[g:]
    return line
def gen(L0,depth=3,reach=3):
    out=[]
    for qt in ('Aw','Bw'):
        for rev in (0,1):
            b=base(qt,rev,L0)
            def rec(line,ins,have):
                if 'A' in have and 'B' in have: out.append((qt,rev,tuple(ins)))
                if len(ins)>=depth: return
                cands=[]
                if 'A' not in have: cands.append('A')
                if 'B' not in have: cands.append('B')
                if 'A' in have: cands.append('X%d'%sum(1 for v in have if v[0]=='X'))
                if 'B' in have: cands.append('Y%d'%sum(1 for v in have if v[0]=='Y'))
                for v in cands:
                    for side in 'LR':
                        for i in range(reach+1):
                            if side=='R' and i==0 and False: pass
                            g=i if side=='L' else len(line)-i
                            if side=='R' and i<=0: g=len(line)
                            nl=line[:g]+[v]+line[g:]
                            if ok_line(nl,L0): rec(nl,ins+[(v,(side,i))],have|{v})
            rec(b,[],{qt[0]})
    return list(dict.fromkeys(out))
if __name__=="__main__":
    L0=int(sys.argv[1]); Ls=[int(z) for z in sys.argv[2].split(',')]
    R=gen(L0); print(len(R),"recipes"); sys.stdout.flush()
    for r in R:
        row=[]
        for L in Ls:
            c=apply(base(r[0],r[1],L),r[2])
            if not ok_line(c,L): row.append('-'); continue
            s=configs2(c,L)
            row.append(','.join(sorted(set(k for k,_,_ in s))) if s else '.')
        if any(x not in '-.' for x in row): print(r,row); sys.stdout.flush()

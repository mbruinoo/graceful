import sys
from blocks2 import ok_line
from lastp import C1
for L in [int(z) for z in sys.argv[1].split(',')]:
    h=(L-1)//3; d=(h+1)//2; core=C1(L-1); n0=len(core); P='p%d'%L; out=[]
    for pos in range(4):
        for g in range(1,n0+1):
            for c in range(-4,8):
                good=[]
                for u in range(0,6):
                    v=u+c
                    if v<0: continue
                    parts=[['x']*u,[P],['x']*v]; w=[]
                    for i,p in enumerate(parts):
                        if i==pos: w+=['y']
                        w+=p
                    if pos==3: w+=['y']
                    ln=core[:g]+w+core[g:]
                    good.append(ok_line(ln,L))
                if sum(good)>=3 and good[-1]: out.append((pos,g,c,'a parity',(c)%2,'d',d))
    print(L,out)

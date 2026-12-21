import sys, itertools
from blocks2 import ok_line
from lastp import C1
def run(L,k=2,E=6):
    core=C1(L-k); n0=len(core); Z=['p%d'%i for i in range(L-k+1,L+1)]; sols=[]
    for perm in itertools.permutations(Z):
        for g in range(1,n0+1):
            for es in itertools.product(range(E+1),repeat=k+1):
                w=['x']*es[0]
                for i,z in enumerate(perm): w+= [z]+['x']*es[i+1]
                ln=core[:g]+w+core[g:]
                if ok_line(ln,L): sols.append((g,perm,es))
    return sols
for L in [int(z) for z in sys.argv[1].split(',')]:
    s=run(L); h=(L-1)//3; d=(h+1)//2
    print(L,'d',d,len(s)); 
    for x in s[:40]: print('   ',x, 'a=',sum(x[2]))

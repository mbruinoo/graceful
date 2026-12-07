import sys; sys.dont_write_bytecode=True
from blk import solve, show, legstr
"""Fat 3-cycle layout for k=6m+1: bands of width W=2m-1 (h=m-1)
 b1=[m+3,3m+1] b2=[3m+2,5m] b3=[5m+4,7m+2] b4=[7m+3,9m+1] b5=[9m+5,11m+3] b6=[11m+4,13m+2]
 singles: m+1,m+2 (outers), 5m+1..5m+3, 9m+2..9m+4 (two of them outers).
 Outers forced: m+1,m+2, b1,b2,b4; allowed additionally: the six middle singles."""
def layout(m):
    b1=set(range(m+3,3*m+2)); b2=set(range(3*m+2,5*m+1)); b4=set(range(7*m+3,9*m+2))
    S=set(range(5*m+1,5*m+4))|set(range(9*m+2,9*m+5))
    return b1,b2,b4,S
def run(m,T=60,pieces=False,seed=0):
    k=6*m+1
    b1,b2,b4,S=layout(m)
    force=b1|b2|b4|{m+1,m+2}
    def extra(M,isO,legs):
        for z in force: M.Add(isO[z]==1)
    return solve(m,k,allowO=force|S,T=T,pieces=pieces,extra=extra,seed=seed)
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        r=run(m,float(sys.argv[3]),pieces=len(sys.argv)>4)
        print(m,6*m+1,r[1],r[2],flush=True)
        if r[0]: print(show(m,6*m+1,r[0])); print(legstr(r[0]),flush=True)

# test "core + blocks": insert t copies of x (on A) and t of y (on B) into a core line, in a fixed shape, t = 1..T
import sys
def grace(line, E):
    pos = {v: i for i, v in enumerate(line)}
    Ls = sorted(abs(pos[u] - pos[v]) for u, v in E if u in pos and v in pos)
    return len(Ls)==len(line)-1 and Ls == list(range(1, len(line)))
def tree(L):
    return [('A','w'),('B','w'),('w','p1')]+[('p%d'%i,'p%d'%(i+1)) for i in range(1,L)]
def zz(Q):  # Q[0] on slot 0
    M=len(Q); line=[None]*M
    for i,q in enumerate(Q): line[i//2 if i%2==0 else M-1-i//2]=q
    return line
def shaped(core, gx, gy, t, shape):
    # shape 'sep': x block (x^t) at gap gx, y block at gap gy. 'xy': (x y)^t at gap gx. 'yx': (y x)^t at gap gx
    out=[]; n=len(core)
    for g in range(n+1):
        if shape=='sep':
            if g==gx: out+=['x']*t
            if g==gy: out+=['y']*t
        elif g==gx: out+=(['x','y'] if shape=='xy' else ['y','x'])*t
        if g<n: out.append(core[g])
    return out
def edges_t(E, line):
    # name leaves uniquely
    E=list(E); L2=[]; cx=cy=0
    for v in line:
        if v=='x': cx+=1; L2.append('x%d'%cx); E.append(('A','x%d'%cx))
        elif v=='y': cy+=1; L2.append('y%d'%cy); E.append(('B','y%d'%cy))
        elif v.startswith('Y'): L2.append(v); E.append(('B',v))
        elif v.startswith('X'): L2.append(v); E.append(('A',v))
        else: L2.append(v)
    return L2,E
def configs(core, E, T=5, endB=True):
    n=len(core); sols=[]
    for shape in ('sep','xy','yx'):
        for gx in range(n+1):
            for gy in (range(n+1) if shape=='sep' else [None]):
                ok=True
                for t in range(1,T+1):
                    ln=shaped(core,gx,gy,t,shape); l2,E2=edges_t(E,ln)
                    if not grace(l2,E2) or (endB and l2[0]!='B' and l2[-1]!='B'): ok=False; break
                if ok: sols.append((shape,gx,gy))
    return sols
def core_C1(L, c=0, d=0):
    # B, A, zigzag(w,p1..pL) mirrored so w on top; plus c extra y's (Y1..Yc) on top as end inserts on B
    P=['w']+['p%d'%i for i in range(1,L+1)]
    z=zz(P)[::-1]       # w on top
    line=['B','A']+z
    E=tree(L)
    for i in range(c): line.append('Y%d'%i)
    return line,E
if __name__=="__main__":
    c=int(sys.argv[1]); Lmax=int(sys.argv[2])
    for L in range(1,Lmax+1,3):
        line,E=core_C1(L,c); assert grace(*edges_t(E,line)[::1]) if False else True
        l2,E2=edges_t(E,line); assert grace(l2,E2), line
        s=configs(line,E)
        print(L, L%15, len(s), s[:4])

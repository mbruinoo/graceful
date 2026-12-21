import sys
from blocks2 import ok_line, configs2
from lastp import C1
def bases(L, k, maxx):
    start=tuple(C1(L-k)); seen={start}; frontier=[start]
    while frontier:
        nf=[]
        for ln in frontier:
            nx=ln.count('x'); nxt=[i for i in range(L-k+1,L+1) if 'p%d'%i not in ln]
            pn='p%d'%nxt[0] if nxt else None
            moves=[]
            if pn: moves.append((pn,))
            if nx<maxx: moves.append(('x',))
            if pn and nx<maxx: moves.append((pn,'x'))
            if nx+2<=maxx: moves.append(('x','x'))
            m=len(ln)
            for mv in moves:
                if len(mv)==1:
                    for g in range(m+1):
                        nl=ln[:g]+mv+ln[g:]
                        if nl not in seen and ok_line(list(nl),L): seen.add(nl); nf.append(nl)
                else:
                    for g1 in range(m+2):
                        for g2 in range(m+2):
                            if g1==g2: continue
                            nl=list(ln)
                            for v,g in sorted([(mv[0],g1),(mv[1],g2)],key=lambda z:z[1]): nl.insert(g,v)
                            nl=tuple(nl)
                            if nl not in seen and ok_line(list(nl),L): seen.add(nl); nf.append(nl)
        frontier=nf
    return [l for l in seen if all('p%d'%i in l for i in range(L-k+1,L+1))]
if __name__=="__main__":
    for L in [int(z) for z in sys.argv[1].split(',')]:
        h=(L-1)//3; d=(h+1)//2
        for k in (1,2,3):
            res={}
            B=bases(L,k,d+2)
            for b in B:
                if b[0]!='B' and b[-1]!='B': continue
                s=configs2(list(b),L,T=3,kinds=('xx',))
                if s: res.setdefault(b.count('x'),[]).append((' '.join(b),s[0]))
            print(L,'d',d,'k',k,len(B),'bases; growable x-counts',sorted(res))
            for c in sorted(res):
                if c%2!=d%2: print('     ',c,res[c][0])
            sys.stdout.flush()

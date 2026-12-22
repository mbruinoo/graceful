"""Coverage.  cover.py s [K] [B] : for every skeleton with s inner nodes, own check of all stored lines, own list of clean sets (all of size <= K, plus
the sets named in tri.txt, each checked), own cones, then (a) SMT text given to two solvers, z3 and cvc5; (b) every point of the box [least, least+B]^free
filled in directly from base + sums of directions, no inequalities."""
from base import *
import sys, z3, cvc5, numpy as np
from fractions import Fraction as Fr
from math import lcm
from multiprocessing import Pool
s=int(sys.argv[1]); K=int(sys.argv[2]) if len(sys.argv)>2 else 2; B=int(sys.argv[3]) if len(sys.argv)>3 else 60
EXTRA=False
def nsum(g,H):       # is g a sum of members of H (with repetition)?
    todo=[g];seen=set()
    while todo:
        x=todo.pop()
        if not any(x): return True
        for h in H:
            y=tuple(a-b for a,b in zip(x,h))
            if min(y)>=0 and y not in seen: seen.add(y); todo.append(y)
    return False
def inverse(S,d):
    """S: k independent directions in Z^d. m = A(h-b), 0 = Z(h-b): rational left inverse by Gauss-Jordan on columns"""
    k=len(S); M=[[Fr(S[j][i]) for j in range(k)]+[Fr(i==c) for c in range(d)] for i in range(d)]; r=0
    for c in range(k):
        q=next((i for i in range(r,d) if M[i][c]),None)
        if q is None: return None
        M[r],M[q]=M[q],M[r]; t=M[r][c]; M[r]=[x/t for x in M[r]]
        for i in range(d):
            if i!=r: t=M[i][c]; M[i]=[x-t*y for x,y in zip(M[i],M[r])]
        r+=1
    return [m[k:] for m in M]
def member(b,S,d):   # SMT text: h in b + N S
    con=[]
    for i,row in enumerate(inverse(S,d) if S else [[Fr(i==c) for c in range(d)] for i in range(d)]):
        D=1
        for x in row: D=lcm(D,x.denominator)
        c=[int(x*D) for x in row]; k=-sum(a*q for a,q in zip(c,b))
        t='(+ '+' '.join(f'(* {a if a>=0 else f"(- {-a})"} h{j})' for j,a in enumerate(c))+f' {k if k>=0 else f"(- {-k})"})'
        if i<len(S):
            con.append(f'(>= {t} 0)')
            if D>1: con.append(f'(= (mod {t} {D}) 0)')
        else: con.append(f'(= {t} 0)')
    return '(and true '+' '.join(con)+')'
def job(a):
    P,p,L=a; n=len(P); lo=least(P,p); free=[u for u in range(1,n) if u!=p]; d=len(free); cones=set(); ncs=0; nd=0
    for f,Q,q,lv,pos,edges,own,named in L:
        check_line(Q,q,lv,pos,edges)
        lf=[x for x in own if own[x] not in (0,q)]; G=set()
        sets=[D for k in range(1,K+1) for D in itertools.combinations(lf,k) if clean(pos,edges,set(D))]
        for D in named: assert len(set(D))==len(D) and all(x in lf for x in D) and clean(pos,edges,set(D)); nd+=1
        ncs+=len(sets)
        for D in sets+named: G.add(tuple(sum(own[x]==u for x in D) for u in range(n)))
        G=sorted(G,key=sum); H=[]
        for g in G:
            if not nsum(g,H): H.append(g)
        for m in isos(Q,q,P,p):
            r=lambda t: tuple(dict((m[u],t[u]) for u in range(n))[w] for w in free)
            cones.add((r(lv),tuple(sorted(map(r,H)))))
    l=[lo[u] for u in free]
    if d==0: return canon(P,p),len(L),ncs,nd,len(cones),'point' if L else 'OPEN','point',1,0
    # box
    A=np.zeros((B+1,)*d,bool)
    for b,H in cones:
        o=[x-y for x,y in zip(b,l)]
        if max(o)>B: continue
        R=np.zeros_like(A); R[tuple(o)]=True
        for g in H:
            ax=next(i for i in range(d) if g[i])
            for t in range(g[ax],B+1):
                dst=[slice(g[i],None) for i in range(d)]; src=[slice(None,B+1-g[i]) for i in range(d)]; dst[ax]=t; src[ax]=t-g[ax]
                if max(g)<=B: R[tuple(dst)]|=R[tuple(src)]
        A|=R
    miss=int((~A).sum())
    # solvers
    decl='(set-logic ALL)'+''.join(f'(declare-const h{j} Int)(assert (>= h{j} {l[j]}))' for j in range(d)); asr=set()
    for b,H in cones:
        if not H: asr.add(f'(assert (not {member(b,[],d)}))')
        for k in range(1,min(d,len(H))+1):
            for S in itertools.combinations(H,k):
                if inverse(S,d) is None: continue
                if k<min(d,len(H)) and any(x not in S and inverse(S+(x,),d) for x in H): continue    # not a largest independent set
                asr.add(f'(assert (not {member(b,S,d)}))')
                if EXTRA:                                             # also start one other direction further out (still inside the cone)
                    for x in H:
                        if x not in S: asr.add(f'(assert (not {member(tuple(a+c for a,c in zip(b,x)),S,d)}))')
    txt=decl+'\n'+'\n'.join(sorted(asr))+'\n'
    zs=z3.Solver(); zs.set('timeout',100000); zs.from_string(txt); rz=str(zs.check())
    tm=cvc5.TermManager(); c=cvc5.Solver(tm); c.setOption('tlimit-per','100000'); ip=cvc5.InputParser(c); ip.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,txt,'x'); sm=ip.getSymbolManager()
    while True:
        cmd=ip.nextCommand()
        if cmd.isNull(): break
        cmd.invoke(c,sm)
    rc=str(c.checkSat())
    return canon(P,p),len(L),ncs,nd,len(cones),rz+(str(zs.model()) if rz=='sat' else ''),rc,A.size,miss
def show(c): return ('[' if c[0] else '(')+''.join(map(show,c[1:]))+(']' if c[0] else ')')
if __name__=='__main__':
    S=skeletons(s); by={c:[] for c in S}; tot=0
    for x in load(s): by[canon(x[1],x[2])].append(x); tot+=1
    print('inner nodes',s,'skeletons',len(S),'stored lines',tot)
    good=0
    with Pool(4) as po:
        for r in po.imap_unordered(job,[(P,p,by[c]) for c,(P,p) in S.items()],1):
            ok=r[5] in('unsat','point') and r[6] in('unsat','point') and r[8]==0; good+=ok
            print(show(r[0]),'lines',r[1],'clean sets',r[2],'named sets',r[3],'cones',r[4],'z3',r[5],'cvc5',r[6],'box points',r[7],'missed',r[8],'' if ok else '  <<<<',flush=True)
    print('settled by both solvers and the box:',good,'of',len(S))

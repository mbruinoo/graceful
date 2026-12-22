# Step (d) for EVERY r >= rmin: python3 proof.py K rmin cap [caps "7 1"]. Walks all orders of step types; at each the
# formula "slots exist" goes to z3 with r unknown. unsat closes the branch for all r. Prints depth reached and leftovers.
import sys,time,z3,multiprocessing as mp
from smt import *
O=Sym; K,rmin,cap=map(int,sys.argv[1:4]); CAPS=sorted(map(int,sys.argv[4].split()),reverse=True) if len(sys.argv)>4 else None
DUMP=__import__('os').environ.get('DUMP')
TO=int(__import__('os').environ.get('TO','50000'))
def name(s,L,tag):   # fresh names for the slots keep the formula flat
    M=Line(L.r,z3.Int('T_'+tag)); s.add(M.T==L.T); M.t=L.t; M.par=list(L.par); M.legs=[list(l) for l in L.legs]
    for i,p in enumerate(L.pos): x=z3.Int('p%d_%s'%(i,tag)); s.add(x==p); M.pos.append(x)
    return M
def okcaps(L):
    if CAPS is None: return True
    sh=sorted([len(l) for l in L.legs[1:]],reverse=True); return all(a<=b for a,b in zip(sh,CAPS))
L1s={}   # line shapes after the first step
def shape(j,mv):
    L=start(100,50,j); return single(Num,L,mv[1],1)[1] if mv[0]==1 else pair(Num,L,mv[1],mv[2],1,1)[1]
def seqs(st,P,count):
    if count: st['seqs'].append('.'.join('P' if x[0]==2 else str(x[1]) for x in P))
for j in range(K):
    for mv in moves(start(100,50,j),K): L1s[(j,)+mv]=shape(j,mv)
def job(a):
    j,first,second=a; t0=time.time(); r,T=z3.Ints('r T'); s=z3.SolverFor('QF_LIA'); s.set('timeout',TO)
    L0=start(r,T,j); s.add(r>=rmin,2*T<=r-j,r-j<=2*T+1); st=dict(sat=0,unsat=0,unknown=[],best=(0,None),full=[],seqs=[])
    def go(L,k,path,first):
        for mv in ([first] if first else [second] if len(path)==1 else moves(L,K)):
            count=len(path)>0 or second==moves(L1s[(j,)+first],K)[0]      # the first step is redone in every job, counted once
            kind,l1,l2=mv; d=len(path); g1,g2=z3.Ints('g1_%d g2_%d'%(d,d)); s.push()
            if kind==1: ok,M=single(O,L,l1,g1)
            else: ok,M=pair(O,L,l1,l2,g1,g2)
            if okcaps(M):
                s.add(ok)
                if first:
                    e=stays_open(O,L,kind,l1,l2,g1,g2)
                    if e is not False: s.add(z3.Not(e))
                M=name(s,M,str(d)); res=s.check(); P=path+[mv]
                if DUMP: open('%s/%d_%s.smt2'%(DUMP,j,'-'.join(''.join(map(str,x)).replace('None','') for x in P)),'w').write('; %s\n(set-logic QF_LIA)\n'%res+s.to_smt2())
                if res==z3.unsat: st['unsat']+=count
                else:
                    if res==z3.sat:
                        st['sat']+=count; seqs(st,P,count); w=s.model()[r].as_long()
                        if k+kind>st['best'][0]: st['best']=(k+kind,w,str(P))
                        if CAPS and sorted([len(l) for l in M.legs[1:]],reverse=True)==CAPS: st['full'].append((w,str(P)))
                    else: st['unknown'].append(str(P))
                    if k+kind<cap: go(M,k+kind,P,None)
            s.pop()
    go(L0,0,[],first); return a,st,time.time()-t0
if __name__=='__main__':
    jobs=[(j,mv,m2) for j in range(K) for mv in moves(start(100,50,j),K) for m2 in moves(L1s[(j,)+mv],K)]
    T=dict(sat=0,unsat=0,unknown=[],full=[]); best=(0,None); S={}; t0=time.time()
    with mp.Pool(4) as p:
        for a,st,t in p.imap_unordered(job,jobs):
            for k in T: T[k]+=st[k]
            best=max(best,st['best'],key=lambda x:x[0]); S.setdefault(a[0],[]).extend(st['seqs'])
            if t>20: print('slow',a,'%.0fs'%t)
    print('K',K,'every r >=',rmin,'cap',cap,'short legs',CAPS,'| orders with a chain',T['sat'],'closed',T['unsat'],'undecided',len(T['unknown']),'| most added',best,'| short legs completed',T['full'],'| %.0fs'%(time.time()-t0))
    if K==2:
        for j in S: print(' from','ZY'[j],':',' '.join(sorted(set(S[j]))))

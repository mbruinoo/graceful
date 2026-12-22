# fincheck.py CERT FINALS R alphabet : tails. z3: every word of 1, 3, 4, ..., R+2 letters, all leaf numbers, is finished from depth 0 by a last piece, or by a ring that leaves a tail already done.
# Tails of 2 letters are only counted as done where a last piece serves them.
import sys,itertools,z3
from multiprocessing import Pool
from build import load
from cert import conds,form,indep
def job(a):
    p,cs,secs=a;n=len(p);X=[z3.Int(f'k{i}') for i in range(n)];S=z3.Solver();S.set('timeout',secs*1000);S.add(*[x>=0 for x in X])
    for c,tail in cs:
        f=form(c,X)
        if tail:f=z3.And(f,z3.Or(*[form(q,X[n-2:]) for q in tail]))
        S.add(z3.Not(f))
    r=S.check()
    return p,(None if r==z3.unsat else '?' if r==z3.unknown else [S.model().eval(x,model_completion=True).as_long() for x in X])
def main():
    T,F=load(sys.argv[1],sys.argv[2].split(','));R=int(sys.argv[3]);al=list(map(int,sys.argv[4].split(',')))
    C={p:[conds(tuple(r[1][::2]),list(r[2])) for r in L] for p,L in T.items()}
    Fc={p:[conds(tuple(r[1][::2]),list(G)) for r in L for G in indep(r[2])] for p,L in F.items()}
    J=[]
    for n in range(1,R+3):
        for p in itertools.product(al,repeat=n):
            cs=[(c,None) for c in Fc.get(p,[])]
            for j in range(1,min(n,R+1)):
                if n-j==2:cs+=[(c,Fc.get(p[j:],[])) for c in C.get(p[:j],[]) if Fc.get(p[j:])]
                else:cs+=[(c,None) for c in C.get(p[:j],[])]
            J.append((p,cs,20))
    from collections import Counter
    ok=Counter();tot=Counter(len(p) for p,_,_ in J)
    with Pool(4) as P:
        for p,x in P.imap_unordered(job,J,8):
            if x is None:ok[len(p)]+=1
            else:print(' tail with a hole' if x!='?' else ' undecided',p,x)
    print('tails served for all leaf numbers, by number of letters:',{n:f'{ok[n]} of {tot[n]}' for n in sorted(tot)})
if __name__=='__main__':main()

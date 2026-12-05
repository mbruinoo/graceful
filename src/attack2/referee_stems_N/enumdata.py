# Enumerate all data satisfying (T)(B)(S)(K)(P) [and optionally (O)] for tiny J,A,q; build; direct-check.
import sys, itertools
from lib import *
def enumerate_data(J,A,q,tau,sigma_tot,useO=True):
    beta=A+q-tau; kJ=(A+q)*J-sigma_tot
    hub_top=(A%2==1)
    topN=tau*J; botN=beta*J
    res=[]
    def rec(i,stems,utop,ubot,uco,usame,lastc1):
        if i==J:
            if len(utop)!=topN or len(ubot)!=botN or len(usame)!=sigma_tot and False: pass
            if len(utop)!=topN or len(ubot)!=botN or len(uco)!=kJ or len(usame)!=sigma_tot: return
            # delta matching
            row=list(range(tau*J,tau*J+J)) if hub_top else list(range(beta*J+1,beta*J+J+1))
            ds=list(range(sigma_tot+1,sigma_tot+J+1))
            for perm in itertools.permutations(ds):
                if all(r-(s[0][-1])==d for r,s,d in zip(sorted(row),stems,perm)) or True:
                    pass
            # assign hub row values to stems by permutation, delta=row-cA, must be a perm of ds
            for perm in itertools.permutations(row):
                dl=[perm[j]-stems[j][0][-1] for j in range(J)]
                if sorted(dl)==ds:
                    res.append((J,A,q,tau,beta,[(s[0],s[1],dl[j]) for j,s in enumerate(stems)]))
            return
        # choose path coords
        def pathrec(k,path,utop,ubot,uco):
            if k>A:
                yield path,utop,ubot,uco; return
            top=(k%2==1)
            pool=range(0,topN) if top else range(1,botN+1)
            used=utop if top else ubot
            for c in pool:
                if c in used: continue
                prev=path[-1] if k>1 else 0
                cl=prev+c
                if cl in uco or cl>=kJ: continue
                if k==1 and c<=lastc1: continue
                if useO and k>=3 and not c>path[k-3]: continue
                if top: nu=utop|{c}; nb=ubot
                else: nu=utop; nb=ubot|{c}
                yield from pathrec(k+1,path+[c],nu,nb,uco|{cl})
        for path,ut,ub,uc in pathrec(1,[],utop,ubot,uco):
            cA=path[-1]
            # leaves: choose q leaves as sorted combos
            def leafrec(j,leaves,ut,ub,uc,us,lastkey):
                if j==q:
                    yield leaves,ut,ub,uc,us; return
                for same in (True,False):
                    leaf_top = hub_top if same else (not hub_top)
                    pool=range(0,topN) if leaf_top else range(1,botN+1)
                    for c in pool:
                        if (same,c)<=lastkey: continue
                        if c in (ut if leaf_top else ub): continue
                        if same:
                            L=abs(cA-c)
                            if L==0 or L in us or L>sigma_tot: continue
                            n_us=us|{L}; n_uc=uc
                        else:
                            cl=cA+c
                            if cl in uc or cl>=kJ: continue
                            if useO and not c>(path[A-2] if A>=2 else 0): continue
                            n_us=us; n_uc=uc|{cl}
                        yield from leafrec(j+1,leaves+[(same,c)],
                            ut|{c} if leaf_top else ut, ub if leaf_top else ub|{c}, n_uc, n_us,(same,c))
            for leaves,ut2,ub2,uc2,us2 in leafrec(0,[],ut,ub,uc,usame,(False,-1)):
                rec(i+1,stems+[(path,leaves)],ut2,ub2,uc2,us2,path[0])
    rec(0,[],frozenset(),frozenset(),frozenset(),frozenset(),-1)
    return res
if __name__=='__main__':
    useO=(sys.argv[1]=='O')
    maxM=int(sys.argv[2])
    grand=0
    for J in range(int(sys.argv[3]),int(sys.argv[4])+1):
      for A in range(1,5):
        for q in range(0,4):
          if J*(A+q)>int(sys.argv[5]): continue
          cnt=0;fails=0;nodata=0;negfail=0
          for tau in range(0,A+q+1):
            for sigma_tot in range(0,q*J+1):
              data=enumerate_data(J,A,q,tau,sigma_tot,useO)
              for (J_,A_,q_,tau_,beta_,stems) in data:
                stems=[(p,l,d) for p,l,d in stems]
                h=hyp_check(J,A,q,tau,beta_,stems)
                bad_h=[x for x in h if not (x=='O' and not useO)]
                if bad_h: print('ENUM/HYP MISMATCH',J,A,q,tau,h,stems); fails+=1; continue
                cnt+=1
                for M in range(q,q+maxM+1):
                    e,m=build(J,A,q,tau,beta_,stems,M)
                    r=direct_check(e,m,J,A,M)
                    if r:
                        if useO: fails+=1; print('COUNTEREXAMPLE',J,A,q,tau,M,r,stems)
                        else: negfail+=1
          print('J=%d A=%d q=%d: data sets %d, hypothesis-satisfying but direct failures %d%s'%(J,A,q,cnt,fails,'' if useO else ' (no-O: failing builds %d)'%negfail),flush=True)

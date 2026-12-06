import sys, itertools
sys.path.insert(0,'.')
from a3 import *
cores={d['J']:d for d in load('certs_A3.jsonl') if d['q']==2 and d['J']<=7}
# core alone
for J,d in cores.items():
    st=deal_core(d,[]); print('core alone J',J,check_paths(st,[2]*J,3))
def a3rows(J,sizes):
    vs,n,N=sizes_info(sizes); r=len(vs)
    rows=[]
    if J in (4,6):
        if not all(x%2==0 for x in n): return None
        for j in range(r-1): rows+=[window(N[j]//2,False)]*(vs[j]-vs[j+1])
    elif J==5:
        if sum(1 for x in n if x%2)!=1: return None
        for j in range(r-1):
            Nj=N[j]; w=window((Nj-1)//2,True) if Nj%2 else window(Nj//2,False)
            rows+=[w]*(vs[j]-vs[j+1])
    elif J==7:
        if not (n[0]%2==1 and all(x%2==0 for x in n[1:])): return None
        if r>1 and N[r-2]>5: return None
        for j in range(r-1): rows+=[rev(N[j])]*(vs[j]-vs[j+1])
    # final group: all hubs get v_r-2 extra copies of the full shift set
    full={4:window(2,False),5:window(2,True),6:window(3,False),7:[1,5,7,6,2,4,3]}[J]
    rows+=[full]*(vs[-1]-2)
    return rows
tot=ok=0; bad=[]; hypn=0
for J,hi in [(4,8),(5,7),(6,6),(7,6)]:
    for v in itertools.combinations_with_replacement(range(hi,1,-1),J):
        v=list(v); rows=a3rows(J,v)
        if rows is None: continue
        hypn+=1
        # base size 2: sizes v_r=min must be 2? base core has q=2 leaves; extras = v_i-2
        mn=min(v)
        # we need the lowest size to equal q=2 ; vectors with min>2 would need more base leaves => shift: treat v-(mn-2) by dealing rows for min too
        tot+=1
        try:
            st=deal_core(cores[J],rows)
        except ConstructionError as e:
            bad.append((J,v,str(e))); continue
        r=check_paths(st,v,3)
        if r: bad.append((J,v,r))
        else: ok+=1
print('A3: hypothesis-satisfying vectors',hypn,'(min size 2):',tot,'built+ok',ok,'bad',len(bad),bad[:5])

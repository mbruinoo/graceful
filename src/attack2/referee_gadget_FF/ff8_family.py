# Referee FF: is the top of each hook core exactly Theorem 20.8 Family 3 / 4 (typed from README)?
import json, collections
D='/home/user/graceful/src/attack2/explore/a3bool/'
def fam3(J):
    k=(J-1)//2; s=(J-3)//4; assert J==4*s+3 and k==2*s+1
    e={};lv=collections.defaultdict(list)
    for h in range(k+1,2*k+2): e[h]=4*k+3-h
    for h in range(2*k+2,3*k+2): e[h]=6*k+4-h
    for j in range(1,s+2): lv[k+j].append(k-j)                      # A
    lv[k+s+2].append(3*k+s+3)                                        # B
    for j in range(1,s): lv[k+s+2+j].append(s-j)                     # C
    lv[2*k+2]+= [k,4*k+2]                                            # D
    for j in range(1,s): lv[2*k+2+j].append(4*k+2-j)                 # E
    lv[2*k+s+2].append(3*k+s+2)                                      # F
    for j in range(1,s+1): lv[2*k+s+2+j].append(3*k+s+2-j)           # G
    return e,lv
def fam4(J):
    k=J//2; r=(k-1)//2; assert J==4*r+2 and r>=2
    e={};lv=collections.defaultdict(list)
    e[k-1]=2*k+2
    for i,h in enumerate(range(k+1,k+r)): e[h]=3*k+1-i
    for i,h in enumerate(range(k+r,2*k-1)): e[h]=3*k+1-r-i
    e[2*k]=2*k+1
    for i,h in enumerate(range(2*k+1,2*k+r)): e[h]=4*k-i
    e[2*k+r]=2*k+r+3
    for i,h in enumerate(range(2*k+r+1,3*k+1)): e[h]=4*k+1-r-i
    lv[k-1].append(k-2)
    for j in range(1,r): lv[k+j].append(k-2-j)
    lv[k+r].append(3*k+r)
    for j in range(1,r): lv[k+r+j].append(r-j)
    lv[2*k+1]+= [2*k-1,4*k-1]
    for j in range(1,r): lv[2*k+1+j].append(4*k-1-j)
    for j in range(1,r): lv[2*k+r+j].append(3*k+r-j)
    lv[3*k-1].append(k); lv[3*k].append(4*k)
    return e,lv
def top_of(core,J):
    e={};lv={};d={}
    for (u1,b2,h),leaves,dl in core:
        hp=h-(J-1); e[hp]=hp+dl-J; lv[hp]=sorted(c-(J-1) for t,c in leaves if t)
    return e,lv
for l in open(D+'certs_hook.jsonl'):
    r=json.loads(l); J=r['J']
    F=fam3(J) if J%4==3 else fam4(J)
    # sanity of my family tables
    e,lv=F
    # check tables are self-consistent: slots bijection and d, leaves, lengths
    H=sorted(e); okF=(sorted(e.values())==list(range(J+1,2*J+1)) and sorted(e[h]-h for h in e)==list(range(1,J+1)))
    cells=sorted(x for h in lv for x in lv[h]); okF&= cells==sorted(set(range(1,2*J+1))-set(H))
    okF&= sorted(abs(h-x) for h in lv for x in lv[h])==list(range(1,J+1))
    ce,cl=top_of(r['core'],J)
    same_e = ce==e; same_l = all(sorted(cl[h])==sorted(lv.get(h,[])) for h in cl) and set(cl)==set(e)
    print(J,'family tables self-consistent',okF,'| cert slots=family',same_e,'| cert top leaves=family',same_l)

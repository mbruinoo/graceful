# form.py FORMULAS OUT : every formula line of src/w3/forms/formulas.txt, for ALL N, in two parts.
#  (1) exact test for every N of the right parity from the smallest possible one to 420, tree compared with the core, y taken off from the definition;
#  (2) why that is enough: all slots are read as (r*N+c)/2 with r in 0,1,2.  The conditions are listed as comparisons between finitely many forms (r*N+c)/2, so each is settled for good
#      once N > max|c - c'| over forms with different r; the bound is printed.  See r_B.md section 6.
import sys,re; from lib import parse,code
from fractions import Fraction as Q
def form(e):
    if e=='N': return (2,0)
    if e=='N/2': return (1,0)
    m=re.fullmatch(r'N([+-]\d+)',e)
    if m: return (2,2*int(m[1]))
    m=re.fullmatch(r'\(N([+-]\d+)\)/2',e)
    if m: return (1,int(m[1]))
    return (0,2*int(e))
def at(f,N): z=f[0]*N+f[1]; return z//2 if z%2==0 else None
cur=None; res=[]; cs=set(); C=0
for l in open(sys.argv[1]):
    l=l.strip()
    if l[0]=='(' : cur=l; cs.add(l); continue
    m=re.match(r'k (even|odd): y (\S+) p (\S+) hub (\S+) \| (.*)',l); par=m[1]; y,p,h=map(form,(m[2],m[3],m[4])); E=[tuple(map(form,e.split('~'))) for e in m[5].split()]+[(p,y)]
    P,M=parse(cur); n0=len(P); want={}
    occ=[(0,0)]+[b for _,b in E]; assert len(occ)==n0-1 and len(set(occ))==n0-1,(cur,par)       # every node but the leaf a has a slot
    assert all(x[0]!=1 for x in [h]),cur; assert h[0]!=1
    # forms that matter: slots, bracket lengths, hub lengths of taken slots, h, N-h, |h-y|, 1, N
    F=set(occ)|{(2,0),(0,2)}
    for a,b in E+[(h,o) for o in occ]+[((2,0),h),(h,y)]: F|={(a[0]-b[0],a[1]-b[1]),(b[0]-a[0],b[1]-a[1])}
    F={f for f in F if f[0]>=0}; B=max(abs(a[1]-b[1]) for a in F for b in F if a[0]!=b[0]); C=max(C,B)
    first=None; k=1 if par=='odd' else 2
    while n0-2+k<=420:
        N=n0-2+k; g=lambda f:at(f,N); O=[g(o) for o in occ]; ok=None not in O and len(set(O))==len(O) and min(O)==0 and max(O)<=N
        if ok:
            e=[(g(a),g(b)) for a,b in E]; e+=[(g(h),s) for s in range(N+1) if s not in set(O)]; ok=sorted(abs(a-b) for a,b in e)==list(range(1,N+1))
        if ok:
            Y=g(y); z=lambda x:x-(x>Y); ok=sorted(abs(z(a)-z(b)) for a,b in e[:len(E)-1]+e[len(E):])==list(range(1,N))
        if ok:
            ch={}
            for a,b in e: ch.setdefault(a,[]).append(b)
            cnt=[0]
            def co(u): cnt[0]+=1; return '[]' if u==Y else '('+''.join(sorted(map(co,ch.get(u,[]))))+')'
            t=co(0); P2,M2=parse(cur.replace('{}','()'*k)); ok=cnt[0]==N+1 and t==code(P2,{M2['[']:'[]'})
        if ok and first is None: first=k
        if not ok: first=None
        k+=2
    res.append((cur,par,first))
bad=[r for r in res if r[2] is None or r[2]>60]
print('cores',len(cs),'formulas',len(res),'not right to N = 420:',len(bad),'latest start k =',max(r[2] for r in res if r[2]),'bound on N after which no comparison changes:',C)
open(sys.argv[2],'w').write(''.join('%s %s %s\n'%r for r in res))

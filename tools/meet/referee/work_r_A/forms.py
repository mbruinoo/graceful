# forms.py formulas.txt NMAX : every formula, every hub size k >= 1 with N <= NMAX, rebuilt from the slots, compared with the named tree, graceful and "y comes off alone" from the definition.
# Then the all-sizes step: C = largest constant; for N > 8C+16 lengths of different kind (c, N/2+c, N+c) cannot meet, so one correct N of that size per parity proves the rest.
# Prints the (core, k) that no formula covers and whose T has more than 16 nodes (to be done one by one), to stderr the summary.
import sys,re
from fractions import Fraction as Q
from lib import *
def val(e,N):
    e=e.replace(' ','')
    if e.startswith('('): a,b=e.split('/'); r=Q(N+(int(a[2:-1]) if len(a)>3 else 0),int(b))
    elif e.startswith('N/2'): r=Q(N,2)
    elif e[0]=='N': r=Q(N+(int(e[1:]) if len(e)>1 else 0))
    else: r=Q(int(e))
    return int(r) if r.denominator==1 else None
def con(e):
    m=re.findall(r'[+-]?\d+',e.replace('/2','')); return max([abs(int(x)) for x in m] or [0])
F={};core=None
for l in open(sys.argv[1]):
    if l[0]=='(': core=l.strip()
    elif l.strip(): q,b=l.strip().split(': ',1); F[core,q.split()[1]]=b
NM=int(sys.argv[2]); nf=0;worstC=0;first=[];big=0;bad=[];need=[];kinds=set()
def ok(core,b,k):
    n=len(core)//2+k-1; N=n-1
    m=re.match(r'y (\S+) p (\S+) hub (\S+) \| (.*)',b); y,p,h=(val(m[i],N) for i in(1,2,3)); E=[tuple(val(e,N) for e in z.split('~')) for z in m[4].split()]
    if None in (y,p,h) or any(None in e for e in E): return False
    E=E+[(p,y)]; used={0}|{x for e in E for x in e}|{h}
    if any(not 0<=x<=N for x in used): return False
    free=[s for s in range(N+1) if s not in used]
    if len(free)!=k: return False
    E=E+[(h,s) for s in free]
    if len(E)!=N or not graceful(E) or not comes_off(E,y): return False
    if N<80 or N>NM-4:                         # the tree is the named one
        A={}
        for a,b2 in E: A.setdefault(a,[]).append(b2);A.setdefault(b2,[]).append(a)
        cnt=[0]
        def code(u,q): cnt[0]+=1; return ('[' if u==y else '(')+''.join(sorted(code(x,u) for x in A[u] if x!=q))+(']' if u==y else ')')
        if code(0,-1)!=enc(parse(core.replace('{}','()'*k))) or cnt[0]!=n: return False
    return True
for (c,q),b in sorted(F.items()):
    nf+=1; C=max(con(e) for e in re.split(r'[ ~|]+',b) if e and e not in('y','p','hub')); worstC=max(worstC,C); lim=8*C+16; assert lim<NM-10
    good={}
    for k in range(1,NM-len(c)//2+3):
        if (k%2==0)==(q=='even'): good[k]=ok(c,b,k)
    st=max([k for k in good if not good[k]] or [0])+1; first.append(st); big+=sum(good.values())
    if st+len(c)//2>60: bad.append((c,q,st))
    for k in good:
        if not good[k] and len(c)//2+k-1>16: need.append(c.replace('{}','{}'+'()'*(k-1)))
print('formulas',nf,'cores',len({c for c,_ in F}),'largest constant',worstC,'so N >',8*worstC+16,'is enough; checked to N =',NM,'| good lines',big,'| latest start k',max(first),'| broken late',bad,'| left to do by search',len(need),file=sys.stderr)
print('\n'.join(need))

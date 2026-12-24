"""Compare three answers to "can the middle node of t(p,r) get the smallest number?":
 (1) the search in cahit_tpr2.cpp (its output on stdin), (2) Van Bussel 2004, Theorem 3 (a formula), (3) Cahit 2002 as printed.
   ./cahit_tpr2 51 | python3 cahit_tpr_compare.py"""
import sys,re
from math import ceil
def vb(p,r):                       # Van Bussel 2004 Thm 3: |A|>=|B|, branch size = leaves only, |E| = p+r+2
    A,B=max(p,r),min(p,r); E=A+B+2
    return any(A==(B+2-x)*(q-1)-x for q in range(2,E//2+1) for x in range(0,min(q-1,B)+1) if q%2==0 or x%2==0)
bad=0; T={}
for line in sys.stdin:
    n=int(re.match(r'n=(\d+)',line).group(1))
    no={tuple(map(int,m)) for m in re.findall(r't\((\d+),(\d+)\)',line.split('|')[0])}
    for r in range(1,(n-3)//2+1):
        p=n-3-r; T[p,r]=(p,r) not in no
        if T[p,r]!=vb(p,r): bad+=1; print('search vs Van Bussel differ',p,r)
N=max(p+r+3 for p,r in T)
print('trees',len(T),'n<=',N,'disagreements search / Van Bussel Thm 3:',bad)
get=lambda p,r:T.get((max(p,r),min(p,r)))
def rep(name,pred):                # pred(p,r) -> claimed True/False or None
    c=w=0; ex=[]
    for (p,r),v in sorted(T.items(),key=lambda t:(sum(t[0]),t[0])):
        for q in {(p,r),(r,p)}:
            k=pred(*q)
            if k is None: continue
            c+=1
            if k!=v: w+=1; ex.append((p+r+3,q,'claimed',k))
    print(name,'claims',c,'wrong',w,'first wrong',ex[:6])
rep('Lemma 1 (p)',lambda p,r:None if r!=1 else (p%12 not in(3,11) and p%2==1))
rep('Lemma 1 with n for p in "3,11 (mod 12)"',lambda p,r:None if r!=1 else ((p+4)%12 not in(3,11) and p%2==1))
rep('Thm 1',lambda p,r:True if p%2==0==r%2 else None)
rep('Thm 2',lambda p,r:False if p%2==1 and r%2==0 else None)
rep('Thm 3',lambda p,r:True if p%2==1==r%2 and (p+r)//2%2==1 else None)
def t4(p,r):
    n=p+r+3
    if not(p%2==1==r%2 and n%12==7): return None
    j=(n+1)//2
    return (min(p,r),max(p,r)) not in {(j-i-3,j+i-1) for i in range(2,(n-19)//6+1,2)}
rep('Thm 4 (n=7 mod 12, all but the listed trees)',t4)
# Thm 5 as printed lists trees t(n-2j-i-3, 2j+i+2) and t(n+2j-i-2, 2j+i+1), whose sizes do not add up to n-3 (p+r = n-1, n+4j-1): no
# tree on n nodes is named, so it cannot be tested. Its worked example, n = 51 (p. 5), can; checked with Van Bussel's formula:
ex=[(p,48-p) for p in range(26,47,2)]+[(45,3),(43,5),(41,7),(39,9),(37,11),(44,4),(42,6),(40,8),(38,10),(36,12),(25,23)]
und=[(35,13),(33,15),(31,17),(29,19),(27,21)]
print('example n=51: called rotatable, all right:',all(vb(*t) for t in ex),'; left open there, rotatable?',[vb(*t) for t in und])
print('n=51, all not rotatable:',[(48-r,r) for r in range(1,25) if not vb(48-r,r)])
# how the wrong cases of Theorem 2 are spread
w=[(p+r+3) for (p,r),v in T.items() if (p+r)%2 and v]
from collections import Counter
print('one odd, one even, rotatable: by n',sorted(Counter(w).items()))

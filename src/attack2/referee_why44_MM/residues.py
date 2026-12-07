#!/usr/bin/env python3 -B
"""Item 3: residue arithmetic of Section 0, and comparison with the exhaustive no-deal list."""
import sys
def fails_form(L): return L%45 in (5,14,35,44) and L%7!=1 and L%11 not in (3,5,8) and L%13 not in (4,9)
def exists_form(L): return (L%3 in (0,1)) or (L%5 in (1,2,3)) or L%7==1 or L%9==2 or (L%11 in (3,5,8)) or (L%13 in (4,9))
P=45045
assert all(fails_form(L)!=exists_form(L) for L in range(0,2*P)), 'forms disagree'
print('equivalence of the two forms for L in [0,%d): OK'%(2*P))
F=[L for L in range(P) if fails_form(L)]
print('failures per period',len(F),'(claimed 2112); 4*6*8*11 =',4*6*8*11)
print('density',len(F),'/',P,'=',len(F)/P,' vs 64/1365 =',64/1365, ' exact equal:',len(F)*1365==64*P)
assert all(fails_form(L)==fails_form(L+P) for L in range(P))
# minimal period
for q in range(1,P+1):
    if P%q==0 and all(fails_form(L)==fails_form(L+q) for L in range(P)): print('minimal period',q); break
print('first failures L>=3:',[L for L in range(3,200) if fails_form(L)])
# CRT claims
print('CRT:',[(r5,r9,[x for x in range(45) if x%9==r9 and x%5==r5]) for r9 in (5,8) for r5 in (0,4)])
print('L=5,14 mod 15 and not 2 mod 9 -> 5,8 mod 9:', sorted({x%9 for x in range(45) if x%15 in (5,14) and x%9!=2}))
print('complement of 0,1 mod 3 and 1,2,3 mod 5 :',sorted({x%15 for x in range(15) if not(x%3 in (0,1) or x%5 in (1,2,3))}))
# the 12 rows classes
rows={'A':(3,1),'B':(3,0),'C':(5,1),'D':(5,3),'E':(5,2),'F':(7,1),'G':(9,2),'H':(11,3),'I':(11,5),'J':(11,8),'K':(13,4),'M':(13,9)}
cov=lambda L: any(L%mod==r for mod,r in rows.values())
assert all(cov(L)==exists_form(L) for L in range(0,2*P))
print('union of twelve row classes == exists_form for all L in [0,2P): OK; fails == complement:',all(cov(L)!=fails_form(L) for L in range(0,2*P)))
if len(sys.argv)>1:
    nod=list(map(int,open(sys.argv[1]).read().split())); top=int(sys.argv[2])
    exp=[L for L in range(3,top+1) if fails_form(L)]
    print('exhaustive no-deal list == rule on 3..%d:'%top, nod==exp, nod)

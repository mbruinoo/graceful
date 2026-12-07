#!/usr/bin/env python3 -B
"""Item 4/2: match each of the 12 rows' (a,b,c) formulas to the 22 types (P,Q) of the document; check the 10 unmarked types only cover
residue classes already covered by rows A-M; print the moduli."""
import sys, re
from fractions import Fraction as Fr
src=open('analyse_cands.py').read()
seg=src[src.index('T=[((1,1'):src.index('tidx=')]
ns={'Fr':Fr}; exec(seg,ns); T=ns['T']; doc_classes=ns['doc_classes']
rowsrc=open('rows_mm.py').read()
# load row definitions without running the checks
head=rowsrc[:rowsrc.index('# side-test inequalities')]
head=head.replace('LMAX=int(sys.argv[1]); PMAX=int(sys.argv[2])','')
ns2={}; exec(head.replace('from check_window import faces, spiral_over',''),ns2)
R=ns2['R']
marked={'A':1,'B':0,'C':4,'D':3,'E':2,'F':5,'G':9,'H':13,'I':15,'J':12,'K':16,'M':17}
ok=True
rowmset={}
for name,(vmin,Lf,mf,af,bf,cf,ef,tab) in R.items():
    # for the row's variable v, the triple as a function of m
    idx=None
    pts=[(mf(v),(af(v),bf(v),cf(v))) for v in range(max(vmin,3),12)]
    for i,(P,Q) in enumerate(T):
        if all(tuple(P[k]*m+Q[k] for k in range(3))==tr for m,tr in pts): idx=i
    print('row',name,'-> type index',idx,'(document marks',marked[name],')'); ok&=(idx==marked[name])
print('row letters match the table marks:',ok)
# union of row classes in m (m=L+3) mod 90090
PER=90090
rowcls={'A':(3,1),'B':(3,0),'C':(5,1),'D':(5,3),'E':(5,2),'F':(7,1),'G':(9,2),'H':(11,3),'I':(11,5),'J':(11,8),'K':(13,4),'M':(13,9)}
covrows=[any((m-3)%mod==r for mod,r in rowcls.values()) for m in range(PER)]
for i,(D2,cl) in enumerate(doc_classes):
    sub=all(covrows[m] for r in cl for m in range(r,PER,D2))
    print('type',i,'moduli',D2,'classes',cl,'inside union of rows:',sub, '' if i in marked.values() else '(unmarked)')
print('distinct moduli:',sorted({d for d,c in doc_classes}))

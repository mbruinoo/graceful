# Own transcription of the REPORT.md tables. Block = (name, mark, src(a,b), tgt(c,d), mode, claimed_values(lo,hi) or None, parity)
# mode: 'rev' (D reversed), 'trans' (A translated), single D cell uses 'rev'.
def famA(p,q):
    k=(p-1)//2; n=p+q
    return [("A0","A",(1,k+1),(2*q,2*q+k),'trans',(p+1,2*p)),
            ("A1","D",(k+2,2*q),(1,2*q-k-1),'rev',(p+2-2*q,2*q-1)),
            ("A2","D",(2*q+1,2*q+k),(2*q-k,2*q-1),'rev',(2,p-1)),
            ("A3","A",(2*q+k+1,n),(2*q+k+1,n),'trans',(1,p-2*q))]
def famB(p,q):
    k=(p-1)//2; n=p+q; r=k-2*q+2
    return [("B0","A",(1,2*q-1),(p-2*q+3,p+1),'trans',(p+1,p+4*q-3)),
            ("B1","A",(2*q,k+1),(1,r),'trans',(p+4*q-1,2*p)),
            ("B2","D",(k+2,k+2),(r+1,r+1),'rev',(2*q-1,2*q-1)),
            ("B3","D",(k+3,k+2*q),(r+2,k+1),'rev',(2,4*q-4)),
            ("B4","A",(k+2*q+1,p+1),(k+2,p-2*q+2),'trans',(4*q-2,p-1)),
            ("B5","A",(p+2,n),(p+2,n),'trans',(1,2*q-3))]
def famC(p,q):
    h=p//2; n=p+q
    return [("C0","D",(1,2*q-1),(p-2*q+3,p+1),'rev',(p-4*q+4,p)),
            ("C1","A",(2*q,h+2*q-1),(1,h),'trans',(p+2,2*p)),
            ("C2","D",(h+2*q,h+2*q),(h+1,h+1),'rev',(2*q-1,2*q-1)),
            ("C3","D",(h+2*q+1,h+4*q-2),(h+2,h+2*q-1),'rev',(2,4*q-4)),
            ("C4","A",(h+4*q-1,p+1),(h+2*q,p-2*q+2),'trans',(4*q-2,p-4*q+2)),
            ("C5","A",(p+2,n),(p+2,n),'trans',(1,2*q-3))]
def famD(p,q):
    h=p//2; n=p+q
    return [("D0","A",(1,h),(2*q,h+2*q-1),'trans',(p+2,2*p)),
            ("D1","D",(h+1,4*q-3),(1,4*q-h-3),'rev',(p-4*q+4,4*q-4)),
            ("D2","D",(4*q-2,8*q-h-5),(h+2*q,6*q-3),'rev',(p-6*q+5,2*q-1)),
            ("D3","D",(8*q-h-4,6*q-4),(6*q-2,h+4*q-2),'rev',(2,p-4*q+2)),
            ("D4","D",(6*q-3,h+4*q-2),(4*q-h-2,2*q-1),'rev',(4*q-2,p)),
            ("D5","A",(h+4*q-1,n),(h+4*q-1,n),'trans',(1,p-6*q+3))]
def famE(p,q):
    h=p//2; n=p+q
    return [("E0","A",(1,4*q-3*h-3),(2*q,6*q-3*h-4),'trans',(5*p-8*q+8,2*p)),
            ("E1","D",(4*q-3*h-2,2*q-h-1),(6*q-3*h-3,4*q-h-2),'rev',(4*q-2-p,p)),
            ("E2","D",(2*q-h,4*q-p-3),(1,2*q-h-2),'rev',(2,4*q-4-p)),
            ("E3","A",(4*q-p-2,p),(6*q-2*p-3,2*q-1),'trans',(p+2,5*p-8*q+6)),
            ("E4","D",(p+1,4*q-h-2),(2*q-h-1,6*q-2*p-4),'rev',(3*p-6*q+5,2*q-1)),
            ("E5","A",(4*q-h-1,n),(4*q-h-1,n),'trans',(1,3*p-6*q+3))]
FAM={'A':(famA,lambda p,q:p%2==1 and 2*q-1<=p<=4*q-1),
     'B':(famB,lambda p,q:p%2==1 and p>=4*q-3),
     'C':(famC,lambda p,q:p%2==0 and p>=8*q-6),
     'D':(famD,lambda p,q:p%2==0 and 6*q-2<=p<=8*q-8),
     'E':(famE,lambda p,q:p%2==0 and 2*q<=p and 3*p<=8*q-8)}

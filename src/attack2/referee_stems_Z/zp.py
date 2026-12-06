# Referee Z: written from REPORT.md text only.
import sys
# rows: (ilo, ihi, d), each affine in v given as (a,b) -> a*v+b ; single hub: ilo==ihi
def A(a,b): return (a,b)
EVEN=[((0,1),(0,1),(0,-1)),
 ((0,2),(1,0),(0,1)),
 ((1,1),(2,-2),(0,3)),
 ((2,-1),(2,-1),(2,1)),
 ((2,0),(2,0),(0,3)),
 ((2,1),(2,1),(-2,1)),
 ((2,2),(3,-3),(0,3)),
 ((3,-2),(3,-2),(2,3)),
 ((3,-1),(3,-1),(-2,3)),
 ((3,0),(3,0),(0,1)),
 ((3,1),(3,1),(2,1)),
 ((3,2),(3,2),(-2,1)),
 ((3,3),(4,-1),(0,-1)),
 ((4,0),(4,0),(0,1)),
 ((4,1),(4,1),(-2,1)),
 ((4,2),(4,2),(2,-1)),
 ((4,3),(5,1),(0,-1)),
 ((5,2),(6,-1),(0,1)),
 ((6,0),(6,0),(-4,4)),
 ((6,1),(8,-4),(0,1))]
ODD=[((0,1),(0,1),(0,-1)),
 ((0,2),(1,0),(0,1)),
 ((1,1),(1,2),(2,-3)),
 ((1,3),(2,-1),(0,-1)),
 ((2,0),(2,0),(2,-1)),
 ((2,1),(2,1),(-2,1)),
 ((2,2),(2,2),(2,3)),
 ((2,3),(3,-1),(0,-3)),
 ((3,0),(3,2),(0,1)),
 ((3,3),(3,3),(2,3)),
 ((3,4),(4,-4),(0,1)),
 ((4,-3),(4,-3),(0,3)),
 ((4,-2),(4,-2),(-2,1)),
 ((4,-1),(4,1),(0,3)),
 ((4,2),(4,2),(0,4)),
 ((4,3),(5,-3),(0,5)),
 ((5,-2),(5,-2),(-2,-1)),
 ((5,-1),(5,-1),(-2,1)),
 ((5,0),(5,2),(0,3)),
 ((5,3),(5,3),(-2,1)),
 ((5,4),(6,1),(0,3)),
 ((6,2),(6,2),(-2,5)),
 ((6,3),(6,3),(-2,-5)),
 ((6,4),(8,0),(0,1))]
def ev(p,v): return p[0]*v+p[1]
def upper(k):
    if k%8==6: v=(k+2)//8; T=EVEN
    elif k%8==2: v=(k-2)//8; T=ODD
    else: return None
    rows=[]
    for lo,hi,d in T:
        for i in range(ev(lo,v),ev(hi,v)+1): rows.append((i,i+ev(d,v)))
    return rows
def P(k):
    """list of (hub, leaf)"""
    pr=[]
    for a in range(1,k-1):
        if a==k//2+3: continue
        pr.append((k+a,k-a))
    pr.append((2*k+1,1)); pr.append((2*k+1,k//2-3))
    pr.append((3*k//2+3, 7*k//2+1))
    for i,j in upper(k): pr.append((3*k+1-i,3*k+1+j))
    return pr
def checkP(k):
    pr=P(k); errs=[]
    hubs=sorted(h for h,l in pr)
    exp=sorted(list(range(k+1,2*k-1))+[2*k+1,2*k+1]+list(range(2*k+3,3*k+1)))
    if hubs!=exp: errs.append('hubs')
    leaves=sorted(l for h,l in pr)
    expl=sorted(list(range(1,k))+[3*k+1]+list(range(3*k+3,4*k+1)))
    if leaves!=expl: errs.append('leaves')
    L=sorted(abs(h-l) for h,l in pr)
    expL=[x for x in range(1,2*k+1) if x not in (3,2*k-1)]
    if L!=expL: errs.append('lengths')
    return errs
if __name__=="__main__":
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    bad=0;cnt=0
    for k in range(lo,hi+1):
        if k%8 not in (2,6) : continue
        if k%8==6 and k<38: continue
        if k%8==2 and k<58: continue
        cnt+=1
        e=checkP(k)
        if e: bad+=1; print(k,e)
    print("checked",cnt,"bad",bad)

# Coordinator's own implementation of the q=2, A=4, odd-J core from the report text; own tree check.
import sys; sys.path.insert(0,'../allJ'); sys.path.insert(0,'../stems3')
from coord_core import ok
def F1(J):   # Family 1 first-leaf map of README Thm 20.8 (J = 4s+1), written from the README table
    s=(J-1)//4; k=2*s; f={}
    for j in range(1,s+1): f[k+j]=k+1-j
    f[k+s+1]=4*k+2-s
    for j in range(1,s+1): f[k+s+1+j]=s+1-j
    f[2*k+2]=3*k+2
    for j in range(1,s+1): f[2*k+2+j]=4*k+3-j
    for j in range(1,s): f[2*k+2+s+j]=3*k+2+s-j
    return {h:[x] for h,x in f.items()}
def R(J):    # reverse-hooked pairing from the report table (J = 4s'+3)
    k=(J-1)//2; s=(k-1)//2; f={}
    for h in range(k+1,k+s+2): f[h]=[2*k+1-h]
    f[k+s+2]=[3*k+s+3]
    for h in range(k+s+3,2*k+1): f[h]=[2*k+2-h]
    f[2*k+1]=[1,3*k+2]
    for h in range(2*k+3,2*k+s+3): f[h]=[6*k+5-h]
    for h in range(2*k+s+3,3*k+2): f[h]=[6*k+4-h]
    return f
def core(J):
    k=(J-1)//2; ev=F1(J) if J%4==1 else R(J); C=[]
    for j in range(J):
        path=[J-1-j,2*j+1,2*J-1-j,J+1+2*j]
        if J%4==1: ts=[2*j if j<=k else 2*j-J]
        else: ts=[2*j+1] if j<k else [] if j==k else [0,2] if j==k+1 else [2*(j-k)]
        lv=[[True,2*J+1+2*t] for t in ts]+[[True,2*x] for x in ev.get(k+1+j,[])]
        assert len(lv)==2,(J,j,lv)
        C.append([path,lv,3*J-j])
    return {"J":J,"A":4,"q":2,"core":C}
bad=[];n=0
for J in range(5,int(sys.argv[1])+1,2):
    C=core(J)
    for M in (2,3,4,7,11):
        n+=1
        if not ok(C,M): bad.append((J,M))
print("checked",n,"bad",bad[:5])

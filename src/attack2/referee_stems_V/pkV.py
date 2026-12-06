# Referee V: own implementation from REPORT.md text
from collections import Counter
def R(a,b,s=1): return list(range(a,b+1,s))
def lower(k):
    p=(3*k+5)//2
    return [(R(k+1,(3*k+3)//2),2*k),(R((3*k+7)//2,2*k-1),2*k+1),([2*k+1],2*k+2),([p],5*k+1)]
def upper_blocks(k):
    """list of (I, d)"""
    B=[]
    if k%4==3:
        t=(k-3)//4; r=t%4
        top,last,S=None,None,None
        if r==2: top,last=4*t-6,4*t-3; S=(t-6)//4
        if r==0: top,last=4*t-8,4*t-7; S=(t-8)//4
        if r==1: top,last=4*t-11,4*t-9; S=(t-9)//4
        if r==3: top,last=4*t-15,4*t-13; S=(t-11)//4
        assert (t-{2:6,0:8,1:9,3:11}[r])%4==0 and S>=0
        assert last==2*t+9+8*S
        holes=[2*t+9+8*s for s in range(S)]
        Hs=[2*t+17+8*s for s in range(S)]
        B+=[(R(1,2*t-4),1),(R(2*t-3,2*t+1),3),([2*t+9],-11),([4*t-5],-(4*t-5)),
            ([i for i in R(2*t+2,top) if i not in holes],4),(Hs,-12)]
        if r==2: B+=[([4*t-4,4*t-2],4),([4*t-1],0),([4*t+1],-8),([4*t+3],-2)]
        if r==0: B+=[([4*t-6,4*t-4,4*t-2],4),([4*t-3,4*t-1],0),([4*t+1],-12),([4*t+3],-2)]
        if r==1: B+=[([4*t-10],12),(R(4*t-8,4*t-6)+[4*t-4,4*t-2],2),([4*t-3],-10),([4*t-1,4*t+1,4*t+3],-2)]
        if r==3: B+=[([4*t-14],16),(R(4*t-12,4*t-8)+[4*t-6,4*t-4,4*t-2],2),([4*t-7],-10),([4*t-3,4*t-1,4*t+1,4*t+3],-2)]
        return B
    m=(k-1)//2
    if k%16==13: last,top,S=k-6,k-9,(k-29)//16  # 8S=(k-29)/2
    else: last,top,S=k-10,k-11,(k-37)//16
    # report: H hubs m+9+8s, s=0..S, last hub=last
    Hs=[m+9+8*s for s in range(S+1)]
    assert Hs[-1]==last,(k,Hs[-1],last)
    B+=[(R(1,m-5),1),(R(m-4,m+1),3),([k-8],-(k-8)),(Hs,-12),([i for i in R(m+2,top) if i not in Hs],4)]
    if k%16==13: B+=[([k-7,k-5],4),([k-4],0),([k-2],-8),([k],-2)]
    else: B+=[([k-9,k-7,k-5],4),([k-6,k-4],0),([k-2],-12),([k],-2)]
    return B
def pairs(k):
    P=[]
    for hs,c in lower(k):
        for h in hs: P.append((h,c-h))
    for I,d in upper_blocks(k):
        for i in I: P.append((3*k+1-i,3*k+1+i+d))
    return P
def need(k):
    hubs=R(k+1,2*k-1)+[2*k+1,2*k+1,2*k+3]+R(2*k+5,3*k)
    leaves=R(1,k-1)+[3*k+1]+R(3*k+3,4*k)
    lens=[x for x in R(1,2*k) if x not in (1,2*k-1)]
    return hubs,leaves,lens
def check(k,P):
    hubs,leaves,lens=need(k)
    if sorted(h for h,f in P)!=sorted(hubs): return 'hubs'
    if sorted(f for h,f in P)!=sorted(leaves): return 'leaves'
    if sorted(abs(h-f) for h,f in P)!=sorted(lens): return 'lens'
    return 'ok'
def inclass(k):
    if k%4==3: return k==27 or k>=35
    return (k%16==13 and k>=29) or (k%16==5 and k>=37)
if __name__=='__main__':
    import sys
    N=int(sys.argv[1]); bad=[]; cnt=0
    for k in range(5,N+1):
        if not inclass(k): continue
        try:
            r=check(k,pairs(k))
        except AssertionError as e: r='assert'+str(e)
        cnt+=1
        if r!='ok': bad.append((k,r))
    print(cnt,'checked; bad:',bad[:30],len(bad))

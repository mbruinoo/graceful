# hang.py : the block by hand.  block(a,b,t) for t = 0 or 1: a legs of 2 and b legs of 3 on q; q on slot 0, slots 1..t taken, slots t+1..t+M, lengths 1..M, M = 2a+3b.
# hang(H,line,q,a,b): puts the block into the throat of a line of H (v on 0) and returns the bigger tree with its line.
def block(a,b,t):
    M=2*a+3*b; odd=b%2; s=M+2*t+1-odd; h=s//2                 # nest i + j = s, the even one next to q
    leg={}                                                     # length inside the pair -> leg
    for i in range(t+1,h+1): x=i if i%2==0 else s-i; leg[s-2*i]=(x,s-x)
    extra=[]; low=t+1
    if odd and t==0:                                           # new top slot s
        if s<5: return None
        del leg[s-4]; extra=[(s,s-2,2)]; low=3
    if odd and t==1:                                           # new top slot s-1
        if s<25: return None
        for i in (2,3,4): del leg[s-2*i]
        extra=[(2,s-1),(3,s-3),(s-4,4)]; low=5
        if h%2==0:
            for d in (1,3,5): del leg[d]
            extra+=[(h,h-1),(h+2,h-2,h+3),(s-2,h+1)]
        else:
            for d in (1,3,7): del leg[d]
            extra+=[(h-1,h),(h+1,h-3,h+4),(s-2,h+2)]
    lo=max(low,t+1) if not(odd and t==1) else 9
    D=[d for d in range(lo,(s-1)//5+1) if d%4==s%4][:b//2]      # swaps: three pairs become two legs of 3
    if len(D)<b//2: return None
    for d in D:
        for k in (s-2*d,d,3*d): del leg[k]
        extra+=[(s-d,d,(s+d)//2),((s+3*d)//2,(s-3*d)//2,(s-d)//2)]
    return list(leg.values())+extra
def hang(edges,slot,q,B,t):                                   # slot: node -> slot, throat between lo-1 and lo
    M=sum(map(len,B)); n=len(slot); lo=min((max(slot[u],slot[w]) for u,w in edges),default=1)
    assert all(min(slot[u],slot[w])<lo<=max(slot[u],slot[w]) for u,w in edges)
    left=slot[q]<lo; assert (lo-1-slot[q] if left else slot[q]-lo)==t
    new={u:(x if x<lo else x+M) for u,x in slot.items()}; E=list(edges); k=n
    for l in B:
        p=q
        for x in l: new[k]=new[q]+x if left else new[q]-x; E.append((p,k)); p=k; k+=1
    return E,new

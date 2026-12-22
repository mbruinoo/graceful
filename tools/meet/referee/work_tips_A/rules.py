# rules.py : the rules of sections 1-3 written again from the prose (and, for an odd number of legs of 3, from the change displayed in tips_A.md).
# A filling is a set of tuples: slots of a leg counted from q.  set.remove raises KeyError if two changes ever want the same leg.
def nest(K,t):
    s=2*K+2*t+1; return {(i,s-i) if i%2==0 else (s-i,i) for i in range(t+1,t+K+1)}
def swap(legs,s,d):
    h=lambda x:x//2
    for o in ((s-d,d),(h(s-d),h(s+d)),(h(s+3*d),h(s-3*d))): legs.remove(o)
    legs|={(s-d,d,h(s+d)),(h(s+3*d),h(s-3*d),h(s-d))}
def ds(s,low): return [d for d in range(low,s//5+1) if d%2 and (d-s)%4==0 and 5*d<s]
def mixed(a,b,t,pick=None):                               # t = 0, 1; None when the rule does not reach (a,b)
    M=2*a+3*b
    if b%2==0: s=M+2*t+1; low=t+1
    elif t==0: s=M; low=3
    else: s=M+2; low=9
    if b%2 and s<(5 if t==0 else 25): return None
    D=ds(s,low)
    if len(D)<b//2: return None
    legs=nest(M//2,t)
    if b%2 and t==0: legs.remove((2,s-2)); legs.add((s,s-2,2))
    if b%2 and t==1:
        h=(s-1)//2
        for o in ((2,s-2),(s-3,3),(4,s-4)): legs.remove(o)
        legs|={(2,s-1),(3,s-3),(s-4,4)}
        if h%2==0: out=((h,h+1),(h+2,h-1),(h-2,h+3)); inn={(h,h-1),(h+2,h-2,h+3),(s-2,h+1)}
        else: out=((h+1,h),(h-1,h+2),(h-3,h+4)); inn={(h-1,h),(h+1,h-3,h+4),(s-2,h+2)}
        for o in out: legs.remove(o)
        legs|=inn
    for d in (pick(D,b//2) if pick else D[:b//2]): swap(legs,s,d)
    return legs
def ring(t):
    z=[2*t+1]
    for i in range(1,t+1): z+=[2*t+1-i,2*t+1+i]
    return tuple(z)

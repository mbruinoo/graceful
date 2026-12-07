import sys
def check(legs, m, leaves_top_extra=0):
    # legs: list of label lists from centre 0; leaves are legs of length 1
    N=sum(len(l) for l in legs)
    want=set(range(m+1,m+N+1))
    labs=[x for l in legs for x in l]; lens=[]
    for l in legs:
        prev=0; pl=None
        for x in l:
            d=abs(x-prev)
            if pl is not None and not d<pl: return "not decreasing"
            pl=d; lens.append(d); prev=x
    if sorted(labs)!=sorted(want): return "labels"
    if sorted(lens)!=sorted(want): return "lengths"
    return None
def build(skel,b,m,extra):
    h=(b-1)//2
    tau=lambda u: h-((u+2*h)%b)
    legs=[]
    for u in range(-h,h+1):
        leg=[];v=u
        for P in skel:
            leg.append(P+v); v=tau(v)
        legs.append(leg)
    used={x for l in legs for x in l}
    top=max(used)
    free=[x for x in range(m+1,top+1) if x not in used]
    nl=len(free)
    legs+= [[x] for x in free]
    legs+= [[top+1+i] for i in range(extra)]
    return legs,nl
bad=0;cnt=0
for m in range(0,11):
    for b in range(1,2*m+2,2):
        h=(b-1)//2; c=m+1+h
        assert c>=b
        tauv=[h-((u+2*h)%b) for u in range(-h,h+1)]
        assert sorted(tauv)==list(range(-h,h+1))
        assert sorted(u-t for u,t in zip(range(-h,h+1),tauv))==list(range(-h,h+1))
        for name,sk in (("BP3",(3*c,c,2*c)),("BP4",(3*c+b,c,2*c+b,c+b))):
            for extra in (0,2):
                legs,nl=build(sk,b,m,extra)
                r=check(legs,m); cnt+=1
                if r or nl!=2*m+1-b: bad+=1;print("BAD",name,m,b,r,nl)
print(cnt,"blocks",bad,"bad")

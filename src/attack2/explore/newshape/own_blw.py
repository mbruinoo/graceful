# Coordinator's check: the Bahls-Lake-Wertheim (2010) labelling for an odd number l of legs of lengths m+1 (first l1 legs)
# and m (the rest), centre 0, is a valid deal in the notebook's sense (labels 1..n once, lengths 1..n once, lengths
# strictly decreasing outward along every leg). Formulas (ii)-(v) of their Section 2, typed from the paper.
def blw(l,l1,m):
    n=l*m+l1; legs=[]
    for i in range(1,l+1):
        leg=[]
        for j in range(1,(m+1 if i<=l1 else m)+1):
            if i%2==1 and j%2==1: v=n-(i-1)//2-(j-1)*l//2
            elif i%2==0 and j%2==0: v=n-(l-1)//2-i//2-(j-2)*l//2
            elif i%2==0 and j%2==1: v=i//2+(j-1)*l//2
            else: v=(l-1)//2+(i+1)//2+(j-2)*l//2
            leg.append(v)
        legs.append(leg)
    return n,legs
def valid(n,legs):
    labs=sorted(x for g in legs for x in g)
    if labs!=list(range(1,n+1)): return False
    lens=[]
    for g in legs:
        d=[g[0]]+[abs(g[i]-g[i-1]) for i in range(1,len(g))]
        if any(d[i]<=d[i+1] for i in range(len(d)-1)): return False
        lens+=d
    return sorted(lens)==list(range(1,n+1))
bad=[];cnt=0
for l in range(3,26,2):
    for m in range(1,26):
        for l1 in range(0,l+1):
            cnt+=1
            n,legs=blw(l,l1,m)
            if not valid(n,legs): bad.append((l,l1,m))
print("cases",cnt,"not a valid deal:",len(bad),bad[:12])

# Lead for missing statement B: a free set Z (free as numbers AND as lengths) split into pairs y+y' = a_j, one per cherry on a_j.
# Then each cherry a_j with leaves y, y' uses lengths y', y: no halves, no star. Needs sum(a_j) = sum(Z). Random walk with kicks.
import random,sys,time
def trial(q,seed,cap=20):
    R=random.Random(seed); M=8*q; low=M//2; Z=R.sample(range(1,low),2*q) if 2*q<low else None
    free=[x for x in range(2,M) if x not in set(Z)]; tot=sum(Z)
    # cherries' numbers: distinct, outside Z, law of a sum of two random elements, then nudged to the right total
    A=set(); fs=set(free)
    while len(A)<q:
        s=R.choice(Z)+R.choice(Z)
        if s in fs: A.add(s)
    A=list(A)
    while sum(A)!=tot:
        i=R.randrange(q); d=tot-sum(A); st=max(1,min(abs(d),q)); c=A[i]+(1 if d>0 else -1)*R.randint(1,st)
        if c in fs and c not in A: A[i]=c
    own={y:-1 for y in Z}; fr=set(Z); un=list(range(q)); p={}; t0=time.time(); steps=0
    while un:
        steps+=1
        if steps%1000==0 and time.time()-t0>cap: return None
        # move: an unserved cherry takes a FREE y; its partner a-y may be kicked out of one other cherry (count unserved never rises)
        n=R.randrange(len(un)); i=un[n]; f=[y for y in fr if (A[i]-y) in own and A[i]-y!=y]
        if not f:
            y=R.choice(Z); y2=A[i]-y       # rare: no free y fits; kick up to two
            if y2==y or y2 not in own: continue
        else:
            g=[y for y in f if A[i]-y in fr]; y=R.choice(g or f); y2=A[i]-y
        un[n]=un[-1]; un.pop()
        for j in {own[y],own[y2]}-{-1}:
            for z in p.pop(j): own[z]=-1; fr.add(z)
            un.append(j)
        p[i]=(y,y2); own[y]=own[y2]=i; fr-={y,y2}
    # check from the definition: numbers and lengths used are both exactly Z
    assert sorted(z for v in p.values() for z in v)==sorted(Z)==sorted(abs(A[i]-z) for i,v in p.items() for z in v)
    return steps
if __name__=='__main__':
    for q in (30,100,300,1000):
        r=[trial(q,s,6) for s in range(3)]; print(q,'cherries, steps to an exact split:',r,flush=True)

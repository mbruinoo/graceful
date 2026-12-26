# all pairs (spine node, place t <= (R-1)/2) of random words outside Theorem U: allpairs.py n words seed ; five kinds of words
import random,sys
n,k,seed=map(int,sys.argv[1:4]); random.seed(seed)
def surplus(w):
    b=99
    for e in (0,1):
        cur=mx=0
        for i in range(1,len(w)-1):
            if w[i]=='0': cur=max(0,cur+(1 if i%2==e else -1)); mx=max(mx,cur)
        b=min(b,mx)
    return b
done=0
while done<k:
    kind=done%5; f=lambda: [random.random(),random.choice((0,1)),random.random()*0.1,random.choice((0.02,0.98)),random.random()][kind]
    cut=sorted(random.random() for _ in range(random.randint(0,2)))+[2]; p=[(f(),f()) for _ in cut]; w="";m=0
    while m<n:
        s=next(i for i,c in enumerate(cut) if m<c*n); bare=random.random()<p[s][len(w)%2]
        if n-m==1: bare=True
        if bare and w.endswith("00"):
            if n-m==1: break
            bare=False
        w+="0" if bare else "1"; m+=1 if bare else 2
    if m!=n or surplus(w)<2: continue
    done+=1; S=[0,0]
    for i,c in enumerate(w): S[i&1]+=1; S[1-(i&1)]+=c=='1'
    for v in range(1,len(w)-1):
        for t in range((S[v&1]-1)//2+1): print(v,t,w)

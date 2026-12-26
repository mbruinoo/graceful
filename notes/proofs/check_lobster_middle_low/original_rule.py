# Test only.  usage: original_rule.py SEED C NODES [SECONDS] ; readings without room go to stdout as 'word p q', the counts to stderr
# the ORIGINAL rule of lobster_middle_low.md (19 nodes after the window): does a word meet "(S1), good letter, no room", and does (S1) ever lead to a heavy window?
import random,collections,sys
def nd(l,sp,sd): return (1+(l==2)) if sp==sd else int(l>0)
def legal(w): return not any(r in w for r in("000","111111","202020","020202"))
def pre(w):
    a=[0];b=[0]
    for i,c in enumerate(w): a.append(a[-1]+nd(int(c),i&1,0)); b.append(b[-1]+nd(int(c),i&1,1))
    return a,b
def gen(n,g):
    s="";T=0;cut1=g.randrange(n);cut2=g.randrange(cut1,n);no=[g.choice([0,3,8,20,50]) for _ in range(3)]; mid=g.randrange(4)
    while T<n:
        z=0 if T<cut1 else 1 if T<cut2 else 2; sd=len(s)&1
        k=(0 if z==0 else 1 if z==2 else mid)
        c={0:"10",1:"01",2:"20",3:"02"}[k][sd]
        if g.randrange(100)<no[z]: c=g.choice("012")
        for _ in range(3):
            if legal((s+c)[-6:]): break
            c=str((int(c)+1)%3)
        s+=c;T+=int(c)+1
    return s[:len(s)-len(s)%2]
def reading(w,p,q):
    a,b=pre(w);L=len(w);A,B=a[L],b[L]
    def win(i):
        for j in range(i+1,L+1):
            if a[j]-a[i]>p: return j
        return -1
    i=1;us=0
    while i<L and B-b[i]>=q+1 and win(i)>0 and A+B-a[win(i)]-b[win(i)]>=19: us=i;i+=1
    if us+1<L and B-b[us+1]>=q+1: return 'S2',None
    for i in range(us,us-7,-1):
        j=win(i)
        if b[j]-b[i]>q: return 'S1 heavy',None
        for c in(j-1,j-2):
            if a[c]-a[i]==p and b[c]-b[i]<=q-1:
                x=int(w[0]); ax,bx=nd(x,0,0),nd(x,0,1); ya,yb=A-a[c],B-b[c]
                room=p>=yb+bx+1 and b[c]-b[i]>=ya+ax+1 and b[i]-b[1]>=ya+ax
                return ('S1 room' if room else 'S1 NO ROOM'),(us+1,i+1,p,b[c]-b[i],ya,yb,b[i]-b[1])
    return '??',None
if __name__=="__main__":
    g=random.Random(int(sys.argv[1]));C=int(sys.argv[2]);cnt=collections.Counter();best=None;import time;t0=time.time()
    S=float(sys.argv[4]) if len(sys.argv)>4 else 40
    while time.time()-t0<S:
        w=gen(int(sys.argv[3])+g.randrange(40),g)
        if not legal(w): continue
        a,b=pre(w);A,B=a[-1],b[-1]
        if min(A,B)<2*C+1: continue
        aa,bb=pre(w[::-1])
        for _ in range(25):
            p=g.randrange(C,A-C);q=g.randrange(C,B-C)
            if g.random()<.5: p=g.choice((C,A-1-C))
            if g.random()<.5: q=g.choice((C,B-1-C))
            if p+q<(A+B)/2-1: continue
            j=next(i for i in range(len(a)) if a[i]>p); k=next(i for i in range(len(aa)) if aa[i]>q)
            if b[j]<=q or bb[k]<=p: continue
            r,x=reading(w,p,q);cnt[r]+=1
            if r=='S1 NO ROOM':
                print(w,p,q); r2,_=reading(w[::-1],q,p); cnt['  then backwards '+r2]+=1
                if best is None or len(w)<len(best[0]): best=(w,A+B,p,q,x)
    print(dict(cnt),'shortest word:',best,file=sys.stderr)

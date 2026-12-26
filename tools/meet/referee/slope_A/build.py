# Referee A: carry out the induction of section 5 (sizes of SLOPE.md) and test the finished labelling from the definition.
# From 85 nodes on every cut is the one recipe.follow() names; pieces below 85 nodes are searched (serve.cpp).
# usage: build.py SERVE N1 N2 COUNT SEED
import sys,random,subprocess
import recipe as R
def main():
    srv=subprocess.Popen([sys.argv[1]],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); n1,n2,cnt,sd=map(int,sys.argv[2:6]); rng=random.Random(sd); cache={}
    def ask(k,w,a,b):
        key=(k,tuple(w),a,b)
        if key not in cache:
            srv.stdin.write('%s %s %d %d\n'%(k,''.join(map(str,w)),a,b)); srv.stdin.flush(); r=srv.stdout.readline().split()
            if r[0]=='none': raise R.Bad('no labelling found %s %s %d %d'%(k,''.join(map(str,w)),a,b))
            r=list(map(int,r)); cache[key]=(r[0],r[1::2],[None if v<0 else v for v in r[2::2]])
        return cache[key]
    def join(w,i,X,Y):  # y raised by the nodes of x on the same side
        sx=R.sz(w[:i]); pl=X[0]+[v+sx[(i+j)&1] for j,v in enumerate(Y[0])]; lf=X[1]+[None if v is None else v+sx[1-((i+j)&1)] for j,v in enumerate(Y[1])]; return pl,lf
    def solve(w,p,q):
        n=len(w)+sum(w)
        if n<R.HAND: _,a,b=ask('D',w,p,q); return a,b
        if p not in (0,1) or q<R.mu(n)-1:
            R.need('C' in R.kinds(w) or 'E' in R.kinds(w),'kind')
        ch,(i,d)=R.follow(w,p,q); x,y,P,Q,Gx=R.data(w,i)
        if ch=='1':
            a,b=solve(y[::-1],q-Gx,d); Y=(a[::-1],b[::-1])
        else:
            dd,a,b=ask('T',y,d[0],q-Gx); d=dd; Y=(a,b)
        return join(w,i,solve(x,p,P-1-d),Y)
    def test(w,p,q,l):
        pl,lf=l; s=R.sz(w); sides=[[],[]]; sums=[]
        for i,c in enumerate(w):
            sides[i&1].append(pl[i])
            if (lf[i] is not None)!=(c==1): return False
            if c: sides[1-(i&1)].append(lf[i]); sums.append(pl[i]+lf[i])
            if i: sums.append(pl[i]+pl[i-1])
        n=sum(s); return sorted(sides[0])==list(range(s[0])) and sorted(sides[1])==list(range(s[1])) and sorted(sums)==list(range(n-1)) and pl[0]==p and pl[-1]==q
    ok=bad=0; ws=[]; res=0
    for w in R.words(n1,n2,cnt*2,rng):   # reservoir over structured and random words
        if not R.no3(w): continue
        res+=1
        if len(ws)<cnt: ws.append(w)
        else:
            j=rng.randrange(res)
            if j<cnt: ws[j]=w
    jobs=[]
    for w in ws:
        D=list(R.demands(w)); jobs+=[(w,p,q) for p,q in rng.sample(D,min(3,len(D)))]
    if len(sys.argv)>6:   # only demands of the rare branches: all of them among the structured words
        jobs=[]; per={}
        for w in R.words(n1,n2,0,rng):
            if w.count(0)>6: continue
            for p,q in R.demands(w):
                old=dict(R.stat); R.follow(w,p,q); b=[k for k in R.stat if R.stat[k]!=old.get(k,0)][0]
                if b not in('2:k','2:k-1','1:main c=0','1:main c=1') and per.get(b,0)<cnt: per[b]=per.get(b,0)+1; jobs.append((w,p,q))
        R.stat.clear()
    for w,p,q in jobs:
        for _ in (0,):
            try:
                good=test(w,p,q,solve(w,p,q))
            except R.Bad as e: good=False; print('FAIL',''.join(map(str,w)),p,q,e)
            ok+=good; bad+=not good
    print('sizes',n1,n2,'built and tested',ok,'wrong or not built',bad,R.stat)
main()

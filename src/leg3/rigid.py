# two pieces (leaf = 1, leg of 2 = 2) on nodes at slots x1 != x2: is there a common swap, and one keeping some gap g <= min(x1,x2)?   python3 rigid.py X
import sys; X=int(sys.argv[1])
def sols(k1,x1,k2,x2):
    top=max(x1,x2); out=[]
    def rec(i,S,L,B):
        if i==k1+k2:
            if set(S)==set(L): out.append((S,B))
            return
        at=x1 if i==0 else x2 if i==k1 else S[-1]
        for s in range(1,top):
            l=abs(s-at)
            if s in S or s in (x1,x2) or l in L or not l: continue
            rec(i+1,S+(s,),L+(l,),B+((min(s,at),max(s,at)),))
    rec(0,(),(),()); return out
for k1,k2 in ((1,1),(1,2),(2,1),(2,2)):
    n=a=b=0; miss=[]
    for x1 in range(X-7,X+1):
        for x2 in range(X//2,x1):
            n+=1; R=sols(k1,x1,k2,x2); a+=bool(R)
            k=any(all((lo<g<=hi)==(hi-lo>=g) for lo,hi in B) for S,B in R for g in range(min(S)+1,x2+1)); b+=k
    print('higher node: %d, lower node: %d | pairs of slots %d, some swap %d, some swap keeping a gap below both %d'%(k1,k2,n,a,b))

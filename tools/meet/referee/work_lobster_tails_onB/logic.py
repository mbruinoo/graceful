# Referee on reader B, lobster tails: sides, "excluded", Lemma 1, turning, the counts of pairs, the cuts and their lengthening.
# Written from the text of sections 1-3 and 5 only; shares no code with the other programs.   python3 logic.py
import itertools, re, sys
from functools import lru_cache
ENDS=[''.join(x) for k in range(4) for x in itertools.product('012',repeat=k)]
size=lambda w: sum(int(c)+1 for c in w)
ALT=re.compile(r'(?:20)+2?|(?:02)+0?|2|0')
def sides(w):
    s=[0,0]
    for i,c in enumerate(w):
        s[i&1]+=1+(c=='2'); s[1-(i&1)]+=c!='0'
    return s
@lru_cache(None)
def words(n):
    out=set()
    for a in ENDS:
        for e in ENDS:
            m=n-size(a)-size(e)
            for u in ('20','02'):
                for k in range(m//2-2,m//2+3):
                    if k>=4:
                        b=(u*k)[:k]
                        if size(b)==m and '000' not in a+b+e: out.add(a+b+e)
    return sorted(out)
def stretch(w):   # start and length of the longest alternating stretch
    best=(0,0); s=0
    for i in range(1,len(w)+1):
        if i==len(w) or {w[i-1],w[i]}!={'0','2'}:
            if i-s>best[1] and w[s]!='1': best=(s,i-s)
            s=i
    return best
def plus(w):
    s,l=stretch(w); return w[:s]+w[s:s+2]*2+w[s:]
def info(w):
    """(sides, list of (side, role, step) of the nodes the count needs: two-nodes on X, odd nodes on Y)"""
    L=len(w); s,l=stretch(w); X=(s if w[s]=='2' else s+1)&1; need=[]
    for i,c in enumerate(w):
        d=(i>0)+(i<L-1)+(c!='0'); z=i&1
        if (z==X)==(d==2): need.append(('s',i,z))
        if c=='1' and (1-z)!=X: need.append(('leaf',i,1-z))          # a leaf: odd
        if c=='2' and (1-z)==X: need.append(('mid',i,1-z))           # a middle: two-node
        if c=='2' and z!=X: need.append(('tip',i,z))
    return sides(w),X,need
@lru_cache(4096)
def info_(w): return info(w)
def excluded(w,p,q):
    S,X,need=info_(w); L=len(w); known={0:p,L-1:q}
    def force(order,place):
        if w[order[0]]!='0': return
        z=order[0]&1
        for top in (0,1):
            if place==(S[z]-1 if top else 0):
                known[order[1]]=S[1-z]-1 if top else 0
                if w[order[1]]=='0': known[order[2]]=S[z]-2 if top else 1
    force(range(L),p); force(range(L-1,-1,-1),q)
    t=0
    for kind,i,z in need:
        if kind!='s' or i not in known: return False
        t+=known[i]
    y=S[1-X]; return (t-y*(y-1)//2-(S[0]-1)*(S[1]-1))%2==1
G=lambda w: sides(w)[(len(w)-1)&1]
def allowed(w,p,q): return size(w)>=19 and stretch(w)[1]>=4 and 0<=p<=2 and 4<=q<G(w) and not excluded(w,p,q)
def cut_ok(x,y,p,r,d,s): return allowed(x,p,r) and (allowed(y,d,s) or allowed(y[::-1],s,d))
if __name__=='__main__':
    # sides: every pair of ends, body of 4..9 steps starting either way, 000 allowed or not
    m={0:0,1:0}
    for a in ENDS:
        for e in ENDS:
            for u in ('20','02'):
                for k in range(4,10):
                    w=a+(u*k)[:k]+e; S=sides(w); ok='000' not in w; m[ok]=max(m[ok],abs(S[0]-S[1]))
    print('largest difference of the sides, all sizes: words without 000:',m[1],' words with 000:',m[0])
    def count(lo,hi,q0,q1):
        return sum(allowed(w,p,q) for n in range(lo,hi+1) for w in words(n) for p in range(3) for q in range(q0,min(q1,G(w)-1)+1))
    print('pairs 19-46 all q, 47-72 q<=11:',count(19,46,4,999)+count(47,72,4,11))
    print('pairs 73-80 q<=11:',count(73,80,4,11))
    c=[0]*6
    for n in range(19,81):
        for w in words(n):
            u=plus(w); g=G(w); assert G(u)==g+4 and size(u)==n+8 and u in set(words(n+8)) if n<30 else True
            for p in range(3):
                for q in range(4,g):
                    a,b,b4=excluded(w,p,q),excluded(u,p,q),excluded(u,p,q+4); c[0]+=1
                    c[1]+=a!=b4; c[2]+=b and not a; c[3]+=a and not b and q<=g-2; c[4]+=a and not b and q==g-1; c[5]+=a
    print('Lemma 1, 19-80 nodes: pairs %d, against part 1: %d, part 2: %d, part 3: %d; excluded set free at q = G-1: %d; excluded %d'%tuple(c))
    N=b=0
    for n in range(19,27):
        for w in words(n):
            S=sides(w); L=len(w); P=S[0]; g=G(w); r=w[::-1]
            for p in range(P):
                for q in range(g):
                    if L&1 and p==q: continue
                    if not((min(p,q)<=2 or min(P-1-p,g-1-q)<=2) and max(p,q)>=4 and max(P-1-p,g-1-q)>=4): continue
                    N+=1; F=[(w,p,q),(r,q,p),(w,P-1-p,g-1-q),(r,g-1-q,P-1-p)]
                    if not any(y<=2 and z>=4 for _,y,z in F) or len({excluded(*f) for f in F})>1: b+=1
    print('turning, 19-26 nodes: pairs %d, bad %d'%(N,b))
    N=no=st=bad=0
    for n in range(47,55):
        for w in words(n):
            g=G(w); L=len(w); cuts=[(w[:k],w[k:]) for k in range(1,L) if size(w[:k])>=19 and size(w[k:])>=19]
            dat=[(x,y,G(x),sides(x)[(L-1)&1]) for x,y in cuts]
            for p in range(3):
                for q in range(12,g):
                    if not allowed(w,p,q): continue
                    N+=1; f=None
                    for x,y,z,h in dat:
                        for d in range(z):
                            if q-h>=0 and (d<=2 or q-h<=2) and cut_ok(x,y,p,z-1-d,d,q-h): f=(x,y,z,h,d); break
                        if f: break
                    if not f: no+=1; continue
                    x,y,z,h,d=f; x1=plus(x); y1=plus(y); W=plus(w); st+=1
                    if not(x1+y==W and G(x1)==z+4 and cut_ok(x1,y,p,z+3-d,d,q-h)): bad+=1
                    if q<=15:
                        st+=1
                        if not(x+y1==W and cut_ok(x,y1,p,z-1-d,d,q-h)): bad+=1
    print('good cuts, 47-54: pairs %d, none: %d; lengthened %d, false %d'%(N,no,st,bad))
    w='10020202020202020202020202020202020202001'; x=w[:10]; y=w[10:]
    print('the three pairs:',size(w),x,size(x),size(y),[(q,allowed(w,2,q),cut_ok(x,y,2,5,4,s)and 5+4==G(x)-1 and q-s==sides(x)[(len(w)-1)&1],cut_ok(x,plus(y),2,5,4,s)) for q,s in ((9,0),(10,1),(11,2))])

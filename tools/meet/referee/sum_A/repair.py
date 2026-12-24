# The repair of sum_A.md section 4, step by step on words: families F with threshold lam-1, and the leftover case. Own code, no search.
import sys
lam=lambda n:7*(n//24)-3
nod=lambda w:len(w)+w.count('1')
def sides(w):
    S=[0,0]
    for i,c in enumerate(w):
        S[i%2]+=1
        if c=='1':S[1-i%2]+=1
    return S
def allowed(w,p,q):
    L=len(w);S=sides(w);k={}
    if w[0]=='1':k[0]=p
    if w[-1]=='1':k[L-1]=q
    T=S[(L-1)%2]
    if w[:2]=='00' and p in(0,S[0]-1):k[1]=0 if p==0 else S[1]-1
    if w[-2:]=='00' and q in(0,T-1):k[L-2]=0 if q==0 else S[L%2]-1
    if any(w[i]=='0' and i not in k for i in range(1,L-1)):return True
    return (sum(k.values())+(S[0]-1)*(S[1]-1))%2==0
def fam(w): # largest place of the first node for which threshold lam-1 is claimed; -1 if none
    s=w.lstrip('0');z=len(w)-len(s)
    if '0' not in s and z<=2:return 2 if z==0 else 1
    if w[:2]=='10' and '0' not in w[2:]:return 1
    if w[-2:]=='01' and '0' not in w[:-2]:return 2
    return -1
def F(w,p,q): return nod(w)>=24 and p<=fam(w) and lam(nod(w))-1<=q
def good(w,p,q):
    return F(w,p,q) and allowed(w,p,q)
def cut(w,p,q,cs):
    L=len(w)
    for c in cs:
        x,y=w[:c+1],w[c+1:]
        if nod(x)<24 or nod(y)<24:continue
        X=sides(x);Y=sides(y);e=q-X[(L-1)%2];T=Y[(L-2-c)%2];P=X[c%2]
        if not 0<=e<T:continue
        for d in range(min(P,Y[0])):
            if good(x,p,P-1-d) and (good(y,d,e) or good(y[::-1],e,d)):return True
    return False
N=int(sys.argv[1]);t=b=0;s=sb=0
for n in range(83,N+1):
    W=[]
    if n%2==0:W+=['1'*(n//2),'00'+'1'*((n-2)//2)]
    else:W+=['0'+'1'*(n//2),'10'+'1'*((n-3)//2),'1'*((n-3)//2)+'01']
    for w in W:
        S=sides(w);T=S[(len(w)-1)%2]
        for p in range(fam(w)+1):
            for q in range(lam(n)-1,T):
                if allowed(w,p,q):
                    t+=1
                    if not cut(w,p,q,range(len(w)-1)):b+=1;print('family',w,p,q) if b<5 else 0
    if n%2:
        for a in range(1,(n-1)//2):
            bb=(n-1)//2-a;q=a+1;w='1'*a+'0'+'1'*bb
            if bb%2 or q<lam(n) or q>=sides(w)[(len(w)-1)%2]:continue
            s+=1
            cs=[a-2] if bb>=20 else [c for c in range(len(w)-1) if 54<=nod(w[c+1:])<=59]
            L=len(w);ok=False
            for c in cs: # y = 1..1 0 1^b with u on 0/1 is one of the general demands (threshold lam)
                x,y=w[:c+1],w[c+1:];X=sides(x);Y=sides(y);e=q-X[(L-1)%2];P=X[c%2]
                if bb>=20: ok|=cut(w,1,q,[c])
                else: ok|=nod(x)>=24 and lam(nod(y))<=e<Y[(L-2-c)%2] and any(good(x,1,P-1-d) and allowed(y,d,e) for d in(0,1))
            if not ok:sb+=1;print('leftover',a,bb,q) if sb<5 else 0
print(f'83..{N}: families {t} demands, {b} without the cut; leftover case {s}, {sb} without the cut')
# class condition: path of 24 nodes

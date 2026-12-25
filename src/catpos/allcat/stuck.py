"""stuck.py < "word v t": v the end of a bare tail on the middle place. Shorten the tail by 4c nodes, search a labelling there, put the 4c nodes back by Rule 1 of TAIL.md, test the whole tree from the definition."""
import sys,subprocess
from functools import lru_cache
def ask(lines,lim=200000,tries=10):
    o=subprocess.run(['../out/request',str(lim),str(tries)],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.strip().split('\n'); r=[]
    for l in o:
        a=l.split(' :')[1].split(); r.append(None if a[0] in('open','none') else list(map(int,a)))
    return r
@lru_cache(None)
def path(c,p):      # path of 2c nodes, first node on p; the last is then on c-1-p. places in order
    if 2*p>c-1: return path(c,c-1-p)[::-1]
    if c>=2*(p+1): x=path(p+1,p); y=path(c-p-1,p); return x+[a+p+1 for a in y]
    r=ask(['0'*(2*c)+' 0 %d 0 0 0'%p]*60); r=next((x for x in r if x),None); assert r,(c,p); return r
def edges(w):
    L=len(w); e=[(i,i+1) for i in range(L-1)]; k=L
    for i in range(L):
        if w[i]=='1': e.append((i,k)); k+=1
    return e,k
def test(w,pos,v,t):
    e,n=edges(w); side=[0]*n; 
    for i in range(len(w)): side[i]=i&1
    for a,b in e:
        if b>=len(w): side[b]=1-side[a]
    for s in (0,1):
        q=sorted(pos[i] for i in range(n) if side[i]==s)
        if q!=list(range(len(q))): return False
    return sorted(pos[a]+pos[b] for a,b in e)==list(range(n-1)) and pos[v]==t
def insert(w,pos,c):
    """v = last step; Rule 1 at the edge with sum b-1 if it lies in the tail"""
    L=len(w); e,n=edges(w); 
    for i in range(w.rfind('1')+1,L-1):
        for x,y in ((i,i+1),(i+1,i)):
            b=sum(1 for k in range(L) if (k-y)%2==0)+sum(1 for k in range(L) if w[k]=='1' and (k-y)%2==1); a=n-b
            if pos[x]+pos[y]==b-1:
                p=pos[x]
                if c<=p: continue
                P=path(c,p); out=P[::-1]     # out: from the node joined to x (end on c-1-p) to the end on p
                inn=P                        # inner copy: its end on p (side A) is joined to y
                A=[q+0 for q in out]; new=[]
                for k,q in enumerate(out): new.append(q)
                m=[]
                for k,q in enumerate(inn[::-1]): m.append(q+c+(a if (2*c-1-k)%2==0 else b))   # inn index even = side A
                mid=new+m if x==i else (new+m)[::-1]
                z=w[:i+1]+'0'*(4*c)+w[i+1:]; old=[q+c for q in pos]; r=old[:i+1]+mid+old[i+1:L]+old[L:]
                return z,r
    return None
if __name__=='__main__':
    ok=bad=op=0
    for l in sys.stdin:
        w,v,t=l.split(); v=int(v); t=int(t)
        if v==0: w=w[::-1]
        L=len(w); e,n=edges(w); tail=L-1-w.rfind('1'); done=False
        for m in range(tail//4*4,-1,-4):
            if n-m<12 or tail-m<2: continue
            if n-m>60: break
            c=m//4; s=w[:L-m]; tt=t-c; got=ask(['%s %d %d 0 0 0'%(s,len(s)-1,tt)]*48, 1000000, 6)
            for i,pos in enumerate(got):
                if pos is None: continue
                if c==0: z,r=s,pos
                else:
                    g=insert(s,pos,c)
                    if not g: continue
                    z,r=g
                assert z==w
                if test(w,r,L-1,t): ok+=1
                else: bad+=1; print('WRONG',w,m)
                done=True; break
            if done: break
        if not done: op+=1; print('OPEN',w,n)
    print('stuck pairs: built and tested',ok,'wrong',bad,'open',op)

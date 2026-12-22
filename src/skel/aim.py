# aim.py S K JMAX TOP TIMELIMIT [SKELETON..] : settle skeletons with S+1 inner nodes from the stored lines with S and NOTHING else.  For a missing choice of leaf numbers h and an end node x with
# at most JMAX leaves: take x's leaves away (x becomes a leaf), double stored lines below to exactly those numbers, and give birth to x there with at most K arcs re-placed.  Lines found are kept with their cones.
import sys,re,time,os,random; sys.path[:0]=['src/ready','src/skel']; from settle import *; from skel import autos
from functools import lru_cache
def parse(l):
    c,x=l.split(' |')[:2]; w=x.split(); return re.sub(r'\d','',c),nums(c),[int(t.split(':')[0]) for t in w[:-1]],[[int(q) for q in t.split(':')[1].split(',') if q] for t in w[:-1]],int(w[-1])
def double(l,sets):   # carry out doublings one after another; sets = list of witness sets (slots of l), with repetition
    k,a,X,L,y=parse(l); N=max(X+[q for t in L for q in t]+[y]); order=list(range(N+1)); own={q:u for u,t in enumerate(L) for q in t}; new=N+1; extra=[]
    for D in sets:
        for q in D:
            i=order.index(q); w=X[own[q]]; order.insert(i+1 if order.index(w)<i else i,new); own[new]=own[q]; new+=1
    r={q:i for i,q in enumerate(order)}; M=[[] for _ in L]
    for q,u in own.items(): M[u].append(r[q])
    return numbered(k,[len(t) for t in M])+' |'+''.join(f' {r[x]}:'+','.join(map(str,sorted(t))) for x,t in zip(X,M))+f' {r[y]}'
class Low:   # stored lines below, by skeleton, with directions
    def __init__(s,lines):
        s.D={}; s.A={}; s.memo={}; s.feed(dirs(lines))
    def feed(s,rows):
        for r in rows:
            f=r.split(' |'); d=[(tuple(map(int,t.split(':')[0].split(','))),tuple(map(int,t.split(':')[1].split(',')))) for t in (f[3].split() if len(f)>3 else [])]; k=re.sub(r'\d','',f[0]); s.D.setdefault(k,[]).append((tuple(map(int,f[2].split(','))),d,f[0]+' |'+f[1]))
            if k not in s.A: s.A[k]=autos(*tree(k))
    def at(s,k,row,M,R):   # up to M lines of skeleton k with leaf numbers row (node order of k), stored lines doubled
        if (k,row) in s.memo: return s.memo[k,row]
        out=[]; L=list(s.D.get(k,[])); R.shuffle(L); L.sort(key=lambda t:-sum(t[0]))
        for b,d,l in L:
            for f in s.A[k]:
                g=tuple(row[f[u]]-b[u] for u in range(len(row)))
                if min(g)<0: continue
                def go(i,g):
                    if not any(g): return []
                    if i==len(d): return None
                    v,w=d[i]; m=min(x//y for x,y in zip(g,v) if y)
                    for n in range(m,-1,-1):
                        r=go(i+1,tuple(x-n*y for x,y in zip(g,v)))
                        if r is not None: return [w]*n+r
                    return None
                r=go(0,g)
                if r is not None: out.append(double(l,r)); break
            if len(out)>=M: break
        s.memo[k,row]=out; return out
def plain(l): k,a,X,L,y=parse(l); return l
def tasks(h,low,J,M,R,edge=False,walk=False,KEEPW=6):   # h: numbered bigger tree.  edge: also take out an inner node of degree 2 in the skeleton.  walk: first one step of 3 arcs on the lines below
    k=re.sub(r'\d','',h); K,p=tree(k); a=nums(h); T=[]; can=code(K,p,a)
    for x in range(1,len(K)):
        if K[x] or x==p or not 1<=a[x]<=J or NOBIRTH: continue
        u=next(i for i,c in enumerate(K) if x in c); L=[[w for w in c if w!=x] for c in K]; b=list(a)
        if u: b[u]+=1
        else: b[0]=max(0,3-len(L[0]))     # leaves on v are free
        if u==p and L[p]: b[p]=0            # y itself serves as the leaf (task keeps it)
        elif u==p: b[p]=1
        c=code(L,p,b); q=re.sub(r'\d','',c)
        P=low.at(q,tuple(nums(c)),M,R)
        if walk: P=walked(c,P,KEEPW)
        for l in P:
            for w,big in ups(q):
                if big==k:
                    t=task(l,w,a[x])
                    if t and t.split()[3]==can: T.append(t)
    if edge:
        for x in range(1,len(K)):
            if len(K[x])!=1 or x==p or a[x]+1>J: continue
            u=next(i for i,c in enumerate(K) if x in c); L=[list(c) for c in K]; L[u]=[w for w in L[u] if w!=x]+K[x]; L[x]=[]; b=list(a); c=code(L,p,b); q=re.sub(r'\d','',c)
            P=low.at(q,tuple(nums(c)),M,R)
            if walk: P=walked(c,P,KEEPW)
            T+=[f'{a[x]+1} 0 0 {can} ; {l}' for l in P]
    return T
WM={}; NOBIRTH=os.environ.get('BIRTH','1')=='0'
def walked(c,P,keep):
    if (c,len(P)) not in WM: WM[c,len(P)]=P+[l[2:] for l in run([O+'near','3',str(keep),'2000000'],'\n'.join(f'0 0 0 {c} ; {l}' for l in P[:8])+'\n',ALLK='1') if l[0]=='=']
    return WM[c,len(P)]
if __name__=='__main__':
    s,K,J,TOP=map(int,sys.argv[1:5]); TL=float(sys.argv[5]); T0=time.time(); R=random.Random(3); EDGE,WALK=(os.environ.get(q,'0')=='1' for q in ('EDGE','WALK')); PO=os.environ.get('POOL'); SELF=os.environ.get('SELF','0')=='1'; st=stored(s) if not PO else [l.rstrip('\n') for l in open(PO)]; low=Low(st); S=sys.argv[6:] or skeletons(s+1); W=O+f'aim{s}_{K}_{J}_{int(EDGE)}{int(WALK)}{int(bool(PO))}{int(SELF)}'+os.environ.get('TAG','')+'.txt'; D={l:l for l in ()}; tried={}; cnt={}; proved=set(); idle=0; seenp={}; far={}; M=12
    me=Low([])
    def selft(q):   # from the same skeleton: one or two leaves fewer, on one or two nodes, or the same numbers; at most 3 arcs re-placed
        k=re.sub(r'\d','',q); Kq,pq=tree(k); a=nums(q); T=[]; fr=[u for u in range(1,len(Kq)) if u!=pq]
        for d in [(u,) for u in fr]+[(u,w) for u in fr for w in fr if u<=w]+[(u,u,u,u) for u in fr]:
            b=list(a)
            for u in d: b[u]-=1
            if any(b[u]<(0 if Kq[u] else 1) for u in fr): continue
            c=code(Kq,pq,b); me.memo.clear(); T+=[f'{len(d)} 0 0 {code(Kq,pq,a)} ; {l}' for l in me.at(k,tuple(nums(c)),3,R)] if len(d)<3 else []
        return T
    base=[] if NOBIRTH else births(st if not PO else R.sample(st,min(len(st),300)),min(K,1),J,5); base+=[l.rstrip('\n') for l in open(os.environ['INIT'])] if os.environ.get('INIT') else []; base=list(dict.fromkeys(base)); D=dict(zip(base,dirs(base))); r=0; me.feed(D.values())
    while True:
        H=holes(list(D.values()),S,TOP,3000); op={c:v for c,v in H.items() if c in S and v[0]}
        if time.time()-T0>TL or r>400: break
        for c in S:      # full box: ask z3 for leaf numbers outside all cones
            if c in op or c in proved: continue
            from prove import Prover
            if len(D)!=seenp.get(c):
                seenp[c]=len(D); P=Prover(c,[d for l,d in D.items() if re.sub(r'\d','',l.split(' |')[0])==c]); a,n,h=P.run(15)
                if a: proved.add(c); continue
                if h and h!='z3': far.setdefault(c,[]).append(P.text(h))
            op[c]=(1,far.get(c,[])[-1:])
        op={c:v for c,v in op.items() if v[1]}
        if not op: break
        T=[]; live=0
        for c,(n,h) in op.items():
            h=[q for q in h if q not in tried or SELF and tried[q]==0 and cnt.get(q,0)<5]; h.sort(key=lambda q:sum(nums(q)))
            h0=op[c][1]; pick=h[:6]+R.sample(h,min(4,len(h)))
            for q in list(h0[:3])+R.sample(h0,min(3,len(h0)))+(h0*4 if len(h0)==1 else []):    # rows below the hole: an end node (and perhaps another node) made small, parity kept
                Kq,pq=tree(c); a=nums(q)
                for x in range(1,len(Kq)):
                    if not Kq[x] and x!=pq and a[x]>J:
                        b=list(a); t=R.choice(([z for z in range(1,J+1) if (a[x]-z)%2==0] or [1]) if R.random()<.8 else range(1,J+1)); b[x]=t
                        for w in range(1,len(Kq)):
                            if w not in (x,pq) and R.random()<.5: b[w]=max(1 if not Kq[w] else 0,a[w]-R.choice([2,a[x]-t,2*R.randrange(1,5)]))
                        pick.append(code(Kq,pq,b))
            for q in pick:
                if (tried.get(q,-1)==0 and not SELF) or cnt.get(q,0)>=5: continue
                cnt[q]=cnt.get(q,0)+1
                t=tasks(q,low,J,M,R,EDGE,WALK); t+=selft(q) if SELF else []; tried[q]=len(t); live+=1; T+=t
        if not live:
            idle+=1
            if idle>20: break
            continue
        idle=0
        o=run([O+'near',str(K),os.environ.get('KEEP','12'),'3000000'],'\n'.join(T)+'\n'); N=[l[2:] for l in o if l[0]=='=' and l[2:] not in D]; N=list(dict.fromkeys(N)); dn=dirs(N); D.update(zip(N,dn)); me.feed(dn); r+=1
    open(W,'w').write('\n'.join(D)+'\n'); print(f'{s}->{s+1} K={K} J<={J} edge={EDGE} walk={WALK} self={SELF} below={PO or "stored"} box {TOP}: full {len(S)-len(op)} of {len(S)}, all leaf numbers {len(proved)}, rounds {r}, lines {len(D)}, %.0f s'%(time.time()-T0)); print('   open:',' '.join(f'{c}:{n}' for c,(n,_) in op.items())[:900])
    for c,(n,h) in list(op.items())[:3]: print('     ',c,[(q,tried.get(q)) for q in h[:4]])

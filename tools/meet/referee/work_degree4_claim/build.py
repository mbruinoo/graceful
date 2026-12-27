"""Whole trees joined from the rows, tested from the definition of a graceful labelling.  python3 -I build.py rows.txt SEED COUNT ALLLEN PART PARTS [alpha]
Every word of 1..ALLLEN letters (share PART of PARTS) and COUNT random long words.  alpha: only tree rows with the gap; the gap is tested too; words with none are listed."""
import sys, os, random, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rows import CARRY, graceful, gap, colours, tree
L1={0:'d',1:'a',2:'b',3:'c'}
AL=len(sys.argv)>7; PC=int(os.environ.get("PC","5"))      # PC: most places looked at for the cap
def zigzag(p,m):
    """numbers for e^m, p -> p"""
    if p==0: return [i//2 for i in range(m)]
    if m>=4*p+2:                               # two shorter runs end to end: the second one's numbers go behind the first one's, colour by colour
        a=next(a for a in range(2*p+1,4*p+1) if m-a>=2*p+1 and m-a!=4*p+1); g,k=zigzag(p,a),zigzag(p,m-a); h=((a+1)//2,a//2)
        return g+[x+h[(a+i)%2] for i,x in enumerate(k)]
    f=zigzag((m-1)//2-p,m); h=((m+1)//2,m//2); return [h[i%2]-1-f[i] for i in range(m)]
row=collections.defaultdict(list); start=collections.defaultdict(list); ML=0
def flip(w,f):
    """row read from the other end: numbers turned over in each colour; order of nodes rearranged site by site"""
    pos=[]; k=0; side=[]
    for i,ch in enumerate(w):
        n=1+sum(1+c for c in CARRY[ch]); pos.append(range(k,k+n)); s=[i%2]
        for c in CARRY[ch]: s+=[1-i%2]+[i%2]*c
        side+=s; k+=n
    h=[side.count(0),side.count(1)]
    return [h[side[v]]-1-f[v] for r in reversed(pos) for v in r]
for l in open(sys.argv[1]):
    k,a,w,b,g,*f=l.split(); f=list(map(int,f)); b=int(b)
    if k=="B": a=int(a); row[a,w].append((b,f)); row[b,w[::-1]].append((a,flip(w,f))); ML=max(ML,len(w))
    elif not AL or g=="1": start[w].append((b,f)); ML=max(ML,len(w))
for p in range(5):
    for m in range(2*p+1,4*p+1) if p else [1]: row[p,"e"*m].append((p,zigzag(p,m)))
def testruns():
    for p in range(5):
        for m in range(2*p+1,200):
            if p and m==4*p+1: continue
            f=zigzag(p,m); c=[f[0::2],f[1::2]]; last=c[(m-1)%2]
            assert all(sorted(x)==list(range(len(x))) for x in c) and sorted(f[i]+f[i+1] for i in range(m-1))==list(range(m-1)) and f[0]==p and len(last)-1-f[-1]==p
testruns()
def names(w,i,first=None):
    """nodes of sites i.. : (site,branch or -1,leaf or -1); first = the one branch used at site i"""
    out=[]
    for k,ch in enumerate(w):
        out.append((i+k,-1,-1))
        for q,c in enumerate(CARRY[ch]):
            if k==0 and first is not None: q=first
            out.append((i+k,q,-1)); out+=[(i+k,q,x) for x in range(c)]
    return out
CAP=(-1,-1,-1)
def tree_E(w): return (tree(w,True)[1],)
def label(w,rnd):
    """word after the cap.  Prefix (j, None) = first j letters; (j, q) = same with only branch q at site j-1, port 0."""
    W=w; n=len(w); at=collections.defaultdict(dict); at[0,None][0]=None     # value: how it was reached
    for j in range(1,n+1):
        opts=([(q,L1[CARRY[W[j-1]][q]]) for q in (0,1)] if len(CARRY[W[j-1]])==2 else [])+[(None,W[j-1])]   # one-branch prefixes first: the shared join uses them
        for keep,lastl in opts:
            here=at[j,keep]
            for i in range(max(0,j-ML),j):
                for (src,first) in ((None,None),(0,0),(0,1)):
                    if first is None: seg=W[i:j-1]+lastl; frm=at.get((i,None),{})
                    else:                                  # site i is shared: branch 1-first already placed
                        if len(CARRY[W[i]])<2 or (i==j-1 and keep is not None): continue
                        frm=at.get((i+1,1-first),{}); seg=L1[CARRY[W[i]][first]]+(W[i+1:j-1]+lastl if i<j-1 else "")
                    if first is not None and 0 not in frm: continue
                    for p in (frm if first is None else (0,)):
                        for b,f in row.get((p,seg),()):
                            if (b not in here or rnd.random()<.3) and (keep is None or b==0):
                                here[b]=("J",i,first,p,seg,f)
                    if i==0 and first is None:
                        for b,f in start.get(seg,()):
                            if (b not in here or rnd.random()<.3) and (keep is None or b==0): here[b]=("T",0,None,None,seg,f)
                        for p in range(PC):                # a first block that holds the cap: no condition on its source
                            for b,f in row.get((p,"e"+seg),()):
                                if (b not in here or rnd.random()<.3) and (keep is None or b==0): here[b]=("C",0,None,None,seg,f)
    if not at[n,None]: return None
    b=rnd.choice(sorted(at[n,None])); chain=[]; st=(n,None)
    while st!=(0,None):
        how=at[st][b]; chain.append((b,st,how)); kind,i,first,p,seg,f=how
        if kind in "TC": break
        st=(i,None) if first is None else (i+1,1-first); b=p
    lab={CAP:0}; low={CAP}; ex=CAP
    for b,(j,keep),(kind,i,first,p,seg,f) in reversed(chain):
        nm=names(seg,i,first)
        if keep is not None: nm=[(s,keep if (s==j-1 and q>=0) else q,x) for s,q,x in nm]
        if kind=="T": nm=[CAP]+nm; lab=dict(zip(nm,f)); ex=(j-1,-1,-1)
        elif kind=="C":
            col=[1]+[(s%2) if q<0 or x>=0 else 1-s%2 for s,q,x in nm]; d=len(col)-sum(col); nm=[CAP]+nm      # colour 1 = the cap's
            lab={v:(d+r if c else d-1-r) for v,c,r in zip(nm,col,f)}; ex=(j-1,-1,-1)
        else:
            I=len(lab)
            col=[(s-i)%2 if q<0 or x>=0 else 1-(s-i)%2 for s,q,x in nm]; d=col.count(1)
            if first is None: assert lab[ex]==p; off=d+I; lab={v:x+d for v,x in lab.items()}
            else: assert lab[ex]==0; off=d+I-1; lab={v:I-1-x+d for v,x in lab.items()}
            for v,c,r in zip(nm,col,f):
                y=off+r if c==0 else d-1-r
                assert v not in lab or lab[v]==y; lab[v]=y
            ex=(j-1,-1,-1)
        if AL:                                             # turn by the side of the exit, not by its label: it may hold the middle label
            up=lab[ex]>=gap(len(f),*tree_E(seg),f) if kind=="T" else col[nm.index(ex)]==(1 if kind=="C" else 0)
        else: up=lab[ex]!=b
        if up: N=len(lab); lab={v:N-1-x for v,x in lab.items()}
        assert lab[ex]==b
    nm=[CAP]+names(w,0); ix={v:k for k,v in enumerate(nm)}; E=[]
    for v in nm[1:]:
        s,q,x=v; u=(s,q,-1) if x>=0 else (s,-1,-1) if q>=0 else (s-1,-1,-1); E.append((ix[u] if u!=(-1,-1,-1) else 0,ix[v]))
    f=[lab[v] for v in nm]; N=len(nm); assert len(lab)==N; colours(N,E)
    assert graceful(N,E,f)
    if AL: assert gap(N,E,f) is not None
    return N
def main():
    seed,cnt,al,part,parts=map(int,sys.argv[2:7]); rnd=random.Random(seed*100+part); A="0123456789abcde"; short=0; miss=[]; k=0; ports=0
    for m in range(1,al+1):
        for t in itertools.product(A,repeat=m):
            k+=1
            if k%parts!=part: continue
            w="".join(t)
            if label(w,rnd) is None: miss.append(w)
            else: short+=1
    sizes=[]
    for r in range(cnt):
        L=rnd.randint(8,60) if r%20 else rnd.randint(100,int(os.environ.get("LONG","250"))); z=rnd.random()
        if z<.2: pat="".join(rnd.choice(A) for _ in range(rnd.randint(1,4))); w=(pat*L)[:L]             # periodic
        elif z<.4: w="".join(rnd.choice(A)+"e"*rnd.choice([0,0,1,2,5,9,17,30]) for _ in range(L//4+2))   # long bare runs
        else: wt=[rnd.random()**3+.001 for _ in A]; w="".join(rnd.choices(A,wt,k=L))
        s=label(w,rnd)
        if s is None: miss.append(w)
        else: sizes.append(s)
    print("short words",short,"long words",len(sizes),"nodes",min(sizes,default=0),"to",max(sizes,default=0),"over 50 nodes",sum(s>50 for s in sizes),"NOT BUILT",len(miss),*sorted(miss,key=len,reverse=True)[:400],flush=True)
if __name__=="__main__": main()

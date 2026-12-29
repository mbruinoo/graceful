# Referee A, LONG_ARMS_8: own builder. Rough labelling: six.py (rule written from the text, own checker). Section 3:
# own placement of every end node, rounded cuts, biased pieces. usage:
#   python3 eight.py int  SEED TREES     theorem's own sizes (conditions 1-4), integers only, every piece tested against D
#   python3 eight.py real SEED TREES H   smaller sizes (conditions 1,2 relaxed), whole tree labelled and tested
import sys, random, time
from fractions import Fraction as Fr
import six, build as B
CONTROL=False
BAD=[0]

def rough(N, rng, mu, tries=400):
    for _ in range(tries):
        six.build.cache_clear()
        t=Fr(rng.randrange(1,int(six.size(N))))
        L=six.build(N,t,mu)
        if L: six.verify(L,N,t,mu); return L
    return None

def matching(L):
    blocks,edges,_,_=L; p=six.pos(blocks); cand=[]; E=[]
    for a,ea,c,ec,_ in edges:
        ia,ic=six.idx(blocks,a),six.idx(blocks,c)
        if ia>ic: a,ea,c,ec,ia,ic=c,ec,a,ea,ic,ia
        x=p[ia]+a[1][ea][0]; y=p[ic]+c[1][ec][0]
        cand.append([k for k in range(ia,ic) if p[k+1]==(x+y)/2]); E.append((ia,ea,ic,ec,x,y))
    m={}
    def aug(e,seen):
        for k in cand[e]:
            if k in seen: continue
            seen.add(k)
            if k not in m or aug(m[k],seen): m[k]=e;return True
        return False
    for e in range(len(E)): assert aug(e,set())
    lev={e:k for k,e in m.items()}
    return [E[i]+(lev[i],) for i in range(len(E))]

def stretches(N, ids, out):
    """nodes per stretch in the order the rule creates blocks is not needed: collect lengths"""
    if N[0]=='e': out.append(N[1]); return
    out.append(N[1]); stretches(N[2],ids,out); stretches(N[3],ids,out)

def pieces_of(L):
    """pair the two blocks of a cut end stretch: the only cut edges with no junction"""
    blocks,edges,_,_=L; pair={}
    for a,ea,c,ec,_ in edges:
        if not a[2] and not c[2]:
            A,Bb=(a,c) if ea==1 else (c,a)      # A holds the root end (its end 1 is cut), B the tip
            pair[six.idx(blocks,A)]=six.idx(blocks,Bb)
    return pair

def place(L, nodes, cnt, ecol, slack):
    """section 3. cnt[b]=[colour0,colour1] counts; ecol(b,end). returns {(b,end):local place}"""
    blocks=L[0]; E=matching(L); K=len(blocks)
    S=[];acc=[0,0]
    for b in range(K): S.append(tuple(acc)); acc=[acc[0]+cnt[b][0],acc[1]+cnt[b][1]]
    M=[sum(acc_) for acc_ in [(S[b][0]+cnt[b][0],S[b][1]+cnt[b][1]) for b in range(K)]]
    pl={}; size=lambda b,end: cnt[b][ecol(b,end)]
    def isJ(b): return blocks[b][2]
    for ia,ea,ic,ec,x,y,k in E:
        cx,cy=ecol(ia,ea),ecol(ic,ec); assert cx!=cy
        need=M[k]-1-S[ia][cx]-S[ic][cy]
        fx=blocks[ia][1][ea][1]; fy=blocks[ic][1][ec][1]
        def pin(b,end,d):   # d places from its pinned rim
            if isJ(b): return 0
            return d if blocks[b][1][end][0]==0 else size(b,end)-1-d
        if not fx and not fy:                       # junction and neighbour
            assert isJ(ia) or isJ(ic); assert ic==ia+1
            p=pin(ia,ea,0); q=pin(ic,ec,0); assert p+q==need,'pinned-pinned not exact'
        elif not fx:
            p=pin(ia,ea,1); q=need-p; f,fe,fv=ic,ec,q
        else:
            assert not fy
            q=pin(ic,ec,1); p=need-q; f,fe,fv=ia,ea,p
        if fx or fy:
            assert 5<=fv<=size(f,fe)-6,('free end out',fv,size(f,fe))
            slack.append(min(fv-5,size(f,fe)-6-fv))
        assert (ia,ea) not in pl and (ic,ec) not in pl
        pl[(ia,ea)]=p; pl[(ic,ec)]=q
    for b in range(K):
        if isJ(b): continue
        for end in (0,1):
            if (b,end) not in pl:                   # unused: depth or place 1 from the far rim
                o=pl.get((b,1-end))
                if o is None: raise AssertionError('piece with no used end')
                otherlow = o < size(b,1-end)/2
                pl[(b,end)] = size(b,end)-2 if otherlow else 1
        # Statement D
        p,q=pl[(b,0)],pl[(b,1)]; P,Q=size(b,0),size(b,1)
        ok=lambda x,y: min(x,y)<=4 and (min(x,y)>0 or max(x,y)>=5)
        assert 0<=p<P and 0<=q<Q and (ecol(b,0)!=ecol(b,1) or p!=q) and (ok(p,q) or ok(P-1-p,Q-1-q)),('not a pair of D',p,q,P,Q)
    return pl,S

# ---------------- theorem's own sizes, integers
def thm_tree(H,e,rng):
    wmin=2**H*(320*e+1200)
    W=wmin*8**(H-1); ell=100*8**H*W
    def mk(h,w):
        if h==0: return ('e', int(ell*rng.choice((1,1,3,Fr(29,10)))))
        for _ in range(200):
            X=mk(h-1,8*w); Y=mk(rng.choice((h-1,rng.randrange(h))),8*w)
            a,b=sorted((six.size(X),six.size(Y)))
            if b<=Fr(29,10)*a: return ('j',w,X,Y)
            if X[0]=='e' and Y[0]=='e': continue
            small,big=(X,Y) if six.size(X)<six.size(Y) else (Y,X)
            if small[0]=='e': return ('j',w,('e',int(six.size(big)/rng.choice((1,Fr(29,10),2)))+1),big)
        raise RuntimeError
    return mk(H,wmin), wmin
def conditions(N,H,e):
    ws=[];ends=[]
    def walk(N):
        if N[0]=='e': ends.append(N[1]); return
        a,b=six.size(N[2]),six.size(N[3]); assert max(a,b)<=Fr(29,10)*min(a,b)
        ws.append(N[1])
        for X in N[2:]:
            if X[0]=='j': assert X[1]>=8*N[1]
            walk(X)
    walk(N); assert min(ws)>=2**H*(320*e+1200)
    return max(ws)*100*8**H<=min(ends)
def run_int(seed,trees):
    rng=random.Random(seed); total=0; slack=[]; built=0; none=0; maxn=0
    for it in range(trees):
        H=1+it%4; e=rng.choice((1,5,50))
        N,wmin=thm_tree(H,e,rng)
        if not conditions(N,H,e): none+=1; continue
        L=rough(N,rng,Fr(wmin,20),20)
        if L is None: none+=1; continue
        blocks=L[0]; pair=pieces_of(L); second={v:k for k,v in pair.items()}
        for rep in range(20):
            nodes=[None]*len(blocks)
            for b,bl in enumerate(blocks):
                if bl[2]: nodes[b]=1
                elif b in pair:
                    d=rng.randrange(-2,3); tot=bl[0]+blocks[pair[b]][0]
                    nodes[b]=int(bl[0])+d; nodes[pair[b]]=int(tot)-nodes[b]
                elif b not in second: nodes[b]=int(bl[0])
            mode=rng.choice(('rand','up','down'))
            cnt=[]; col={}
            for b,bl in enumerate(blocks):
                if bl[2]: c0=rng.randrange(2); col[b]=c0; cnt.append([1-c0,c0])
                else:
                    d=nodes[b]-60 if CONTROL else 2*e
                    if (nodes[b]-d)%2: d-=1
                    s={'up':1,'down':-1}.get(mode,rng.choice((1,-1)))
                    cnt.append([(nodes[b]+s*d)//2,(nodes[b]-s*d)//2])
            # colours of end nodes by walking the tree of blocks
            inc={}
            for a,ea,c,ec,_ in L[1]:
                i,j=six.idx(blocks,a),six.idx(blocks,c)
                inc.setdefault(i,[]).append((ea,j,ec)); inc.setdefault(j,[]).append((ec,i,ea))
            colend={}; todo=[0]; seen={0}
            own={0:0}
            while todo:
                b=todo.pop()
                for end,j,jend in inc[b]:
                    if (b,end) not in colend: colend[(b,end)]=own[b] if blocks[b][2] else own[b]^rng.randrange(2)
                    colend[(j,jend)]=colend[(b,end)]^1
                    if j not in seen: seen.add(j); own[j]=colend[(j,jend)]; todo.append(j)
            for b,bl in enumerate(blocks):
                if bl[2]: cnt[b]=[1,0] if own[b]==0 else [0,1]
                else:
                    for end in (0,1): colend.setdefault((b,end),colend.get((b,1-end),0))
            try: pl,_=place(L,nodes,cnt,lambda b,end: own[b] if blocks[b][2] else colend[(b,end)],slack)
            except AssertionError:
                if not CONTROL: raise
                BAD[0]+=1; continue
            total+=len(L[1]); built+=1
        maxn=max(maxn,sum(nodes))
    if CONTROL: print('control (one-colour pieces): %d colourings refused'%BAD[0])
    print('int: %d trees (%d skipped: a resized end stretch broke condition 1, or no labelling), %d colourings, %d cut edges, all exact or in range, all pieces pairs of D; smallest slack %d; largest n %.2e'%(trees,none,built,total,min(slack,default=-1),maxn))

# ---------------- whole trees
def profile_word(n, goal, rng):
    """word of about n nodes whose running colour difference follows goal(nodes so far)"""
    w=[];c=0;d=0;i=0
    while c<n:
        s=-1 if i&1 else 1; e=(goal(c)-d)*s
        if i%11==5: ch='2'
        elif e>=2: ch='3'
        elif e>=1: ch=rng.choice('023')
        elif e<=-1: ch='1'
        else: ch=rng.choice('111230')
        if ch=='0' and w[-2:]==['0','0']: ch='1'
        if B.SZ[ch]>n-c: ch='0123'[n-c-1]
        if ch=='0' and w[-2:]==['0','0']: ch='1'
        w.append(ch); c+=B.SZ[ch]; d+=B.SG[ch]*s; i+=1
    return ''.join(w)
def prefix_max(w):
    d=m=0
    for i,c in enumerate(w): d+=B.SG[c]*(-1 if i&1 else 1); m=max(m,abs(d))
    return m
def good_letters(w):
    for i in range(len(w)-14):
        s=w[i:i+15]
        if set(s)<=set('13') or s in ('02'*8)[:15] or s in ('20'*8)[:15]: return False
    return '000' not in w
def build_real(L,rng,e,slack):
    blocks,edges,_,_=L; pair=pieces_of(L); second={v:k for k,v in pair.items()}; K=len(blocks)
    words=[None]*K
    for b,bl in enumerate(blocks):
        if bl[2] or b in second: continue
        t=int(bl[0]); n=t+(int(blocks[pair[b]][0]) if b in pair else 0)
        s=rng.choice((1,-1)); g=max(0,e-4)
        goal=lambda c,t=t,n=n,s=s: s*g*min(1,c/(0.3*t+1)) if c<=t else s*g*(1-2*min(1,(c-t)/(0.7*(n-t)+1)))
        w=profile_word(n,goal,rng); assert good_letters(w),'letters'; assert prefix_max(w)<=e,('prefix',prefix_max(w),e)
        if b in pair:
            acc=[0]
            for ch in w: acc.append(acc[-1]+B.SZ[ch])
            k=min(range(len(acc)),key=lambda k:abs(acc[k]-t)); words[b],words[pair[b]]=w[:k],w[k:]
            assert abs(B.nodes_of(words[b])-t)<=2
        else: words[b]=w
    inc={}
    for a,ea,c,ec,_ in edges:
        i,j=six.idx(blocks,a),six.idx(blocks,c)
        inc.setdefault(i,[]).append((ea,j,ec)); inc.setdefault(j,[]).append((ec,i,ea))
    colA={}; own={}
    start=next(i for i in range(K) if blocks[i][2]); own[start]=0; todo=[start]
    def ecol(b,end): return own[b] if blocks[b][2] else colA[b]^(0 if end==0 else (len(words[b])-1)&1)
    while todo:
        b=todo.pop()
        for end,j,jend in inc[b]:
            want=ecol(b,end)^1
            if blocks[j][2]:
                if j not in own: own[j]=want; todo.append(j)
            elif j not in colA: colA[j]=want^(0 if jend==0 else (len(words[j])-1)&1); todo.append(j)
    cnt=[]
    for b in range(K):
        if blocks[b][2]: cnt.append([1,0] if own[b]==0 else [0,1])
        else:
            x=B.sides(words[b]); cnt.append(x if colA[b]==0 else x[::-1])
    nodes=[sum(c) for c in cnt]
    pl,S=place(L,nodes,cnt,ecol,slack)
    colour=[];label=[];E=[];node={}
    for b in range(K):
        if blocks[b][2]:
            node[(b,0)]=node[(b,1)]=node[(b,2)]=len(colour); c=own[b]; colour.append(c); label.append(S[b][c]); continue
        w=words[b]; loc=B.oracle(w,pl[(b,0)],pl[(b,1)]); base=len(colour); i=0; prev=None; sp=[]; side=colA[b]
        for ch in w:
            v=base+i; colour.append(side); label.append(loc[i]+S[b][side]); i+=1
            if prev is not None: E.append((prev,v))
            prev=v; sp.append(v); l=int(ch)
            if l:
                m=base+i; colour.append(side^1); label.append(loc[i]+S[b][side^1]); i+=1; E.append((v,m))
                for _ in range(l-1): colour.append(side); label.append(loc[i]+S[b][side]); E.append((m,base+i)); i+=1
            side^=1
        assert i==len(loc); node[(b,0)]=sp[0]; node[(b,1)]=sp[-1]
    for a,ea,c,ec,_ in edges: E.append((node[(six.idx(blocks,a),ea)],node[(six.idx(blocks,c),ec)]))
    B.check(colour,label,E)
    E_=sum(abs(c[0]-c[1]) for c in cnt)
    return len(colour),E_,K
def run_real(seed,trees,H):
    rng=random.Random(seed); done=0; slack=[]; stats=[]; none=0; t0=time.time()
    while done<trees and time.time()-t0<540:
        e=rng.choice((6,10,16))
        K0={1:5,2:12,3:24}[H]
        need=8*K0+2*K0*(2*e+1)+20            # mu required by section 3 with this many blocks
        wmin=20*need
        def mk(h,w):
            if h==0: return ('e',rng.randrange(4*wmin,9*wmin))
            while True:
                X=mk(h-1,w*2 if H>2 else w); Y=mk(h-1 if rng.random()<.5 else 0,w)
                a,b=sorted((six.size(X),six.size(Y)))
                if b<=Fr(29,10)*a: return ('j',w,X,Y)
                if Y[0]=='e': Y=('e',rng.randrange(int(a if X[0]=='e' else six.size(X)/Fr(29,10))+1, int(six.size(X))+2))
                if max(six.size(X),six.size(Y))<=Fr(29,10)*min(six.size(X),six.size(Y)): return ('j',w,X,Y)
        N=mk(H,wmin)
        L=rough(N,rng,Fr(wmin,20),60)
        if L is None: none+=1; continue
        stats.append(build_real(L,rng,e,slack)); done+=1
        print(' H=%d n=%d E=%d K=%d'%((H,)+stats[-1]),flush=True)
    print('real H=%d: %d whole trees graceful alpha and checked (%d sizes with no rough labelling); n to %d, E to %d; smallest slack of a free end %d'%(H,done,none,max(s[0] for s in stats),max(s[1] for s in stats),min(slack)))
if __name__=='__main__':
    if sys.argv[1]=='control': CONTROL=True; run_int(int(sys.argv[2]),int(sys.argv[3]))
    elif sys.argv[1]=='int': run_int(int(sys.argv[2]),int(sys.argv[3]))
    else: run_real(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))

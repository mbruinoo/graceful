"""Test of the 40 clean states of anyletters.cpp (blocks <= 16 nodes) with separate code: start in each state, let two long words come, always move to a clean state
of the set by an explicit block found by search, and at the end check ALL places and sums from the definition.  usage: playtest.py SEED GAMES NODES"""
import sys,random,re
W={tuple(map(int,re.findall(r'\d+',l))) for l in open('anyletters_W16.lst')}
K=16
def piece(word,side,base):            # nodes (side, neighbours) of one strand; returns sides, edges, first, last
    sd=[];ed=[];prev=None;f=None
    for i,c in enumerate(word):
        v=base+len(sd); sd.append((side+i)%2); f=v if f is None else f
        if prev is not None: ed.append((prev,v))
        prev=v
        if c=='1': sd.append(1-sd[v-base]); ed.append((v,v+1))
        if c=='2': sd+= [1-sd[v-base],sd[v-base]]; ed+=[(v,v+1),(v+1,v+2)]
    return sd,ed,f,prev
def fill(x,y,s,fl,fr):                # places 0.. on both sides, inner sums 0..k-3, first nodes on fl, fr; end in W
    a,ea,f1,l1=piece(x,0,0); b,eb,f2,l2=piece(y,s,len(a)); sd=a+b; ed=ea+eb; k=len(sd); S=[sd.count(0),sd.count(1)]
    s2=(s+len(x)+len(y))%2; nb=[[] for _ in sd]
    for u,v in ed: nb[u].append(v); nb[v].append(u)
    if fl>=S[sd[f1]] or fr>=S[sd[f2]] or (sd[f1]==sd[f2] and fl==fr): return None
    pl=[None]*k; used=set(); occ=set(); cnt=[0]
    def put(v,p):
        if p<0 or p>=S[sd[v]] or (sd[v],p) in occ: return None
        new=[p+pl[u] for u in nb[v] if pl[u] is not None]
        if any(t>k-3 or t in used for t in new) or len(set(new))<len(new): return None
        pl[v]=p; occ.add((sd[v],p)); used.update(new); return new
    def un(v,new): occ.discard((sd[v],pl[v])); pl[v]=None; used.difference_update(new)
    def rec(t):
        cnt[0]+=1
        if cnt[0]>4000: return False
        while t in used: t+=1
        if t>k-3:
            return None not in pl and (s2,S[sd[l1]]-1-pl[l1],S[sd[l2]]-1-pl[l2]) in W
        c=[]
        for u,v in ed:
            for p,q in((u,v),(v,u)):
                if pl[p] is not None and pl[q] is None: c.append((q,t-pl[p],None,None))
            if pl[u] is None and pl[v] is None: c+=[(u,i,v,t-i) for i in range(t+1)]
        random.shuffle(c)
        for u,i,v,j in c:
            n=put(u,i)
            if n is None: continue
            if v is None:
                if rec(t+1): return True
            else:
                m=put(v,j)
                if m is not None:
                    if rec(t+1): return True
                    un(v,m)
            un(u,n)
            if cnt[0]>4000: return False
        return False
    if put(f1,fl) is None or put(f2,fr) is None: return None
    return (sd,ed,pl,l1,l2,f1,f2,S,s2) if rec(0) else None
nn=lambda w:sum(1+int(c) for c in w)
def word(rng,n):
    m=rng.randrange(8)
    if m<5:
        p=rng.choice(['001','01','02','1','2','012','0012','002','0102','00102','12','112','0011','10','20','100','010','200','022','212']); w=(p*n)
        w=w[rng.randrange(len(p)):]
    else: w=''.join(rng.choice('012') for _ in range(n))
    while '000' in w: w=w.replace('000','00'+rng.choice('12'))
    return w[:n]
def game(rng,st,N):
    s,dl,dr=st; U,V=word(rng,N),word(rng,N); a=[10,10]   # any count on each side of what is below
    oL=(0,a[0]-1-dl); sR=(0+s)%2; oR=(sR,a[sR]-1-dr)      # open nodes; next left node goes on the other side
    if oL==oR: return None
    places=set(); sums=[]; i=j=0; base=sum(a)-2; tot=0
    while tot<N:
        opts=[(nn(U[i:i+x])+nn(V[j:j+y]),x,y) for x in range(1,K) for y in range(1,K)]
        opts=sorted(o for o in opts if o[0]<=K); r=None
        for _ in range(6):
            for k,x,y in opts:
                for fl,fr,o in((dl-1,dr,0),(dl,dr-1,1)):
                    if fl<0 or fr<0: continue
                    r=fill(U[i:i+x],V[j:j+y],s,fl,fr)
                    if r: break
                if r: break
            if r: break
        if not r: print('STUCK',(s,dl,dr),U[i:i+12],V[j:j+12]); return False
        sd,ed,pl,l1,l2,f1,f2,S,s2=r; L0=1-oL[0]            # real side of block side 0
        real=lambda v:((sd[v]+L0)%2, a[(sd[v]+L0)%2]+pl[v])
        for v in range(len(sd)):
            if real(v) in places: return False
            places.add(real(v))
        if real(f1)[0]==oL[0] or real(f2)[0]==oR[0]: print('side'); return False
        sums+=[oL[1]+real(f1)[1],oR[1]+real(f2)[1]]+[real(u)[1]+real(v)[1] for u,v in ed]
        oL,oR=real(l1),real(l2); a=[a[z]+S[(z-L0)%2] for z in(0,1)]; tot+=len(sd); i+=x; j+=y; s,dl,dr=s2,a[oL[0]]-1-oL[1],a[oR[0]]-1-oR[1]
        if (s,dl,dr) not in W or (oL[0]!=oR[0])!=bool(s): print('state'); return False
    return sorted(sums)==list(range(base,base+tot)) and len(places)==tot and all((z,p) in places for z in(0,1) for p in range(10,a[z]))
rng=random.Random(int(sys.argv[1])); random.seed(int(sys.argv[1])); ok=bad=0; sts=sorted(W)
import time; T=time.time()
for g in range(int(sys.argv[2])):
    if time.time()-T>75: break
    r=game(rng,sts[(g+int(sys.argv[1])*13)%len(sts)],int(sys.argv[3]))
    if r: ok+=1
    elif r is False: bad+=1
print('games kept going and checked',ok,'failed',bad)

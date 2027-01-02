#!/usr/bin/env python3
# Referee A's own builder of Theorems 1 and 2 of notes/zero_one_pile.md, written from the page.
# Lemma 1 is replaced by plain pairs/halves/paths with random huge numbers (small rests, huge N), so this
# tests the case lists and identities, not Lemma 1.  Every labelling is checked from its edges.
# usage: build.py t1 NMAX | t2 NMAX | rand1 COUNT SEED | rand2 COUNT SEED
import sys,random,re,os,collections,itertools
HERE=os.path.dirname(os.path.abspath(__file__))
R=1<<40                      # "round"
class Fail(Exception): pass
class Stop(Exception):       # case the page says is not covered
    pass
def even(T,x): return len(T[x])%2==0 and all(even(T,c) for c in T[x])
def oddat(T,x,d=0):
    r=[(d,x)] if len(T[x])%2 else []
    for c in T[x]: r+=oddat(T,c,d+1)
    return r
def deep(T,x): return any(d>=2 for d,_ in oddat(T,x))
def rnd(lo,hi,m=R):
    lo,hi=int(lo),int(hi); k=random.randrange(lo//m+1,hi//m); return k*m

class B:
    def __init__(s,T,par,N): s.T,s.par,s.N=T,par,N; s.f={}
    def put(s,x,val):
        if x in s.f: raise Fail('twice %d'%x)
        s.f[x]=val
    # even branches below node x numbered h: pairs
    def pairs(s,kids,h):
        if len(kids)%2: raise Fail('odd pairs')
        for a,b in zip(kids[::2],kids[1::2]):
            y=random.randrange(h//5,2*h//5); s.put(a,y); s.put(b,h-y); s.even(a); s.even(b)
    def even(s,x):
        if not even(s.T,x): raise Fail('not even')
        s.pairs(s.T[x],s.f[x])
    # plain self-paid numbering below x (number h>0); special = {m: absorber record}
    def paid(s,x,h,special):
        kids=[c for c in s.T[x] if c not in special]
        for m in s.T[x]:
            if m in special: special[m](h)
        if len(kids)%2:
            c=kids.pop()
            if h%2: raise Fail('half of odd')
            s.put(c,h//2); s.paid(c,h//2,special)
        for a,b in zip(kids[::2],kids[1::2]):
            y=rnd(h//4,h//2-R) if h>8*R else random.randrange(h//5,2*h//5)
            s.put(a,y); s.put(b,h-y); s.paid(a,y,special); s.paid(b,h-y,special)
    # shallow content: reduce branch y.  returns (kind, kept, groups); kind in E,L,P,X (content of y: 0,1,P,2)
    def content(s,kids):
        E=[];L=[]
        for c in kids:
            k=s.red(c)
            if k=='E': E.append(c)
            elif k=='L': L.append(c)
            else: pass
        others=[c for c in kids if s.info[c][0] in 'PX']
        groups=[('single',c) for c in others]      # path of three / node with two legs close alone
        while len(E)>=2: groups.append(('EE',E.pop(),E.pop()))
        while E and L: groups.append(('EL',E.pop(),L.pop()))
        while len(L)>=3: groups.append(('LLL',L.pop(),L.pop(),L.pop()))
        left=[]
        if E: left=[E.pop()]; c='1'
        elif len(L)==1: left=L; c='P'
        elif len(L)==2: left=L; c='2'
        else: c='0'
        return c,left,groups
    def red(s,y):
        c,left,groups=s.content(s.T[y])
        s.info[y]=({'0':'E','1':'L','P':'P','2':'X'}[c],left,groups)
        return s.info[y][0]
    # finish the inside of a node y (number h known) whose own closed groups are still unnumbered
    def inside(s,y):
        kind,left,groups=s.info[y]; h=s.f[y]
        s.groups(groups,h)
    def fin(s,y):   # y numbered, y of kind E: everything below is closed under y
        if s.info[y][0]!='E': raise Fail('fin kind')
        s.inside(y)
    def leg(s,a,bnum):      # a numbered; its kept even kid gets bnum
        kind,left,groups=s.info[a]
        if kind!='L': raise Fail('leg kind')
        s.inside(a); b=left[0]; s.put(b,bnum); s.fin(b)
    def groups(s,groups,h):
        rr=lambda a,b:random.randrange(int(h*a),int(h*b))//16*16
        for g in groups:
            if g[0]=='EE':
                y=rr(.2,.4); s.put(g[1],y); s.put(g[2],h-y); s.fin(g[1]); s.fin(g[2])
            elif g[0]=='EL':
                y=rr(.2,.4); s.put(g[1],h-y); s.fin(g[1]); s.put(g[2],y); s.leg(g[2],y//2)
            elif g[0]=='LLL':
                a1=rr(.15,.2); a2=rr(.25,.3); a3=h-a1-a2
                for a,v,b in ((g[1],a1,h-a3),(g[2],a2,h-a1),(g[3],a3,h-a2)): s.put(a,v); s.leg(a,b)
            else:
                x=g[1]; kind=s.info[x][0]
                if kind=='P':
                    v=rr(.13,.24); s.put(x,v); s.inside(x); a=s.info[x][1][0]; s.put(a,h-v); s.leg(a,h-2*v)
                else:
                    v=rr(.13,.19); s.put(x,v); s.inside(x); a1,a2=s.info[x][1]; s.put(a1,h-v); s.leg(a1,h-2*v); s.put(a2,v//2); s.leg(a2,v//4)
    def check(s,r,v):
        N,T,f=s.N,s.T,s.f
        if len(f)!=len(T): raise Fail('unnumbered %d'%(len(T)-len(f)))
        pos=[];neg=[];L=[]
        for x,val in f.items():
            if x==0:
                if val: raise Fail('p')
                continue
            (pos if val>0 else neg).append(val)
        for x in f:
            for c in T[x]: L.append(abs(f[c]-f[x]))
        if sorted(neg)!=list(range(-r,0)): raise Fail('neg %s'%neg)
        if len(set(pos))!=len(pos) or len(set(L))!=len(L): raise Fail('repeat')
        if max(L)>N or max(pos)>N-r or 0 in L or 0 in pos: raise Fail('range')
        top=set(range(N-r+1,N+1))
        if set(L)!=set(pos)|top or set(pos)&top: raise Fail('sets differ %s'%sorted(set(L)^(set(pos)|top)))
        if v is not None and f[v]!=N-r and f[v]!=-r: raise Fail('v not at end')

# ---- heads: Lemmas 3,4,5 -------------------------------------------------------------
def deepest_odd(T,y):
    d,w=max(oddat(T,y)); return d,w
def lemma3(s,z,G,u,m,w,special_record):
    """returns callback numbering m given u's number"""
    T=s.T
    def cb(unum,zz=None):
        if zz is None:
            zz=rnd(s.N//20,s.N//10)-unum%R
            s.put(z,zz); special_record(zz)
        mm=zz+unum; s.put(m,mm); s.put(w,G-zz)
        kids=list(T[w]); l=kids.pop(); s.put(l,G-2*zz-unum)
        s.pairs(kids,G-zz); s.pairs(T[l],G-2*zz-unum)
        s.paid_rest(m,w,mm)
    return cb
def _paid_rest(s,m,w,mm):
    saved=s.T[m]; s.T[m]=[c for c in saved if c!=w]; s.paid(m,mm,{}); s.T[m]=saved
B.paid_rest=_paid_rest
def paid_absorb(s,x,h,recs):
    """recs: {m: function(unum)}"""
    special={}
    class D(dict): pass
    def walk(x,h):
        allk=s.T[x]; kids=[c for c in allk if c not in recs]
        for c in allk:
            if c in recs: recs[c](h)
        if len(kids)%2:
            c=kids.pop(); s.put(c,h//2); walk(c,h//2)
        for a,b in zip(kids[::2],kids[1::2]):
            y=rnd(h//4,h//2-R) if h>8*R else random.randrange(h//5,2*h//5)
            s.put(a,y); s.put(b,h-y); walk(a,y); walk(b,h-y)
    walk(x,h)
def whole_A(s,A,y,z,G,zsupplied):
    """number branch A with root number y, paying single z (z==A means A pays for its own root)"""
    T=s.T; d,w=deepest_odd(T,A); m=s.par[w]; u=s.par[m]
    s.put(A,y)
    if u==A and z==A and (len(T[m])%2==0):   # the special case of Lemma 3
        mm=random.randrange(y+y//4,2*y-y//4)//16*16; s.put(m,mm)
        kids=[c for c in T[m] if c!=w]; e=kids.pop(); s.put(e,mm-y)
        s.put(w,G-y); wk=list(T[w]); l=wk.pop(); s.put(l,G-y-mm)
        s.pairs(wk,G-y); s.pairs(T[l],G-y-mm); saved=T[m]; T[m]=kids; s.paid(m,mm,{}); T[m]=saved
        saved=T[e]; s.paid(e,mm-y,{})
        paid_absorb(s,A,y,{m:lambda un:None}); return
    zz=y if z==A else zsupplied
    def cb(unum):
        mm=zz+unum; s.put(m,mm); s.put(w,G-zz); wk=list(T[w]); l=wk.pop(); s.put(l,G-2*zz-unum)
        s.pairs(wk,G-zz); s.pairs(T[l],G-2*zz-unum); s.paid_rest(m,w,mm)
    paid_absorb(s,A,y,{m:cb})
def open_head(s,y_list,G):
    c,left,groups=s.content(y_list)
    return c,left,groups
def single_of(s,c,left,G):
    """Lemma 5: number all but one single; returns (z node, head of z, setter, finisher(z value))"""
    if c=='1':
        z=left[0]; return z,G,lambda zz:(s.put(z,zz) if z not in s.f else None, s.fin(z))
    if c=='P':
        a=left[0]
        def fin(zz):
            if a not in s.f: s.put(a,zz)
            s.leg(a,zz//2)
        return a,G,fin
    a1,a2=left; v1=rnd(s.N//30,s.N//20); v1+= 0
    s.put(a1,v1); s.leg(a1,v1//2); s.put(a2,G-v1); s.inside(a2); b2=s.info[a2][1][0]
    def fin(zz):
        if b2 not in s.f: s.put(b2,zz)
        s.fin(b2)
    return b2,G-v1,fin
def lemma4(s,branches,G):
    T=s.T
    deeps=[y for y in branches if deep(T,y)]
    A,rest=deeps[0],deeps[1:]
    for D_ in rest: whole_A(s,D_,rnd(G//20,G//10),D_,G,None)
    shallow=[y for y in branches if not deep(T,y)]
    c,left,groups=s.content(shallow); s.groups(groups,G)
    y=rnd(G//20,G//10)
    if c=='0': whole_A(s,A,y,A,G,None)
    elif c=='1':
        e=left[0]; s.put(e,G-y); s.fin(e); s.put(A,y); s.paid(A,y,{})
    elif c=='P':
        a=left[0]; s.put(a,G-y); z=rnd(s.N//20,s.N//10)
        # z + u round: u is round here (all paid numbers stay even), fix z round
        s.inside(a); b=s.info[a][1][0]; s.put(b,z); s.fin(b)
        whole_A(s,A,y,b,a_num(s,a),z)
    else:
        a1,a2=left
        y=rnd(3*G//10,4*G//10); v1=G-2*y; s.put(a1,v1); s.leg(a1,(G+v1)//2); s.put(a2,G-v1); s.inside(a2); b2=s.info[a2][1][0]
        z=rnd(s.N//20,s.N//10); s.put(b2,z); s.fin(b2)
        whole_A(s,A,y,b2,G-v1,z)
def a_num(s,a): return s.f[a]

def absorbers(T,par,roots):
    """independent absorbers (u,m,w) in the branches at p with the given roots"""
    cand=[]
    def walk(x,d):
        if len(T[x])%2 and d>=3 and all(dd==0 for dd,_ in oddat(T,x)): cand.append((par[par[x]],par[x],x))
        for c in T[x]: walk(c,d+1)
    for r in roots: walk(r,1)
    cand.sort(key=lambda t:t[2])
    best=[]
    for u,m,w in cand:
        if any(m==m2 or m==u2 or u==m2 for u2,m2,_ in best): continue
        best.append((u,m,w))
    return best

# ---- Theorem 2 ------------------------------------------------------------------------
def thm2(T,par,v,N):
    way=[v]
    while way[-1]: way.append(par[way[-1]])
    way.reverse(); L=len(way)-1; s=B(T,par,N); s.info={}
    r=L//2; bottom=[way[2*i] for i in range(1,r+1)]
    order=[way[1]]
    for i,q in enumerate(bottom,1):
        nxt=way[2*i+1] if 2*i+1<=L else None
        kids=[c for c in T[q] if c!=nxt]
        order+=kids+([nxt] if nxt is not None else [])
    t0=len(order); s.put(0,0)
    for i,q in enumerate(bottom,1): s.put(q,-i)
    for k,x in enumerate(order): s.put(x,N-r-t0+1+k)
    openh=[]
    for x in order:
        br=[c for c in T[x] if c not in way]
        G=s.f[x]
        if not br: continue
        if any(deep(T,y) for y in br): lemma4(s,br,G); continue
        c,left,groups=s.content(br); s.groups(groups,G)
        if c!='0': openh.append((c,left,G))
    proots=[c for c in T[0] if c!=way[1]]
    ab=absorbers(T,par,proots)
    if len(ab)<len(openh): raise Stop()
    singles=[single_of(s,c,left,G) for c,left,G in openh]
    recs={}
    for (u,m,w),(z,G,fin) in zip(ab,singles):
        def cb(unum,m=m,w=w,z=z,G=G,fin=fin):
            zz=rnd(N//20,N//10)-unum%R
            if zz%2: raise Fail('z odd')
            fin(zz); mm=zz+unum; s.put(m,mm); s.put(w,G-zz); wk=list(T[w]); l=wk.pop(); s.put(l,G-2*zz-unum)
            s.pairs(wk,G-zz); s.pairs(T[l],G-2*zz-unum); s.paid_rest(m,w,mm)
            if unum>N//4: raise Fail('u>N/4')
        recs[m]=cb
    for c in proots:
        y=rnd(2**200,2**201); s.put(c,y); paid_absorb(s,c,y,recs)
    s.check(r,v)
    return len(openh)

# ---- Theorem 1 ------------------------------------------------------------------------
def parse_rows():
    rows=[]
    for line in open(os.path.join(HERE,'../../../../notes/proofs/theoremZ_B.md')):
        m=re.match(r'\| R(\d+) \|',line)
        if not m: continue
        c=[t.strip() for t in line.split('|')[1:-1]]
        cls,shape,nums,wit,res=c[1],c[2].strip('`'),c[3],c[5],c[6]
        tk=re.findall(r'[a-z]\d?|\(|\)',shape)
        def kids(i):
            out=[]
            while i<len(tk) and tk[i]!=')':
                name=tk[i];i+=1;sub=[]
                if i<len(tk) and tk[i]=='(': sub,i=kids(i+1); i+=1
                out.append((name,sub))
            return out,i
        forest,_=kids(0)
        forest=[q for nm,sub in forest for q in (sub if nm=='p' else [(nm,sub)])]
        ex={}
        for part in nums.split(','):
            k,e=part.split('=',1); ex[k.strip()]=e.strip().replace('·','*')
        w={}
        for part in wit.split(','):
            k,e=part.split('=');a,b=e.strip().split('/');w[k.strip()]=(int(a),int(b))
        rows.append((int(m.group(1)),cls.split(';')[0],forest,ex,w))
    return rows
ROWS=parse_rows()
def row_ok_class(cls,N):
    return N%2==1 if cls=='odd' else N%4==2
def try_row(T,par,v,N,row):
    rid,cls,forest,ex,wit=row
    s=B(T,par,N); s.info={}
    for x in range(len(T)): 
        if x not in s.info and x!=0: s.red(x)
    # parameters
    for _ in range(40):
        env={'N':N}
        for k,(a,b) in wit.items():
            base=N*a//b; env[k]=base//1152*1152+random.randrange(1152)  if False else None
        vals=None
        for trial in range(3000):
            for k,(a,b) in wit.items(): env[k]=N*a//b+random.randrange(-2000,2000)
            pend=dict(ex); ok=True
            while pend and ok:
                prog=False
                for k,e in list(pend.items()):
                    try: names=re.findall(r'[a-zN]\d?',e)
                    except: names=[]
                    if all(n in env for n in names):
                        # exact evaluation
                        from fractions import Fraction
                        val=eval(re.sub(r'([a-zN]\d?)',r'Fraction(env["\1"])',e))
                        if val.denominator!=1: ok=False;break
                        env[k]=int(val);del pend[k];prog=True
                if not prog: break
            if ok and not pend: vals=env;break
        if vals: break
    if not vals: raise Fail('no residues R%d'%rid)
    env=vals
    # embed the row shape
    def kind_leftover_closed(kids):
        c,left,groups=s.content(kids); return c=='0'
    def match(knodes,tkids,at_p):
        if not knodes: 
            if at_p or kind_leftover_closed(tkids): yield []
            return
        (name,sub),restk=knodes[0],knodes[1:]
        for c in tkids:
            if name=='v' and c!=v: continue
            if name!='v' and c==v: continue
            for m1 in match(sub,s.T[c],False):
                for m2 in match(restk,[d for d in tkids if d!=c],at_p):
                    yield [(name,c,m1,[d for d in s.T[c] if d not in [q[1] for q in m1]])]+m2
    for emb in match(forest,s.T[0],True):
        s.f={}; s.put(0,0); s.put(v,N)
        def assign(lst):
            for name,c,sub,extra in lst:
                if name!='v': s.put(c,env[name])
                assign(sub)
                h=s.f[c]; cc,left,groups=s.content(extra); s.groups(groups,h)
        assign(emb)
        used=set(q[1] for q in emb)
        for c in s.T[0]:
            if c not in used:
                y=rnd(2**200,2**201); s.put(c,y); s.paid(c,y,{})
        s.check(0,None)
        return True
    return False

def b1(T,par,v,N):
    """section 4 B1 of Theorem Z with even branches; all non-p, non-v nodes even, v has no leaf kid"""
    s=B(T,par,N); s.info={}; s.put(0,0)
    M=N-2; s.put(v,M+1); vk=T[v]
    others=[c for c in T[0] if c!=v]
    e=None
    nonleaf_p=[c for c in others if T[c]]
    if len(vk)>=3 or nonleaf_p:
        c=vk[0]; s.put(c,-1); ck=T[c]; t=len(ck)//2
        y=random.randrange(int(.55*M),int(.65*M)); x=random.randrange(int(.1*M),int(.15*M)); w=y-x-t
        rest=[d for d in vk if d!=c]
        if nonleaf_p: e=nonleaf_p[0]; s.put(e,y)
        else:
            e=rest[0]; partner=rest[1]; rest=rest[2:]; s.put(e,y); s.put(partner,M+1-y); s.even(partner)
        for i in range(t): s.put(ck[i],x+i); s.put(ck[t+i],w+i)
        for d in ck: s.even(d)
        ek=list(T[e]); a,b=ek.pop(),ek.pop(); s.put(a,x+t); s.put(b,w+t); s.even(a); s.even(b); s.pairs(ek,y)
        s.pairs(rest,M+1)
        pp=[d for d in others if d!=e]
    else:
        c=vk[0]; s.put(c,-1); ck=T[c]; t=len(ck)//2
        gs=[g for g in ck if T[g]]
        if not gs: raise Stop()
        g=gs[0]; gn=random.randrange(int(.3*M),int(.4*M)); s.put(g,gn)
        f1,f2=sorted(T[g][:2],key=lambda q:-len(T[q]))
        s.put(f1,gn+t); s.put(f2,t)
        nums=[q for q in range(gn-t,gn+t) if q!=gn]
        for d,q in zip([d for d in ck if d!=g],nums): s.put(d,q); s.even(d)
        s.pairs([d for d in T[g] if d not in (f1,f2)],gn)
        h=gn+t; fk=list(T[f1]); fk2=list(T[f2])
        while fk2:
            a,b=fk2.pop(),fk2.pop(); c1,c2=fk.pop(),fk.pop(); z=random.randrange(int(.1*M),int(.15*M))
            for node,val in ((a,z),(b,h-z+t),(c1,z-t),(c2,h-z)): s.put(node,val); s.even(node)
        s.pairs(fk,h)
        pp=others
    for d in pp: y=rnd(2**200,2**201); s.put(d,y); s.paid(d,y,{})
    # numbers -1..N-1 with v on N-1
    s.check(1,v)

def thm1(T,par,v,N,stats):
    # peel leaf children of v
    j=[c for c in T[v] if not T[c]]
    T=[[c for c in k if not (x==v and c in j)] for x,k in enumerate(T)]
    n0=N-len(j); keep=[x for x in range(len(T)) if x not in j]
    idx={x:i for i,x in enumerate(keep)}
    T=[[idx[c] for c in T[x]] for x in keep]; par=[None if x==0 else idx[par[x]] for x in keep]; v=idx[v]; N=n0
    def isDa(): return len(T[v])==1 and T[v] and T[T[v][0]] and all(not T[g] for g in T[T[v][0]]) and all(not T[c] for c in T[0] if c!=v)
    if j and isDa(): stats['peel-special']+=1; return
    s=B(T,par,N); s.info={}
    def finish_p(skip,absorb=None):
        for c in T[0]:
            if c!=v and c not in skip:
                y=rnd(2**200,2**201); s.put(c,y); paid_absorb(s,c,y,absorb or {})
    s.put(0,0)
    br=T[v]
    if br and any(deep(T,y) for y in br):
        s.put(v,N); lemma4(s,br,N); finish_p([]); s.check(0,v); stats['lemma4']+=1; return
    c,left,groups=s.content(br)
    if c=='0' or (c=='1' and N%2==0) or (c=='P' and N%4==0) or (c=='2' and N%2==0):
        s.put(v,N); s.groups(groups,N)
        if c=='1': s.put(left[0],N//2); s.fin(left[0])
        if c=='P': s.put(left[0],N//2); s.leg(left[0],N//4)
        if c=='2':
            y=random.randrange(N//10,N//5)//2*2; a,b=left; s.put(a,y); s.leg(a,y//2); s.put(b,N-y); s.leg(b,(N-y)//2)
        finish_p([]); s.check(0,v); stats['direct']+=1; return
    proots=[q for q in T[0] if q!=v]
    ab=absorbers(T,par,proots)
    if ab:
        s.put(v,N); s.groups(groups,N)
        z,G,fin=single_of(s,c,left,N); u,m,w=ab[0]
        def cb(unum):
            zz=rnd(N//20,N//10)-unum%R
            fin(zz); mm=zz+unum; s.put(m,mm); s.put(w,G-zz); wk=list(T[w]); l=wk.pop(); s.put(l,G-2*zz-unum)
            s.pairs(wk,G-zz); s.pairs(T[l],G-2*zz-unum); s.paid_rest(m,w,mm)
        finish_p([],{m:cb}); s.check(0,v); stats['absorber']+=1; return
    # kernels
    for row in ROWS:
        if row_ok_class(row[1],N) and try_row(T,par,v,N,row): stats['row']+=1; return
    if N%2==1:
        if all(len(T[x])%2==0 for x in range(1,len(T)) if x!=v) and c=='1' and len(T[v])%2==1:
            if isDa(): stats['exception']+=1; return
            b1(T,par,v,N); stats['B1']+=1; return
        # B3 bare legs
        if len(T[v])==2 and all(len(T[a])==1 and not T[T[a][0]] for a in T[v]) and all(not T[q] for q in proots):
            a,b=T[v]; M=N-2; s.f={}; s.put(0,0); s.put(v,M+1); s.put(a,-1); s.put(T[a][0],M-1); s.put(b,M); s.put(T[b][0],1)
            for q in proots: y=rnd(2**200,2**201); s.put(q,y)
            s.check(1,v); stats['B3']+=1; return
    if isDa(): stats['exception']+=1; return
    raise Fail('no case: N%%4=%d content %s'%(N%4,c))

def from_par(parl):
    par=[None]+parl; T=[[] for _ in par]
    for i in range(1,len(par)): T[par[i]].append(i)
    return T,par
def dist(par,v):
    d=0
    while v: v=par[v];d+=1
    return d
def show(par,v,N): return 'par=%s v=%d N=%d'%(par[1:],v,N)
def run(cases,which):
    stats=collections.Counter(); bad=collections.Counter(); ex={}
    for T,par,v in cases:
        L=dist(par,v)
        if (which==1)!=(L==1) or not T[v]: continue
        base=10**90
        for k in ([0,1,2,3] if which==1 else [0,1,2,3,5,7]):
            N=base+k
            try:
                if which==1: thm1(T,par,v,N,stats)
                else: stats['opened %d'%min(thm2(T,par,v,N),4)]+=1
            except Stop: stats['too few absorbers' if which==2 else 'stop']+=1
            except (Fail,RecursionError,ValueError,KeyError,IndexError) as e:
                key=re.sub(r'[-0-9]{6,}','#',str(e))[:12]+type(e).__name__; bad[key]+=1
                if os.environ.get('TB'):
                    import traceback; traceback.print_exc(); print(show(par,v,N)); sys.exit()
                ex.setdefault(key,show(par,v,N))
    print(dict(sorted(stats.items()))); print('failures',dict(bad))
    for k,val in ex.items(): print('  ',k,val)
def gen_cases(nmax):
    import subprocess
    src=open(os.path.join(HERE,'gen.py')).read().replace("        if any(len(adj[w])==1 for w in adj[0]): continue","        pass")
    out=subprocess.run([sys.executable,'-c',src,'3',str(nmax)],capture_output=True,text=True).stdout
    for line in out.split('\n'):
        if not line: continue
        a=list(map(int,line.split())); T,par=from_par(a[2:]); yield T,par,a[1]
def rand_cases(count,seed):
    rg=random.Random(seed)
    for _ in range(count):
        par=[None]
        def add(p): par.append(p); return len(par)-1
        def evenb(p,d=0):
            x=add(p)
            if d<2 and rg.random()<.25:
                for _ in range(rg.choice([2,2,4])): evenb(x,d+1)
        def leg(p):
            x=add(p)
            for _ in range(rg.choice([1,1,1,3])): evenb(x,1)
        def shallow(p):
            k=rg.random()
            if k<.35: evenb(p)
            elif k<.65: leg(p)
            else:
                x=add(p)
                for _ in range(rg.randrange(0,4)): evenb(x,1)
                for _ in range(rg.randrange(0,4)): leg(x)
        def deepb(p,d):
            x=add(p)
            for _ in range(rg.choice([0,1,1,2,3]) if d<4 else 0): deepb(x,d+1)
        way=0; L=1 if mode==1 else rg.choice([2,2,3,4,5,7])
        for i in range(L): way=add(way)
        v=way
        for _ in range(rg.choice([1,1,2,3,4])): (shallow if rg.random()<.9 else lambda p:deepb(p,0))(v)
        x=way
        while mode==2 and par[x]!=0:
            x=par[x]
            for _ in range(rg.choice([0,0,0,1,2])): (shallow if rg.random()<.85 else lambda p:deepb(p,0))(x)
        for _ in range(rg.choice([0,0,1,1,2,3])):
            if rg.random()<.8: shallow(0)
            else: deepb(0,0)
        if mode==2:
            for _ in range(rg.choice([0,1,3,6,10])):
                a=0
                for i in range(4): a=add(a)
        T=[[] for _ in par]
        for i in range(1,len(par)): T[par[i]].append(i)
        yield T,par,v
random.seed(7); sys.setrecursionlimit(10000)
cmd=sys.argv[1]
mode=int(cmd[-1])
run(gen_cases(int(sys.argv[2])) if cmd in('t1','t2') else rand_cases(int(sys.argv[2]),int(sys.argv[3])),mode)

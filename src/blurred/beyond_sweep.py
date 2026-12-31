"""BEYOND.md section 4: longest-first sweep for forests in which every finished node has 1 or cap neighbours (a leaf only next to an inner node).
Place z = N - length. An edge of place z joins low x and high z-x.  Every number must be finished by the time z = x/(1/2-k).
Prints, for each run, how far it came and the oldest unfinished number divided by z (a caterpillar zigzag has .5; the wanted fronts have a constant below .5)."""
import random,sys
def sweep(Z,cap,k,seed,slack=.03,new=True):
    R=random.Random(seed);deg=[[0]*(Z+1),[0]*(Z+1)];leaf=[[0]*(Z+1),[0]*(Z+1)]
    par={};edges=[]
    def root(a):
        while par.setdefault(a,a)!=a: par[a]=par[par[a]];a=par[a]
        return a
    lo=.5-k;first=[0,0];mn=1;pieces=0;holes=0
    fin=lambda s,x:deg[s][x]==cap or leaf[s][x]
    def ok(x,y):           # may low x, high y be joined, and as what: returns list of (leaf low?, leaf high?)
        a,b=deg[0][x],deg[1][y]
        if leaf[0][x] or leaf[1][y] or a>=cap or b>=cap: return []
        if a and b and root((0,x))==root((1,y)): return []
        o=[]
        if a and b: o=[(0,0)]
        elif a: o=[(0,1),(0,0)]
        elif b: o=[(1,0),(0,0)]
        elif new: o=[(0,1),(1,0),(0,0)]
        return o
    share=[0,0]            # leaves, inner nodes so far
    def put(x,y,t):
        edges.append((x,y))
        for s,v,l in((0,x,t[0]),(1,y,t[1])):
            if deg[s][v]==0: share[0 if l else 1]+=1
            deg[s][v]+=1;leaf[s][v]=l
        par[root((0,x))]=root((1,y))
    put(0,0,(0,0))
    for z in range(1,Z):
        for s in(0,1):
            while fin(s,first[s]): first[s]+=1
        cand=[]
        for s in(0,1):     # urgent numbers first
            x=first[s]
            while x<=(lo+slack)*z:
                if not fin(s,x): cand.append((x-(cap-deg[s][x])*0.5*slack*z*(deg[s][x]>0),s,x))
                x+=1
        cand.sort();ch=None
        # leaves wanted: a tree with inner degree cap has (cap-2)/(cap-1) leaves
        want=(cap-2)/(cap-1)
        def pick(o):
            L=[t for t in o if t!=(0,0)];I=[t for t in o if t==(0,0)]
            return R.choice(L) if L and (not I or share[0]<want*(sum(share)+1)) else I[0]
        for _,s,x in cand:
            y=z-x
            if y<0 or y>(1-lo)*z+1: continue
            o=ok(x,y) if s==0 else ok(y,x)
            # an old free number is best used up as a leaf
            if o:
                l=[t for t in o if t[s]] if deg[s][x]==0 else []
                ch=(x,y) if s==0 else (y,x);t=l[0] if l else pick(o);break
        if ch is None:
            a,b=int(lo*z)+1,int((1-lo)*z)
            for _ in range(60):
                x=R.randint(a,max(a,b));y=z-x
                if y<0: continue
                o=ok(x,y)
                if o: ch=(x,y);t=pick(o);break
        if ch is None:
            O=[(x,z-x) for x in range(z+1) if ok(x,z-x)]
            if not O: return z,None
            ch=min(O,key=lambda p:min(p));t=pick(ok(*ch))
        put(*ch,t)
        if z>Z//2: mn=min(mn,first[0]/z,first[1]/z)
    comp=len({root(a) for a in list(par)})
    # check from the definition: places 0..Z-1 once each; finished numbers have 1 or cap edges; no cycle (union-find above)
    assert sorted(x+y for x,y in edges)==list(range(Z))
    for s in(0,1):
        c={}
        for e in edges: c[e[s]]=c.get(e[s],0)+1
        assert all(c.get(x,0) in(1,cap) for x in range(first[s])) and max(c.values())<=cap
    sweep.edges=edges
    return Z,round(mn,3),comp,round(share[0]/sum(share),3)
if __name__=='__main__':
    for cap in(3,4,2):
        for k in(.05,.1,.15):
            print('inner nodes with',cap,'neighbours, half-width',k,': (places, oldest unfinished number / z, pieces, share of leaves)',[sweep(6000,cap,k,q) for q in range(4)],flush=True)

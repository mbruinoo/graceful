"""Reader B, INNER: the layout table of notes/proofs/inner_25dec.md, section 3, once. Used with linear forms by verify.py and with numbers by test_table.py and follow.py.
A piece is a pair [nodes on R, nodes on O]; sides are 0 = R, 1 = O; every condition means "this number is >= 0".
STACK: pieces from low to high. JOINT (left piece, right piece, level): the edge between the last step of the left and the first step of the right piece gets the sum
(all nodes of the lowest `level` pieces) - 1. Everything else follows from that (section 2, Stacking Lemma); test_table.py checks that the conditions suffice."""
ORDER=dict(U='XBY',I='XMBY',S='XBMY',L0='XBMY',L1='XBMY',L2='XBMNY',L4='XBMNY',L6='XBMNY',L7='XBMNY',W='XMBNY',R2='XMBNY')
STACK=dict(U='BXY',I='MBXY',S='XMBY',L0='MBXY',L1='MXBY',L2='NXBMY',L4='NMXBY',L6='NMBXY',L7='NXMBY',W='NXBMY',R2='XNBMY')
LEVEL=dict(U=(1,2),I=(2,1,3),S=(1,2,3),L0=(2,1,3),L1=(2,1,3),L2=(2,3,1,4),L4=(3,2,1,4),L6=(3,2,1,4),L7=(2,3,1,4),W=(2,3,1,4),R2=(1,3,2,4))
def long(m): return m[0]-18
def end(p): return p[0]-13
def plus(*ps): return [sum((p[s] for p in ps[1:]),ps[0][s]) for s in (0,1)]
def finish(how,q,D,m,mu,u,y):
    """last long piece; first step on side q asked for depth D (how d, p) or 0 and 1 (how e); u = pieces between it and Y in height"""
    for l in (0,1):
        o=1-l
        if 'e' in how: yield 'e%d'%l,[long(m),end(y),m[l]-2-(mu+1),y[o]-1-(mu+1+u[l])]
        if 'd' in how: yield 'd%d'%l,[long(m),end(y),D-mu,m[q]-2-D,y[o]-1-(1+u[l])]
        if 'p' in how: yield 'p%d'%l,[long(m),end(y),D-1,m[q]-1-mu-D,y[o]-1-(m[l]-1+u[l])]
def window(lo,hi,a,b): return [hi-lo-1,b-a-1,hi-a-1,b-lo-1]          # two consecutive whole numbers in both [lo,hi] and [a,b]
def options(lay,P,z,mu,k01):
    """P: pieces by name; z[s]: a place or depth inside B on side s, not chosen; mu: threshold of a piece; k01: 0 or 1, not chosen"""
    x,b,y=P['X'],P['B'],P['Y']; m=P.get('M'); n=P.get('N'); M=mu(m) if m else None; N=mu(n) if n else None
    anyx=[end(x)]+[x[1-s]-1-z[s] for s in (0,1)]                    # X answers any place or depth of e, on either side
    if lay=='I':
        for q in (0,1):
            for r in (0,1): yield '%d%d'%(q,r),[long(m),end(x),end(y),m[q]-2-(M+1),x[1-q]-1-(M+1+b[q]),y[1-r]-1-(z[r]+x[r])]
    if lay=='S':
        for s in (0,1):
            for w,c in finish('e',None,None,m,M,b,y): yield 's%d'%s+w,[end(x),x[1-s]-1-(m[s]+z[s])]+c
    if lay=='L0': yield from finish('e',None,None,m,M,plus(b,x),y)
    if lay=='L1':
        for r in (0,1):
            for w,c in finish('dp',1-r,z[r]+x[r],m,M,plus(x,b),y): yield 'r%d'%r+w,anyx+c
    if lay=='L2':
        u=plus(x,b,m)
        for s in (0,1):
            q=1-s; lo=x[s]+b[s]+M; hi=x[s]+b[s]+m[s]-2
            for l in (0,1):
                yield 'd%d%d'%(s,l),anyx+[long(m),long(n),end(y)]+window(lo,hi,N,n[q]-2)+[y[1-l]-1-(1+u[l])]
                yield 'p%d%d'%(s,l),anyx+[long(m),long(n),end(y)]+[hi-lo-1,n[q]-1-N-(lo+1)]+[y[1-l]-1-(n[l]-1+u[l])]
    if lay=='L4':
        u=plus(x,b,m)
        for r in (0,1):
            D2=z[r]+x[r]
            for s in (0,1):
                for w,c in finish('dp',1-s,m[s]-1-k01,n,N,u,y): yield 'far%d%d'%(r,s)+w,anyx+[long(m),D2-M,m[1-r]-2-D2]+c
            for w,c in finish('e',None,None,n,N,u,y): yield 'near%d'%r+w,anyx+[long(m),D2-1,m[1-r]-1-M-D2]+c
    if lay=='L6':
        u=plus(x,b,m)
        for s in (0,1):
            hi=m[s]-1-M; q=1-s
            for l in (0,1): yield 'd%d%d'%(s,l),anyx+[long(m),long(n),end(y),hi-N-1,n[q]-2-N-1,y[1-l]-1-(1+u[l])]
            for w,c in finish('e',None,None,n,N,u,y): yield 'e%d'%s+w,anyx+[long(m),hi-1]+c
    if lay=='L7':
        u=plus(x,b,m)
        for e in (0,1):
            for s in (0,1):
                lo=x[s]+1; hi=x[s]+m[s]-1-M; q=1-s; base=[end(x),x[1-e]-1-(m[e]+z[e]),long(m),long(n),end(y)]
                for l in (0,1):
                    yield 'd%d%d%d'%(e,s,l),base+window(lo,hi,N,n[q]-2)+[y[1-l]-1-(1+u[l])]
                    yield 'p%d%d%d'%(e,s,l),base+[hi-lo-1,n[q]-1-N-(lo+1)]+[y[1-l]-1-(n[l]-1+u[l])]
    if lay=='W':
        for q in (0,1):
            for r in (0,1):
                for w,c in finish('dp',1-r,z[r]+x[r],n,N,plus(x,b,m),y): yield '%d%d'%(q,r)+w,[end(x),long(m),m[q]-2-(M+1),x[1-q]-1-(M+1+b[q])]+c
    if lay=='R2':
        for q in (0,1):
            for w,c in finish('e',None,None,n,N,plus(b,m),y): yield '%d'%q+w,[end(x),long(m),m[q]-2-(M+1),x[1-q]-1-(M+1+b[q]+n[q])]+c

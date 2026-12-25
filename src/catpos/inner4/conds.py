"""INNER4: the size conditions of section 2, one function per layout. Used by sizes.py (with linear expressions) and by test_conds.py (with numbers).
A piece is a pair (nodes on R, nodes on O). Every function returns a list of (name, [c1, c2, ...]); the option works as soon as all c >= 0.
be[s] = place inside B of a step of side s whose value is not chosen (only its parity is); K(lo,hi) = a number in lo..hi, not chosen. mu(M) >= threshold of M."""
RO='RO'
def M27(m): return m[0]-18               # 18 nodes on R: at least 27 nodes, at least 18 steps
def END(p): return p[0]-13               # 13 nodes on R: at least 18 nodes (Statement N)
def add(*ps): return (sum(p[0] for p in ps[1:])*1+ps[0][0] if len(ps)>1 else ps[0][0], sum(p[1] for p in ps[1:])*1+ps[0][1] if len(ps)>1 else ps[0][1])
def last(M,D,q,y,u,mu,how):
    """last long piece M; its first step (side q) is asked for depth D (how 'dp'), or for depth 0 and 1 (how 'e'); u = nodes above M and below Y"""
    out=[]
    for l in (0,1):
        m=mu(M)
        if 'e' in how: out.append(('e'+RO[l],[M27(M),M[l]-2-(m+1),y[1-l]-1-(m+1+u[l])]))
        if 'd' in how: out.append(('d'+RO[l],[M27(M),D-m,M[q]-2-D,y[1-l]-1-(1+u[l])]))
        if 'p' in how: out.append(('p'+RO[l],[M27(M),D-1,M[q]-1-m-D,y[1-l]-1-(M[l]-1+u[l])]))
    return out
def pre(name,cs,opts): return [(name+n,cs+c) for n,c in opts]
def deep(x,be): return [END(x),x[1]-1-be[0],x[0]-1-be[1]]                  # X long enough for every place or depth of e in B, whichever side e is on; X ends on the other side
def L0(x,b,m,y,be,mu,K): return pre('L0',[END(y)],last(m,None,None,y,add(b,x),mu,'e'))                                         # X: Lemma 2
def S(x,b,m,y,be,mu,K): return [o for s in (0,1) for o in pre('S'+RO[s],[END(x),END(y),x[1-s]-1-(m[s]+be[s])],last(m,None,None,y,b,mu,'e'))]                 # s = side of e
def L1(x,b,m,y,be,mu,K): return [o for s in (0,1) for o in pre('L1'+RO[s],deep(x,be)+[END(y)],last(m,be[s]+x[s],1-s,y,add(x,b),mu,'dp'))]                     # s = side of f
def L2(x,b,m2,m3,y,be,mu,K):
    O=[]; u=add(x,b,m2)
    for t in (0,1):                                                         # t = side of M2's last step; D in lo..hi
        lo=x[t]+b[t]+mu(m2); hi=x[t]+b[t]+m2[t]-2; q=m3[1-t]; p=deep(x,be)+[END(y),M27(m2),M27(m3),hi-lo-1]; m=mu(m3)
        for l in (0,1):
            O.append(('L2d'+RO[t]+RO[l],p+[hi-m-1,q-2-lo-1,q-2-m-1,y[1-l]-1-(1+u[l])]))
            O.append(('L2p'+RO[t]+RO[l],p+[q-1-m-lo-1,y[1-l]-1-(m3[l]-1+u[l])]))
    return O
def L4(x,b,m2,m3,y,be,mu,K):
    O=[]; u=add(x,b,m2); m=mu(m2)
    for s in (0,1):                                                         # s = side of f
        D=be[s]+x[s]; p=deep(x,be)+[END(y),M27(m2)]
        for t in (0,1): O+=pre('L4d'+RO[s]+RO[t],p+[D-m,m2[1-s]-2-D],last(m3,m2[t]-1-K(0,1),1-t,y,u,mu,'dp'))
        O+=pre('L4p'+RO[s],p+[D-1,m2[1-s]-1-m-D],last(m3,None,None,y,u,mu,'e'))
    return O
def L6(x,b,m2,m3,y,be,mu,K):
    O=[]; u=add(x,b,m2)
    for t in (0,1):
        hi=m2[t]-1-mu(m2); q=m3[1-t]; p=deep(x,be)+[END(y),M27(m2),M27(m3)]; m=mu(m3)
        for l in (0,1): O.append(('L6d'+RO[t]+RO[l],p+[hi-2,hi-m-1,q-4,q-2-m-1,y[1-l]-1-(1+u[l])]))
        O+=pre('L6'+RO[t],p+[hi-1],last(m3,None,None,y,u,mu,'e'))
    return O
def L7(x,b,m2,m3,y,be,mu,K):
    O=[]; u=add(x,b,m2)
    for s in (0,1):                                                         # s = side of e, t = side of M2's last step
        for t in (0,1):
            hi=x[t]+m2[t]-1-mu(m2); q=m3[1-t]; p=[END(x),END(y),M27(m2),M27(m3),x[1-s]-1-(m2[s]+be[s]),m2[t]-1-mu(m2)-2]; m=mu(m3)
            for l in (0,1):
                O.append(('L7d'+RO[s]+RO[t]+RO[l],p+[q-2-(x[t]+1)-1,hi-m-1,q-2-m-1,y[1-l]-1-(1+u[l])]))
                O.append(('L7p'+RO[s]+RO[t]+RO[l],p+[q-1-m-(x[t]+2),y[1-l]-1-(m3[l]-1+u[l])]))
    return O
def W(x,m1,b,m2,y,be,mu,K):
    O=[]; m=mu(m1)
    for q in (0,1):                                                         # q = side of M1's first step, s = side of f
        for s in (0,1): O+=pre('W'+RO[q]+RO[s],[END(x),END(y),M27(m1),m1[q]-2-(m+1),x[1-q]-1-(m+1+b[q])],last(m2,be[s]+x[s],1-s,y,add(x,b,m1),mu,'dp'))
    return O
def R2(x,m1,b,m2,y,be,mu,K):
    m=mu(m1); return [o for q in (0,1) for o in pre('R'+RO[q],[END(x),END(y),M27(m1),m1[q]-2-(m+1),x[1-q]-1-(m+1+b[q]+m2[q])],last(m2,None,None,y,add(b,m1),mu,'e'))]
def I(x,m,b,y,be,mu,K):
    w=mu(m); return [('I'+RO[q]+RO[s],[M27(m),END(x),END(y),m[q]-2-(w+1),x[1-q]-1-(w+1+b[q]),y[1-s]-1-(be[s]+x[s])]) for q in (0,1) for s in (0,1)]          # q = side of M's first step, s = side of f
ORDER={'L0':'XBMY','S':'XBMY','L1':'XBMY','L2':'XBMNY','L4':'XBMNY','L6':'XBMNY','L7':'XBMNY','W':'XMBNY','R2':'XMBNY','I':'XMBY'}
F={'L0':L0,'S':S,'L1':L1,'L2':L2,'L4':L4,'L6':L6,'L7':L7,'W':W,'R2':R2,'I':I}

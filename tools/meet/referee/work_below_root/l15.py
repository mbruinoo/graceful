# Referee A's own check of Lemmas 14, 15 and of the tracks of section 6.
def dig(p,w,s):            # add s to every ternary digit
    r=0;m=1
    while m<w:
        r+=((p//m%3+s)%3)*m; m*=3
    return r
P=lambda p,w:dig(p,w,1)
def theta(p,u):            # first stage, a odd
    r=P(p,u)
    if p%3==1:
        d1=p//3%3
        r+=(((d1-1)%3)-((d1+1)%3))*3
    return r

def small(u,d,case):
    """small stages of Lemma 15: list of (rowsize, newsize, edges); plus data"""
    q=(u-1)//2
    a,b=(0,d-3) if case=='X' else (d-3,0)
    S=[];own=[]
    if a%2==0:
        v=q; own=[q+e*t for t in range(1,a//2+1) for e in(1,-1)]
        e={(p,P(p,u)) for p in range(u) if p not in own}
        e|={(q,P(p,u)) for p in own}
        e|={(q,u+i) for i in range(b+1)}
        E=[(p,P(p,u)) for p in range(u) if p not in own]+[(q,P(p,u)) for p in own]+[(q,u+i) for i in range(b+1)]
    else:
        v=q+1; own=[q+2]+[v+e*9*t for t in range(1,(a-1)//2+1) for e in(1,-1)]
        assert all(0<=x<u for x in own) and len(set(own+[v,q]))==len(own)+2
        given=set(own)|{q}
        E=[(p,theta(p,u)) for p in range(u) if p not in given]+[(v,theta(p,u)) for p in given]+[(q,u)]
    assert all(0<=x<u for x in own+[v]) and len(set(own+[v]))==len(own)+1
    S.append((u,u+1+b,E))
    q3=(3*u-1)//2
    for h in range(q+1,q3+1):
        off=b if h==q+1 else 0
        S.append((2*h+off,2*h+1,[(off+i,h+1+i) for i in range(h)]+[(off+h+i,i) for i in range(h)]))
        if h<q3:
            S.append((2*h+1,2*h+2,[(h+i,i) for i in range(h+1)]+[(i,h+1+i) for i in range(h+1)]))
    w=3*u
    if case=='O':
        S.append((w,w,[(x,P(x,w)) for x in range(w)]))
    else:
        S.append((w,w+1,[(x,P(x,w)) for x in range(w)]+[(q3,w)]))
        S.append((w+1,w,[(p,P(p-1,w)) for p in range(1,w+1)]))
    need=[v]+own
    if case=='X':
        inv=lambda y:dig(y,u,-1)
        need+=[inv(i) for i in range(b)]+[inv(q+b)]
    return S,v,own,b,need

def run(u,d,case,g,verbose=False):
    S,v,own,b,need=small(u,d,case)
    w0=g*u
    # nodes: row0 = old row; strand i has its own old piece
    A,A2,F=0,0,(w0-1)//2     # balance F=A+A'+q
    row=list(range(w0)); nid=w0
    side={i:0 for i in row}; up={i:1 for i in row}; down={i:0 for i in row}
    adj={i:[] for i in row}; s=0; nstage=0
    for n1,n2,E in S:
        assert len(row)==n1*g,(len(row),n1*g)
        new=list(range(nid,nid+n2*g)); nid+=n2*g
        for z in new: adj[z]=[];up[z]=0;down[z]=0;side[z]=1-s
        places=[]
        for x,y in E:
            for al in range(g):
                i=x*g+al;j=y*g+P(al,g)
                assert 0<=i<n1*g and 0<=j<n2*g,("range",i,j)
                places.append(A+i+A2+j)
                a_,b_=row[i],new[j]; adj[a_].append(b_);adj[b_].append(a_);down[a_]+=1;up[b_]+=1
        assert sorted(places)==list(range(F,F+len(places))),("places",u,d,case,g,nstage,min(places),F)
        F+=len(places); A,A2=A2,A+n1*g; row=new; s=1-s; nstage+=1
    assert len(row)==3*u*g and F==A+A2+(3*u*g-1)//2,"balance"
    assert nstage<=2*u+2
    # forest and pieces
    par=list(range(nid))
    def fd(x):
        while par[x]!=x: par[x]=par[par[x]];x=par[x]
        return x
    for x in adj:
        for y in adj[x]:
            if x<y:
                rx,ry=fd(x),fd(y); assert rx!=ry,"cycle"; par[rx]=ry
    old=[fd(i) for i in range(w0)]; assert len(set(old))==w0,"old pieces joined"
    assert all(up[z]<=1 for z in range(nid))
    V=[v*g+al for al in range(g)]
    for z in V: assert down[z]==d-1,("vdeg",down[z])
    final=set(row)
    ends={z for z in range(nid) if z not in final and up[z]+down[z]==1}
    for z in range(nid):
        if z in final or z in V or z in ends: continue
        assert up[z]+down[z]==2,("deg",z,up[z],down[z])
    assert all(down[z]==0 for z in final)
    # leaves
    assert len(ends)==g*(d-2),("leafcount",len(ends),g*(d-2))
    Ls={side[z] for z in ends}
    assert Ls=={0 if case=='O' else 1},("leafside",Ls)
    # components
    comp={}
    for z in range(nid): comp.setdefault(fd(z),[]).append(z)
    Vs=set(V)
    used=[]
    for r,c in comp.items():
        nv=sum(z in Vs for z in c); nl=sum(z in ends for z in c)
        assert nv+nl<=1,("two special in a piece",nv,nl)
        olds=[z for z in c if z<w0]; fin=sum(z in final for z in c)
        if olds:
            assert len(olds)==1
            used_=nv+nl
            if used_: used.append(olds[0])
        else:
            mids=[z for z in c if up[z]==0]; assert len(mids)==1
            if nv+nl==0: assert fin==2,("new piece not arc",fin)
    want=sorted(x*g+al for x in need for al in range(g))
    # strand-wise: old strands that end in v or a leaf are exactly the needed positions
    assert len(set(want))==len(want),"needed positions coincide"
    assert sorted(used)==want,("strands",sorted(used)[:10],want[:10])
    return nstage

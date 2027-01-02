# 5.6, the averaging step at small true parameters: J, L with 0.8h/(J^2 L) >= ln(24J), heights at random (not dealt evenly).
# Components of 1..L nodes, each node: input 4t, maybe a task (input or output), maybe an edge to C; inner edges; single leaves.
import numpy as np, math, sys
rng=np.random.default_rng(1); ok=True
for J,L,h in ((20,7,30000),(20,7,120000),(40,7,110000),(40,10,160000)):
    assert .8*h/(J*J*L)>=math.log(24*J)
    worst=worstf=0
    for trial in range(40):
        W=600*J*h; R=W//(5*J); un=W/(20*J)
        size=[]; s=0
        while s<h: c=int(rng.integers(1,L+1)) if trial%2 else L; size.append(c); s+=c
        size=np.array(size); C=len(size); z=(2*rng.integers(0,J,C)+1)/(2*J)
        comp=np.repeat(np.arange(C),size); first=np.r_[0,np.cumsum(size)[:-1]]; M=len(comp); idx=np.arange(M)-first[comp]
        col=idx%2 if trial%4<2 else (idx>0)*1                 # paths, or stars
        par=np.where(idx==0,-1,np.arange(M)-1 if trial%4<2 else first[comp])
        f=np.where(col==0,z[comp],1-z[comp]); t=np.round(f*W+rng.uniform(-un,un,M)).astype(np.int64)
        dep={0:[],1:[]}; rem={0:[],1:[]}; phi={0:[],1:[]}
        def add(l,d,e,p): dep[l].append(d); rem[l].append(e%4); phi[l].append(p)
        add(0,4*t,0*t,f)
        k=rng.integers(0,4,M); j=rng.integers(1,R,M)          # tasks; every node may have one
        for kind,l,sg in ((0,1,1),(1,1,-1),(2,0,1)):
            m=k==kind; add(l,4*t[m]+sg*j[m],sg*j[m],f[m])
        m=rng.random(M)<.7; c=rng.integers(-R,R,M); add(1,4*t[m]+c[m],c[m],f[m])
        m=par>=0; d=4*np.abs(t[m]-t[par[m]]); add(1,d,0*d,np.abs(f[m]-f[par[m]]))
        S=2*h; zz=(2*rng.integers(0,J,S)+1)/(2*J); e=rng.integers(0,4,S); x=np.round(4*zz*W+rng.uniform(-W/(5*J),W/(5*J),S)).astype(np.int64)//4*4+e; c=rng.integers(-R,R,S)
        add(0,x,e,zz); add(1,x+c,x+c,zz)
        for l in (0,1):
            D=np.concatenate(dep[l]); E=np.concatenate(rem[l])
            assert D.min()>R and D.max()<4*W and (D%4==E).all()
            for e in range(4):
                v=np.sort(D[E==e]); s=len(v); assert s<=7*h
                n1=np.arange(1,s+1); tgt=s*np.minimum(1,v/(4*W)); dev=max(np.abs(n1-tgt).max(),np.abs(n1-1-tgt).max())
                worst=max(worst,dev/(10*h/J))
    print(f"J={J} L={L} h={h}: largest error / (10h/J) = {worst:.3f} over 40 draws"); ok&=worst<=1
sys.exit(0 if ok else 1)

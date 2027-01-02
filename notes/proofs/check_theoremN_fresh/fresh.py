# Fresh reader, Theorem N. Written from theoremN_B.md. Of the earlier programs only constants.py had been read before.
import itertools, random
from fractions import Fraction as Q
T=lambda a:Q(10)**a
pos=lambda x:x if x>0 else 0
random.seed(7)

# 1. Inequalities of 6.4/6.5 as printed, and what is needed instead (regime II, in exact fractions).
gam,H,D,J,B0,th,h0=T(-30),T(22),T(33),T(206),T(1810),T(-191),T(4400)
def say(name,ok): print("  %-78s %s"%(name,"true" if ok else "FALSE"))
print("1. constants")
kmin,kmax=3*T(8),T(11)                       # k/u
say("printed: N/k <= h  (even at the largest k, N >= hu/gamma)", 1/gam/kmax<=1)
say("needed : N/k <= H h  (smallest k, N <= 1.02hu/gamma)", Q(102,100)/gam/kmin<=H)
say("needed : N/k <= D h", Q(102,100)/gam/kmin<=D)
say("printed: 7m(sigma+2Ju) <= 2mu/gamma", 14*J<=2/gam)
say("needed : 7m(0.2u/gamma+2Ju) <= theta^2 k^2/100", 7*(Q(2,10)/gam+2*J)/B0<=th**2*kmin**2/100)
say("needed : inner costs 2d0(sigma1+2Ju) <= theta^2 k^2/100", (Q(102,100)/gam/(16*h0)+2*J)/h0/kmin<=th**2/100)
say("printed: r >= 4*10^7 in the spans (tau = 10^10 Lambda)", T(10)/256>=4*T(7))
say("needed : 0.99*(tau/256L)^2/8 >= 10^-7 tau^2/L^2", Q(98,100)/(256**2*8)>=T(-7))
say("last gap J >= J0(2+36theta)w/u, w <= 10^11u", J>=Q(101,1)/th*Q(21,10)*kmax)

# 2. Low part, starts A and B, and (W) against the definition, with side stretches hanging everywhere.
def squares(f):                              # paths by rounds: list of (x,y)
    e=[]; U=V=0
    for r in range(f):
        blocks=[range(V-r,V+r+1),range(V+r+1,V+3*r+2)]
        for b in blocks:
            for i,x in enumerate(b): e.append((x,V+(i+r)%(2*r+1)))
        V+=2*r+1
    assert {x for x,_ in e}==set(range(f*f+f)) and {y for _,y in e}==set(range(f*f))
    assert sorted(x+y for x,y in e)==list(range(2*f*f))
    return e
def comp(edges,start):                       # edges on the path through node start
    adj={}
    for x,y in edges:
        adj.setdefault(('X',x),[]).append(('Y',y)); adj.setdefault(('Y',y),[]).append(('X',x))
    seen={start}; st=[start]
    while st:
        a=st.pop()
        for b in adj[a]:
            if b not in seen: seen.add(b); st.append(b)
    return seen,adj
def W_def(nodes,sums,t):                     # definition with full lists minus the fixed ones
    return t-2*sum(pos(t-p) for _,p in nodes)+sum(pos(2*t-s) for s in sums)
def W_formula(stretches,t):
    w=-t
    for path in stretches:                   # places from the upper to the lower end
        w+=pos(t-path[0])-pos(t-path[-1])
        for a,b in zip(path,path[1:]):
            i,j=min(a,b),max(a,b)
            if i<t<j: w-=min(t-i,j-t)
    return w
tests=0; lowA=[]; lowB=[]
for start in 'AB':
  for f in (5,8,12):
    for d in ((0,1,2,3,7,2*f*f-1,6*f*f) if start=='A' else (6*f*f,6*f*f+1,7*f*f)):
      P0=10*f*f; step=max(1,f*f//4); nodes=set(); sums=[]; stretches=[]
      def add(path):
          stretches.append([p for _,p in path]); 
          for a,b in zip(path,path[1:]):
              assert a[0]!=b[0]; sums.append(a[1]+b[1])
          nodes.update(path)
      oth={'X':'Y','Y':'X'}
      c0='X' if (start=='B' or d%2==0) else 'Y'
      zig=[((c0 if i%2==0 else oth[c0]),i//2) for i in range(d+1)]
      if start=='A':
          p=d//2; oy=p+d%2; assert zig[-1]==('X',p)
          sq=[(x+p,y+oy) for x,y in squares(f)]; top=p+f*f+f
          assert sorted(x+y for x,y in sq)==list(range(d,d+2*f*f))
          seen,adj=comp(sq,('X',p)); assert len(adj[('X',p)])==2
          arms=[]
          for s in adj[('X',p)]:
              a=[('X',p),s]
              while True:
                  nx=[b for b in adj[a[-1]] if b!=a[-2]]
                  if not nx: break
                  a.append(nx[0])
              assert len(a)-1<=2*f and a[-1][0]=='X' and a[-1][1]>=top-2*f
              arms.append(a)
          free_paths=f-1
      else:
          oz=(d+1)//2; ox=d//2+1
          sq=[(x+ox,y+oz) for x,y in squares(f)]
          assert sorted(x+y for x,y in sq)==list(range(d+1,d+1+2*f*f))
          assert ox+f*f+f-1<d; free_paths=f
          arms=[]
      # climbs
      used_p=set(nodes)|set(zig)|{('X',x) for x,_ in sq}|{('Y',y) for _,y in sq}
      used_s=set(range(d+2*f*f+1))
      if start=='B': used_p.add(('Y',d))
      def go(path,lo,hi):
          c=oth[path[-1][0]]; L=list(range(lo,hi+1)); random.shuffle(L)
          for q in L:
              if (c,q) not in used_p and q+path[-1][1] not in used_s:
                  used_p.add((c,q)); used_s.add(q+path[-1][1]); path.append((c,q)); return
          assert 0,"no room"
      tops=[]
      ways=arms if start=='A' else [zig[:]]
      for a in ways:
          if start=='B': go(a,d//2+2*f*f+2,d//2+2*f*f+max(2,f*f//10)+2)
          while a[-1][1]<P0-2*step: go(a,a[-1][1]+step,a[-1][1]+step+step//4)
      if start=='A': add(zig) if d else nodes.add(zig[0])
      # ends of ways go to children above P0; hanging stretches at v (or at x, u) and at random low nodes
      Lam=20*f*f; q=2
      for a in ways:
          go(a,P0+q*Lam,P0+q*Lam+Lam//8); q+=1; add(a)
      low=[zig[0]]+random.sample(zig,min(4,len(zig)))+[random.choice(a[:-1]) for a in ways]
      if start=='B': add([zig[0],('Y',d)]); low+= [('Y',d)]*2
      for s in low:
          a=[s]
          for _ in range(random.choice((0,0,2,3))): go(a,P0+q*Lam+Lam//4,P0+q*Lam+Lam//2)
          go(a,P0+q*Lam,P0+q*Lam+Lam//8); q+=1; add(a)
      # interior principal nodes of a way: telescoping, so no cut is needed in the formula
      assert len(sums)==len(set(sums))
      fs=set(range(d+2*f*f+(start=='B')))-set(sums)
      # cover at b0: free paths, first free places and sums
      fx=[x for x in range(P0) if ('X',x) not in nodes]; fy=[y for y in range(P0) if ('Y',y) not in nodes]
      freesq=[(x,y) for x,y in sq if x+y not in sums or start=='B']
      b0=len(freesq)//2
      assert {x for x,_ in freesq}==set(fx[:b0+free_paths]) and {y for _,y in freesq}==set(fy[:b0])
      assert sorted(x+y for x,y in freesq)==[s for s in range(4*P0) if s not in set(sums)][:2*b0]
      t0=fx[b0]; W0=W_def(nodes,sums,t0)
      for t in list(range(1,P0+q*Lam,7)):
          assert W_def(nodes,sums,t)==W_formula(stretches,t); tests+=1
      m=min(W_def(nodes,sums,t) for t in range(t0,P0+1))/f/f
      (lowA if start=='A' else lowB).append(m)
      if start=='B': assert abs(W0-f*f)<=2
print("2. low parts: %d heights, W = (W) at each; squares are the cover at b0."%tests)
print("   least W/f^2 from b0 to P0: A %.2f, B %.2f (page, for f large: 0.5 and 1)"%(min(lowA),min(lowB)))

# 3. Identities: (I3), and (I4') by degree counts on random data.
C2=lambda x:x*(x-1)//2
for V in range(0,40):
  for k in range(1,12):
    for D_ in range(-9,10):
      U=V+k-1+D_; assert C2(U)+C2(U-2*k+1)+2*C2(V)-C2(U+V-k)==k*(k-1)+C2(D_)
print("3. (I3) holds for U-V = k-1+Delta")

# 4. Inner opening by rounds to state k, meeting with an abstract outer opening, the end i.
for k in range(3,40):
  for exc in (0,):
    e=squares(k); Vin=k*k; Xin=Vin+k; p=2*k-1
    deg={}
    for x,y in e: deg[x]=deg.get(x,0)+1
    ends=[x for x in deg if deg[x]==1]; assert sorted(ends)==list(range(Xin-2*k,Xin))
    seen,_=comp(e,('X',Xin-2*k)); assert len(seen)==3
    for Dl in (-4,-1,0,3):
      V=5*k+random.randrange(50); U=V+k-1+Dl; n1=U+V; n2=Xin+Vin; N=n1+n2-1; ystar=V+p
      right=lambda x:V+Xin-1-x
      left=lambda y:U+Vin-1-y
      assert right(Xin-2*k)==ystar
      L=[abs(N-right(x)-left(y)) for x,y in e]
      outer=[N-s for s in range(n1-k)]       # paid by the outer opening, e-i among them
      join=[N-(U-p+i+V+(i+k-1)%p) for i in range(p)]
      assert sorted(L+outer+join)==list(range(1,N+1))
      assert {right(x) for x in ends}=={V+j for j in range(p)}|{ystar}
print("4. rounds to k<40: lengths 1..N once each; i = y* is the lowest end, on a path of two edges")

# 5. Two stars, a=2, b=1, joined by w: w never on 0; with a bare path of s edges at w, w on 0 and far end.
def zero_nodes(n,edges):
    adj=[[] for _ in range(n)]
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    res=set()
    for r in range(n):
        order=[(r,None)]; seen={r}
        for a,_ in order:
            for b in adj[a]:
                if b not in seen: seen.add(b); order.append((b,a))
        lab={r:0}
        def rec(i,us,ud):
            if i==n: return True
            b,a=order[i]
            for x in range(1,n):
                dd=abs(x-lab[a])
                if not us>>x&1 and not ud>>dd&1:
                    lab[b]=x
                    if rec(i+1,us|1<<x,ud|1<<dd): return True
            return False
        if rec(1,1,0): res.add(r)
    return res
base=[(0,1),(0,2),(1,3),(1,4),(2,5)]         # w=0, centres 1 (two leaves), 2 (one leaf)
for s in range(0,5):
    ed=base+[((0 if i==0 else 5+i),6+i) for i in range(s)]
    z=zero_nodes(6+s,ed); far=5+s
    print("5. s=%d: nodes that cannot carry 0: %s%s"%(s,sorted(set(range(6+s))-z),"  (far end is node %d)"%far if s else "  (w is node 0)"))

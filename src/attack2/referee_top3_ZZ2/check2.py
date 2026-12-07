from common import *
import glob, random, re, collections
def Dform(x1,x2,x3):
    t = dtype(x1,x2,x3)
    return {'uu': x1+x2, 'ud': x1+2*x3-x2, 'du': 3*x2-x1, 'dd': x2+2*x3-x1}[t]
def lowform(x1,x2,x3):  # per-type lower bound claimed
    t = dtype(x1,x2,x3)
    return {'uu': 3*x1-x3, 'ud': 3*x1-x2, 'du': 3*x2-x1, 'dd': 3*x3-x1}[t]
def D(x1,x2,x3): return x2+x3-abs(x1-x2)-abs(x2-x3)
tot=0; fails=collections.Counter(); sumbad=0; typecount=collections.Counter(); tight=0
for fn in sorted(glob.glob('/tmp/claude-0/zz/b_*.txt')):
    mm = re.match(r'.*b_(\d+)_(\d+)\.txt', fn); m=int(mm.group(1)); k=int(mm.group(2))
    bl = read_blocks(fn)
    if not bl: continue
    nl=0
    for b in bl:
        s=0
        assert valid(b,m)
        for (x1,x2,x3) in b:
            d=D(x1,x2,x3); s+=d; nl+=1
            if d != Dform(x1,x2,x3): fails['Dformula']+=1; print('Dformula fail',m,k,(x1,x2,x3))
            if d < 3*min(x1,x2,x3)-max(x1,x2,x3): fails['ineq']+=1; print('ineq fail',(x1,x2,x3))
            if d < lowform(x1,x2,x3): fails['typebound']+=1; print('typebound fail',(x1,x2,x3))
            typecount[dtype(x1,x2,x3)]+=1
        if s!=0: sumbad+=1
    tot+=nl
    print(f'm={m} k={k} blocks={len(bl)} legs={nl}')
print('total legs',tot,'fails',dict(fails),'sumD!=0 blocks',sumbad,'type counts',dict(typecount))
# random triples satisfying only L1>L2>L3>0 (x1>0)
random.seed(1); f=collections.Counter(); n=0
for _ in range(2000000):
    R=random.choice([5,20,100,1000])
    x1=random.randint(1,R); x2=random.randint(1,2*R); x3=random.randint(1,2*R)
    L1,L2,L3=x1,abs(x1-x2),abs(x2-x3)
    if not (L1>L2>L3>0): continue
    n+=1
    d=D(x1,x2,x3)
    if d!=Dform(x1,x2,x3): f['Dformula']+=1
    if d<3*min(x1,x2,x3)-max(x1,x2,x3): f['ineq']+=1
    if d<lowform(x1,x2,x3): f['typebound']+=1
print('random valid triples',n,'fails',dict(f))
# exhaustive small triples w/ only L2>L3>0 (L1>L2 dropped)
f=collections.Counter(); n=0
for x1 in range(1,40):
  for x2 in range(1,80):
    for x3 in range(1,80):
      L2,L3=abs(x1-x2),abs(x2-x3)
      if not (L2>L3>0): continue
      n+=1; d=D(x1,x2,x3)
      if d<3*min(x1,x2,x3)-max(x1,x2,x3): f['ineq']+=1
      if d<lowform(x1,x2,x3): f['typebound']+=1
print('exhaustive triples (L2>L3>0 only)',n,'fails',dict(f))

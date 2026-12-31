"""Fresh reader: ranges of section 7 in exact fractions, from the statements alone. Lengths are divided by eps*s."""
from fractions import Fraction as Fr
def meet(*I): return max(i[0] for i in I), min(i[1] for i in I)
bad=0
def ok(name,v,least):
    global bad
    if v<least: bad+=1; print("FAILS",name,float(v))
for eps in (Fr(1,200),Fr(1,1000),Fr(1,10**5)):
  k=10*eps; om=eps/20
  for h in (Fr(0),om/2,om):
    H=Fr(1,2); al=H-eps-h; be=(1+k)*(H+eps+h)
    core=(al+4*om,be-4*om); s1=1+k
    low={}
    # relabelled surplus numbers are core numbers of both stages
    ok("surplus j",core[1]-(H+Fr(58,10)*eps),0); ok("surplus j+1",(H+Fr(42,10)*eps)-s1*core[0],0)
    G=400
    for i in range(G+1):
      # (i) kept leaf serves place z in [(1+5.1eps),1+k)
      z=1+Fr(51,10)*eps+(k-Fr(51,10)*eps)*Fr(i,G)
      a,b=meet(core,(z-H-7*eps,z-H-Fr(41,10)*eps)); ok("Q1i",(b-a)/eps,1)
      # (iii) next stage
      z=s1*(1+Fr(51,10)*eps*Fr(i,G))
      a,b=meet(core,(z-s1*(H+7*eps),z-s1*(H+Fr(41,10)*eps))); ok("Q1iii",(b-a)/eps,1)
      # (ii)
      y=H+Fr(45,10)*eps+(be-H-Fr(45,10)*eps)*Fr(i,G)
      ok("Q1ii not due",y+H+Fr(56,10)*eps-s1,0); ok("Q1ii core",core[1]-(H+Fr(58,10)*eps),0)
      # (Q2)
      y=al+(H+Fr(45,10)*eps-al)*Fr(i,G); area=0
      M=40
      u=(y-H)/eps
      for m in range(-10*1,8*M):
        x=core[0]+(core[1]-core[0])*Fr(m,8*M)
        if m<0: continue
        z=x+y
        if not(1<=z<s1): continue
        w=(eps-2*om)*2*z/2   # |x2-y2|<=2(eps-2om)z  -> y2 in z/2 +- (eps-2om)z
        a,b=meet(core,(z/2-w,z/2+w),(z-core[1],z-core[0]),(y+eps/2,Fr(9)))
        if b>a: area+=(b-a)/eps*(core[1]-core[0])/eps/(8*M)
      low['Q2']=min(low.get('Q2',99),area)
    ok("Q2 area",low['Q2'],Fr(1,20))
    # number of switches: each raises y by >= eps/2
    steps=0;y=al
    while y<H+Fr(45,10)*eps: y+=eps/2; steps+=1
    print("eps",float(eps),"h",float(h),"least Q2 area (units eps^2)",round(float(low['Q2']),3),"switches needed at worst",steps)
print("failures",bad)

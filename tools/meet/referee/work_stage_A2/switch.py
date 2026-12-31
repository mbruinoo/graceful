# s=1: for every left-over y < .5+4.5eps, is there one switch with a gain >= eps/2 ?
for eps in (0.01,0.003,0.001):
  for h in (0,eps/20):
    kap=10*eps; om=eps/20
    al=.5-eps; be=(1+kap)*(.5+eps+h); bad=0; y=al
    while y<.5+4.5*eps:
        ok=False
        for i in range(2001):
            x=al/(1+kap)+i*(be-al/(1+kap))/2000   # kept parents, stages j-1, j
            z=x+y
            if not(1<=z<1+kap): continue
            top=min(z/2+(eps-2*om)*z, be-4*om)
            y2=top
            if y2>=y+eps/2 and al<=z-y2<=be and y2>=al: ok=True;break
        bad+= not ok; y+=eps/200
    print(eps,h,"left-over values with no switch:",bad)

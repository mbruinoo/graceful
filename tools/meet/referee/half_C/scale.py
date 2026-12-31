"""The family where no plan exists at 80 pieces: all hubs of a piece in one colour. More pieces = smaller omega."""
import sys
from run2 import *
for w in (.1,.2):
  for N in (80,160,320,480):
    t=T(); [cater(t,0,5,lambda j:6 if j%2 else 0) for _ in range(N)]
    i=build(t.p,X=60,h=7,w=w,theta=.12)
    print(w,N,'n',i['n'],'steps',i['steps'],'largest |dD|/Z',round(float(i['maxDD']),3),'no plan: '+i['noplan'] if 'noplan' in i else 'plan, err %d, lawgap %.1e, err/sqrt n %.2f'%(i['err'],i['lawgap'],i['sqrt']),flush=True)

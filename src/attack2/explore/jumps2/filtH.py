import sys
for l in sys.stdin:
  x=list(map(int,l.split()))[1:]
  s=sorted(set(-v for v in x if v<0))
  if max(b-a for a,b in zip([0]+s,s))<=2: print(l,end='')

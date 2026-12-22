from feat2 import par
import sys
for fn in sys.argv[2:]:
  for l in open(fn):
    m,f,S,b,j=l.split();n=len(m)//2;f,S,b=int(f),int(S),int(b)
    x=b&~S
    if n==int(sys.argv[1]) and x: print(m,format(S,'0%db'%f),format(b,'0%db'%f))

import sys, time
from design2 import scan
P=int(sys.argv[3]) if len(sys.argv)>3 else 3
for m in range(int(sys.argv[1]), int(sys.argv[2])+1):
    O=1
    while 2*O*(O-1) < m*(m+1): O+=1
    t=time.time(); r=scan(m,m,O,P,limit=3)
    print(m,m,O,"Delta/2=",O*(O-1)-m*(m+1)//2, len(r), r[:2], round(time.time()-t,1), flush=True)

import sys, time
import design4
from frame_scan import kopt
P=int(sys.argv[3]); G=int(sys.argv[4])
for m in range(int(sys.argv[1]), int(sys.argv[2])+1):
    k=kopt(m); found=[]
    t=time.time()
    for E in range(1,k):
        O=k-E
        if 2*m*(E+2*O) <= (k-1)*(E+2*O)+E*O:
            r=design4.scan(m,E,O,P,1,G)
            if r: found.append((E,O,r[0]))
    print(m,k,len(found),found[:1],round(time.time()-t,1),flush=True)

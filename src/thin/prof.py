# prof.py L1 L2 ..: lines of the spider for every outer bracket, leg by leg from the centre outwards (last entry of a leg: the tip bracket)
import sys,subprocess,os
from spid import sp
L=list(map(int,sys.argv[1:]));s=sp(L)
r=subprocess.run(['./ends'],input=s+' | '+s,text=True,capture_output=True,env=dict(os.environ)).stdout
D={tuple(map(int,l.split()[1].split('-'))):l.split()[2] for l in r.split('\n') if l}
print('S(%s)'%','.join(map(str,L)));n=1
for l in L:
    p=0;o=[]
    for _ in range(l): o.append(D[(p,n)]);p=n;n+=1
    print('  leg %d:'%l,*o)

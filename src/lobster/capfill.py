# capfill.py HOLES R SECONDS_PER_HOLE NMAX > cones : holes with K1 = 0, arm 1: search the inner line of the cap rule (K2 = 0), then put x1 in front.
import sys,subprocess,os
from conelib import *
from cap import cap
R,PH,N2=int(sys.argv[2]),sys.argv[3],sys.argv[4]; MX=int(os.environ.get('MX','2'));S=set()
for l in open(sys.argv[1]):
    a=l.split();p=list(map(int,a[1].split(',')));x=list(map(int,a[2:]))
    if p[0]!=1 or x[0]!=0:continue
    q=p[1:];y=[0]+x[2:]
    for j in range(len(q)):           # letter j of the inner line; its arm is on the side of the first node when j is odd, its spine node when j is even
        if j%2==1 and q[j]>=1:
            r=q[:];r[j]-=1;S.add((tuple(r),tuple(y),2*j+2))
        if j%2==0 and j>0 and y[j]>=1:
            w=y[:];w[j]-=1;S.add((tuple(q),tuple(w),2*j+1))
S=sorted(S,key=lambda t:sum(t[1]))[:int(os.environ.get('MAXH','60'))]
fn=sys.argv[1]+'.inner';open(fn,'w').write(''.join(f"0 {','.join(map(str,a))} {' '.join(map(str,b))} Z{z}\n" for a,b,z in S))
o=subprocess.run(['out/cones2',str(R-1),'3','3','17',os.environ.get('L2','4000'),'0',','.join(map(str,range(0,MX+1)))],env={**os.environ,'CAP':'1','HOLES':fn,'PH':PH,'N2':N2,'WANT':'2'},capture_output=True,text=True)
print('inner',o.stderr.strip(),file=sys.stderr);seen=set()
for l in o.stdout.split('\n'):
    if l.startswith('C '):
        for e in (0,1):
            c=cap(l.split('|')[3].strip(),e);tok,na=parse(c);assert graceful(tok,na)
            W=word(tok)
            if max(W[1::2])<=MX and min(W[1::2])>=0:seen.add(show(c,tuple(W[1::2])))
print('\n'.join(sorted(seen)))

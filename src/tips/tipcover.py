# tipcover.py : which path lengths m follow, for all m, from tipstarts.txt with the ring of 2t+1 nodes (t = depth of q)?  One line per leg set and largest depth allowed.
from collections import defaultdict
W=defaultdict(set); M=defaultdict(int)
for l in open('out/ts_exact'):
    a=l.split('|'); A=tuple(map(int,a[0].split()[1:])); m=int(a[1].split()[1]); M[A]=max(M[A],m)
    for t,c in enumerate(a[2].strip()):
        if c=='1': W[A].add((m,t))
for A in sorted(W,key=lambda A:(len(A),A)):
    for T in (1,2,3):
        r={m+k*(2*t+1) for m,t in W[A] if t<=T for k in range(400)}; miss=[m for m in range(1,400) if m not in r]
        print('legs',A,'searched to m =',M[A],' depth <=',T,': every m' if not miss else ': all but '+str(miss) if len(miss)<12 else ': not settled for all m')

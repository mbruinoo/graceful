# Read enum output; report for each block: does A alternate? where not; does A start downward; short legs up/down.
import sys,subprocess
def blocks(m,j,b,cap=10**6):
    out=subprocess.run(['./enum',str(m),str(j),str(b),str(cap)],capture_output=True,text=True).stdout
    for line in out.splitlines():
        if not line.startswith('A:'): continue
        a,s=line[2:].split('|'); A=list(map(int,a.split()))
        S=[tuple(map(int,t.strip('() ').split())) for t in s.split(')') if t.strip()]
        yield A,S
if __name__=='__main__':
    m,j,b=map(int,sys.argv[1:4])
    stats={}
    for A,S in blocks(m,j,b):
        d=[1 if A[i+1]>A[i] else -1 for i in range(len(A)-1)]
        nonalt=[i for i in range(len(d)-1) if d[i]==d[i+1]]
        up=sum(1 for p,q in S if q>p)
        key=(d[0],tuple(i-len(d) for i in nonalt),up)
        stats[key]=stats.get(key,0)+1
    for k,v in sorted(stats.items()): print(k,v)

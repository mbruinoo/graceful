# three spares, stems 5 and 6: marks of all buildable lines of small trees, then the cones. usage: cover3.py path/to/famB maxdots
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor as P
X=60; st={"s":1,"p":2,"c":10**6}
def run(t):
    L,a,b=t; o=subprocess.run([sys.argv[1],"enum","star","3",str(L),str(a),str(b)],capture_output=True,text=True).stdout.splitlines()
    return t,[w.split(":")[0] for w in o[2].split()[2:] if len(w.split(":")[0])==2 and set(w.split(":")[0])<=set("spc")]
for L in (5,6):
    ts=[(L,a,b) for a in range(1,9) for b in range(a,12) if 6+L+a+b<=int(sys.argv[2])]
    got=set(); use=[]
    for (L_,a,b),M in P(4).map(run,ts):
        for m in M:
            c={(x,y) for x in range(a,X+1,st[m[0]]) for y in range(b,X+1,st[m[1]])}; c|={(y,x) for x,y in c}
            if c-got: use.append((a,b,m)); got|=c
    print("j=3 L=%d"%L,use,"missing",[(a,b) for a in range(1,X+1) for b in range(a,X+1) if (a,b) not in got][:20])

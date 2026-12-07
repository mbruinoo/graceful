import sys
k=int(sys.argv[1]); L=int(sys.argv[2]); m=L+2*k
out=[]
for line in sys.stdin:
    if '|' not in line: continue
    legs=[list(map(int,p.split())) for p in line.split('|')[1:]]
    short=[l for l in legs if len(l)==2]
    def z(v):
        best=None
        for a in range(4):
            off=3*v-a*m   # 3*(v - a m/3)
            if best is None or abs(off)<abs(best[1]): best=(a,off)
        return best
    desc=sorted([(z(a),z(c)) for a,c in short])
    cost=sum(abs(x[1])+abs(y[1]) for x,y in desc)
    seq=[0]+max(legs,key=len)
    zig=all((seq[i+1]-seq[i])*(seq[i]-seq[i-1])<0 for i in range(1,len(seq)-1))
    out.append((cost,zig,desc))
out.sort()
for o in out[:int(sys.argv[3])]: print(o)

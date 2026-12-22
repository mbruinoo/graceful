# anyj.py S JMAX : for every stored line and leaf below, which numbers J of new leaves can be put on that leaf with nothing else moved (K=0)?  Any J at all?
import sys; sys.path[:0]=['src/ready','src/skel']; from settle import *
s,JM=int(sys.argv[1]),int(sys.argv[2]); low=stored(s); T=[];key=[]
for l in low:
    for u,b in ups(re.sub(r'\d','',l.split(' |')[0])):
        for j in range(1,JM+1):
            t=task(l,u,j)
            if t: T.append(t); key.append((l,u,b,j))
o=[l.split() for l in run([O+'near','0','1','300000000'],'\n'.join(T)+'\n') if l[0]!='=']; D={}
for (l,u,b,j),w in zip(key,o): D.setdefault((l,u,b),{})[j]=w[1]=='0'
C=Counter(''.join(str(j) if d[j] else '.' for j in sorted(d)) for d in D.values()); print(s,'line-places',len(D),'with some J',sum(any(d.values()) for d in D.values())); print(C.most_common(25))
print([k for k,d in D.items() if not any(d.values())][:4])

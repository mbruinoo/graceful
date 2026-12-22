# hardest.py n... : from src/count/rows.cpp (all lines, exact): the rooted trees with deg v >= 3 with the fewest graceful labellings with v on 0, and the rows (p not a leaf) with the fewest ready lines.
import subprocess,sys
def comp(t):
    import re
    # write runs of k >= 3 leaves as Bk
    return re.sub(r'(?:\(\)){3,}',lambda m:"B%d"%(len(m.group(0))//2),t)
for n in map(int,sys.argv[1:]):
    L={};R=[]
    for l in subprocess.run(["out/rows",str(n)],capture_output=True,text=True).stdout.splitlines():
        q=l.split();t,m,d,mx,lines,_,c,dep,degp,br,lv,orb,r,i=q
        if int(d)<3: continue
        L[t]=int(lines)
        if int(dep)>0 and int(degp)>1: R.append((int(i),c))
    v=sorted((x,t) for t,x in L.items()); R.sort()
    print("n",n,"trees",len(v),"median",v[len(v)//2][0],"| fewest lines:",", ".join("%d %s"%(x,comp(t)) for x,t in v[:7]))
    print("     rows",len(R),"median",R[len(R)//2][0],"| fewest ready:",", ".join("%d %s"%(x,comp(t)) for x,t in R[:7]),flush=True)

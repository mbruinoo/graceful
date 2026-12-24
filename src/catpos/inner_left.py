import sys,collections
def sur(w):
    best=9
    for O in (0,1):
        m=c=0
        for i in range(1,len(w)-1):
            if w[i]=="0": c+=1 if i%2==O else -1
            c=max(c,0); m=max(m,c)
        best=min(best,m)
    return best
C=collections.Counter(); ex=[]; tot=0
for f in sys.argv[1:]:
    for l in open(f):
        if " step " not in l: continue
        w=l.split()[0]; k=int(l.split("missing ")[1].split(":")[0]); s=sur(w); C[s]+=k; tot+=k
        if s>1: ex.append(l.strip()[:190])
print("missing pairs by surplus:",dict(C)); print("\n".join(ex[:30]))

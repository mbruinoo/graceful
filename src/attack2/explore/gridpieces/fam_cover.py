import sys,collections,pickle
from families import load, build
fn=sys.argv[1]; k=int(sys.argv[2]); L1,L2=int(sys.argv[3]),int(sys.argv[4])
fams=load(fn,k)
good=[]
for fam,cnt in fams.items():
    if cnt<3: continue
    ok=[L for L in range(L1,L2+1) if build(fam,k,L)]
    if len(ok)>=(L2-L1)//10: good.append((fam,ok))
print(len(fams),"families seen,",len(good),"recurring")
for fam,ok in good:
    print([((str(a),str(b)),(str(c),str(d))) for (a,b),(c,d) in fam], 'L mod 6:',sorted({L%6 for L in ok}), len(ok), min(ok))
pickle.dump(good,open(f"fam{k}.pkl","wb"))

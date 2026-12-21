# hardsp.py L1 L2 ... -- TIPLEG: spider with the given leg lengths, prescribed leaf = tip of leg number TIPLEG (0-based),
# relabelled to the last vertex. Prints "n" then edges (leafpeelsa input) with FMT=sa, or one "a-b" line with FMT=chain.
import sys, os
args=sys.argv[1:]; k=args.index('--'); legs=list(map(int,args[:k])); t=int(args[k+1])
E=[]; v=1; tips=[]
for l in legs:
    prev=0
    for j in range(l): E.append((prev,v)); prev=v; v+=1
    tips.append(prev)
n=v; x=tips[t]; perm=list(range(n)); perm[x],perm[n-1]=perm[n-1],perm[x]; E=[(perm[a],perm[b]) for a,b in E]
if os.environ.get("FMT")=="chain": print(" ".join(f"{a}-{b}" for a,b in E))
else: print(n); [print(a,b) for a,b in E]

"""Cross-check: find chains with chain.cpp (mode 2) following a rule's order, convert to replay.py format, run replay.py."""
import subprocess, random, networkx as nx
from orders import *
from run import pars, fam
def chain_text(adj,o,tag):
    n=len(adj); p=pars(adj,o)
    out=subprocess.run(["./chain","2","2000000","p"],input="%d %s\n"%(n," ".join(map(str,p))),capture_output=True,text=True).stdout.split("\n")
    if out[0]!="1": return None
    steps=[list(map(int,l.split())) for l in out[1:] if l and l!="END"]
    E=[(u,v) for u in range(n) for v in adj[u] if u<v]
    lines=["TREE %s %d %d "%(tag,n,o[0])+" ".join("%d %d"%e for e in E)]
    prev=[0,1]; lines.append("START %d %d"%(o[0],o[1]))
    for st in steps:
        new=[x for x in st if x not in prev]
        lines.append(("L" if len(new)==1 else "D")+" "+" ".join("%d:%d"%(st.index(x),o[x]) for x in new)); prev=st
    lines.append("END"); return "\n".join(lines)
random.seed(1); txt=[]
for i,T in enumerate(list(nx.random_labeled_tree(14,seed=s) for s in range(6))+[nx.path_graph(9)]):
    adj=[sorted(T[v]) for v in range(len(T))]
    for rule in ("bfs_center","leaves_last","dfs_leaf"):
        o=R(adj,rule)[0]; t=chain_text(adj,o,"%s_%d"%(rule,i))
        if t: txt.append(t)
a=fam(3,3,6); t=chain_text(a,R(a,"leaves_last")[0],"fam336")
if t: txt.append(t)
open("/tmp/claude-0/s/663134360292/scratchpad/chains.txt","w").write("\n".join(txt)+"\n")
r=subprocess.run(["python3","../peelreplay/replay.py"],input="\n".join(txt)+"\n",capture_output=True,text=True); print(r.stdout[-1500:],r.stderr[-800:])

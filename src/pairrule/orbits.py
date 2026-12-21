# orbits.py: compare explore A/E outputs with all vertex/edge orbits and with end-slot orbits of reachable lines.
# usage: python3 orbits.py N pertree_N.txt anchored_N.txt startedges_N.txt
import sys
sys.setrecursionlimit(10000)
from canon import decode
def enc(r,p,A):
    return "("+"".join(sorted(enc(y,r,A) for y in A[r] if y!=p))+")"
def info(s):
    n,E=decode(s); A=[[] for _ in range(n)]
    for a,b in E: A[a].append(b); A[b].append(a)
    vo=set(enc(v,-1,A) for v in range(n))
    eo=set()
    for a,b in E:
        x,y=enc(a,b,A),enc(b,a,A); eo.add("|".join(sorted([x,y])))
    return n,A,vo,eo
if __name__=="__main__":
    N=int(sys.argv[1]); per={}
    for ln in open(sys.argv[2]):
        w=ln.split(); per[w[1]]=dict(anchors=int(w[11]),orbits=int(w[9]))
    anc={}; st={}
    for ln in open(sys.argv[3]): w=ln.split(); anc[w[0]]=set(w[2:])
    for ln in open(sys.argv[4]): w=ln.split(); st[w[0]]=set(w[2:])
    fullA=0; fullAend=0; fullE=0; badA=[]; badE=[]; leafA=0; leafAll=0
    for t,d in per.items():
        n,A,vo,eo=info(t)
        a=anc.get(t,set()); e=st.get(t,set())
        fullA += len(a)==len(vo); fullAend += len(a)==d['anchors']; fullE += len(e)==len(eo)
        if len(a)<d['anchors']: badA.append((n,t,len(a),d['anchors'],len(vo)))
        if len(e)<len(eo): badE.append((n,t,len(e),len(eo)))
    print(f"n={N} trees {len(per)}: every vertex orbit anchored throughout {fullA}; anchored-throughout = end-slot orbits {fullAend}; every start-edge orbit works {fullE}")
    for x in sorted(badA,key=lambda z:len(z[1]))[:3]: print(" anchor-throughout short:",x[2],"of",x[3],"end orbits;",x[1])
    for x in sorted(badE,key=lambda z:len(z[1]))[:3]: print(" start edges short:",x[2],"of",x[3],x[1])

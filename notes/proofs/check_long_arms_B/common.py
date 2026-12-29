"""Reader B: stretches, colours, the piece labeller and the tester (from the definition)."""
import random, subprocess, os
HERE=os.path.dirname(os.path.abspath(__file__))
NODES={0:1,1:2,2:3,3:4}
def build_stretch(word, start):
    """nodes start, start+1, ...: returns (nodes, edges, spine)"""
    nodes=[];edges=[];sp=[];n=start
    def new():
        nonlocal n; nodes.append(n); n+=1; return n-1
    for i,a in enumerate(word):
        s=new(); sp.append(s)
        if i: edges.append((sp[i-1],s))
        if a==1: edges.append((s,new()))
        elif a==2:
            x=new(); edges.append((s,x)); edges.append((x,new()))
        elif a==3:
            x=new(); edges.append((s,x)); edges.append((x,new())); edges.append((x,new()))
    return nodes,edges,sp
def colouring(nodes,edges,root):
    adj={v:[] for v in nodes}
    for u,v in edges: adj[u].append(v); adj[v].append(u)
    col={root:0}; st=[root]
    while st:
        u=st.pop()
        for v in adj[u]:
            if v not in col: col[v]=1-col[u]; st.append(v)
    assert len(col)==len(nodes), "not connected"
    return col
def counts(nodes,col):
    c=[0,0]
    for v in nodes: c[col[v]]+=1
    return c
def size(word): return sum(NODES[a] for a in word)
def mixed(word):
    L=len(word); w=word[5:max(5,L-4)]      # letters 6 .. fifth from the end
    if len(w)<2: return False
    if all(a in (1,3) for a in w): return False
    if all(a in (0,2) for a in w) and all(w[i]!=w[i+1] for i in range(len(w)-1)): return False
    return True
def no000(word): return all(word[i:i+3]!=[0,0,0] for i in range(len(word)))

_P=None
def search(nodes,edges,col,pins,restarts):
    """places for a tree or forest with pinned places, or None"""
    global _P
    if _P is None:
        _P=subprocess.Popen([os.path.join(HERE,'lab')],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    ix={v:i for i,v in enumerate(nodes)}
    msg=f"{len(nodes)} {len(edges)} {len(pins)} {restarts}\n"+" ".join(str(col[v]) for v in nodes)+"\n"
    msg+="".join(f"{ix[u]} {ix[v]}\n" for u,v in edges)+"".join(f"{ix[v]} {p}\n" for v,p in pins.items())
    _P.stdin.write(msg); _P.stdin.flush()
    out=_P.stdout.readline().split()
    if out[0]=='FAIL': return None
    return {v:int(out[i]) for i,v in enumerate(nodes)}

def check_alpha(nodes,edges,place):
    """from the definition; own colouring; returns colour map"""
    n=len(nodes); assert len(edges)==n-1, "not a tree"
    col=colouring(nodes,edges,nodes[0])
    for c in (0,1):
        ps=sorted(place[v] for v in nodes if col[v]==c)
        assert ps==list(range(len(ps))), "places wrong"
    assert sorted(place[u]+place[v] for u,v in edges)==list(range(n-1)), "sums wrong"
    lab={v:(place[v] if col[v]==0 else n-1-place[v]) for v in nodes}
    assert sorted(lab.values())==list(range(n)) and sorted(abs(lab[u]-lab[v]) for u,v in edges)==list(range(1,n)), "not graceful"
    return col

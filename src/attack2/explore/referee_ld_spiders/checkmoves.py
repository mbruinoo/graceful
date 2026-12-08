"""Replay an LD move file from the definitions and verify every step.
File: 'TREE u v u v ...', 'SEED u v' (u gets 0, v gets 1; {u,v} must be an edge of T),
then lines 'L g w' (new w at gap g) or 'D g1 g2 w1 w2' (w1 gets g1, w2 gets g2+1)."""
import sys
def main(fn):
    lines=[l.split() for l in open(fn) if l.strip()]
    xs=list(map(int,lines[0][1:])); T=set(); verts=set()
    for i in range(0,len(xs),2):
        T.add(frozenset((xs[i],xs[i+1]))); verts|={xs[i],xs[i+1]}
    u,v=map(int,lines[1][1:]); assert frozenset((u,v)) in T
    lab={u:0,v:1}; edges={frozenset((u,v))}
    def nbr_placed(w):
        ps=[p for p in lab if frozenset((p,w)) in T]
        assert w in verts and w not in lab, f"{w} not a new vertex of T"
        assert len(ps)==1, f"{w} has {len(ps)} placed neighbours"
        return ps[0]
    def graceful():
        m=len(edges); assert len(lab)==m+1
        assert sorted(lab.values())==list(range(m+1))
        L=sorted(abs(lab[a]-lab[b]) for a,b in map(tuple,edges)); assert L==list(range(1,m+1)),L
    graceful(); steps=0
    for ln in lines[2:]:
        m=len(edges)
        if ln[0]=='L':
            g,w=map(int,ln[1:]); assert 0<=g<=m+1
            p=nbr_placed(w)
            lab={z:(l+(l>=g)) for z,l in lab.items()}; lab[w]=g; edges.add(frozenset((p,w)))
        else:
            g1,g2,w1,w2=map(int,ln[1:]); assert 0<=g1<=g2<=m+1 and w1!=w2
            p1=nbr_placed(w1); p2=nbr_placed(w2)   # both joined to OLD vertices
            lab={z:(l+(l>=g1)+(l>=g2)) for z,l in lab.items()}; lab[w1]=g1; lab[w2]=g2+1
            edges|={frozenset((p1,w1)),frozenset((p2,w2))}
        graceful(); steps+=1
    assert edges==T and set(lab)==verts, "final tree is not all of T"
    print(fn,"OK: %d moves, final placement of all %d vertices is graceful"%(steps,len(verts)))
    print(" final labels:",[lab[x] for x in sorted(lab)])
main(sys.argv[1])

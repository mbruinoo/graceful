import sys
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/moves')
from core import leaves, defect, remove, core
from draw import draw
E0=tuple(sorted([(0,6),(0,7),(0,8),(1,2),(1,5),(2,7),(3,6),(4,6)]))
print(draw(E0))
def run(order):
    E=E0; names=list(range(9)); res=[]
    for o in order:
        v=names.index(o); n=len(E)+1
        assert v in leaves(E,n) and defect(E,v)==0, (o,v)
        r=[b-a for a,b in E if v in (a,b)][0]
        info={x:defect(E,names.index(x)) for x in [names[w] for w in leaves(E,n)]}
        E=remove(E,v); names.pop(v)
        print(f"  remove original {o} (current label {v}, bracket length {r}); leaf defects before (orig names): {info}")
        print(f"     -> {[(names[a],names[b]) for a,b in E]}  as labels {list(E)}")
    n=len(E)+1
    print("  final", list(E), "names", names, "leaf defects", {names[w]:defect(E,w) for w in leaves(E,n)})
    return E,names
A=run([3,4,5,8]); B=run([8,4,3,5]); print("same:",A==B, A[0]==core(E0,min))
print(draw(A[0],A[1]))

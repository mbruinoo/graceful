import sys
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/moves')
from core import leaves, defect, remove, tree
W=4
def draw(E, names=None, mark=True):
    m=len(E); n=m+1
    assert tree(list(E),n) and sorted(b-a for a,b in E)==list(range(1,m+1))
    L=leaves(E,n)
    lines=[]
    for a,b in sorted(E,key=lambda e:-(e[1]-e[0])):
        d=b-a
        s=[' ']*(W*m+1)
        for x in range(W*a,W*b+1): s[x]='-'
        s[W*a]='['; s[W*b]=']'
        lines.append(f"{d:>3}  "+''.join(s).rstrip())
    lab=[' ']*(W*m+2)
    row=''.join(f"{v:<{W}}" for v in range(n))
    lines.append("     "+row.rstrip())
    if names is not None and names!=list(range(n)):
        lines.append("was  "+''.join(f"{v:<{W}}" for v in names).rstrip())
    if mark:
        mk=''
        for v in range(n):
            if v in L:
                d=defect(E,v); mk+=f"{('R' if d==0 else 'x'+str(d)):<{W}}"
            else: mk+=' '*W
        lines.append("leaf "+mk.rstrip())
    return '\n'.join(lines)
if __name__=="__main__":
    E=tuple(sorted(eval(sys.argv[1]))); print(draw(E))

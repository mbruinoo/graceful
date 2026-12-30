# brute force: detached pieces hung at given roots; for which root residues/colours is there a labelling?
import itertools, sys
def parse(code):  # children forest "(()())(())"
    st=[[]]
    for ch in code:
        if ch=='(': st.append([])
        else: x=st.pop(); st[-1].append(x)
    return st[0]
def search(k, roots):  # roots: list of (forest, residue, colour 0 down/1 up)
    edges=[]; 
    def walk(f, plab, col):
        for ch in f:
            i=len(edges); edges.append((plab, col^1)); walk(ch, i, col^1)
    for f,c,col in roots: walk(f, ('r',c), col)
    m=len(edges); assert m%k==0; p=m//k
    lab=[0]*m; N=[p]*k; E=[p]*k
    def rec(i):
        if i==m: return True
        par,col=edges[i]; pl = par[1] if isinstance(par,tuple) else lab[par]
        for x in range(k):
            d=(x-pl)%k if col==1 else (pl-x)%k
            if N[x] and E[d]:
                N[x]-=1;E[d]-=1;lab[i]=x
                r=rec(i+1); N[x]+=1;E[d]+=1
                if r: return True
        return False
    return rec(0)
def bad(k, pieces):  # pieces: list of forests at distinct nodes
    out=[]
    for cs in itertools.product(range(k), repeat=len(pieces)-1):
        for cols in itertools.product((0,1), repeat=len(pieces)-1):
            if not search(k,[(parse(pieces[0]),0,0)]+[(parse(f),c,s) for f,c,s in zip(pieces[1:],cs,cols)]):
                out.append((cs,cols))
    return out
if __name__=="__main__":
    print(len(bad(int(sys.argv[1]), sys.argv[2:])))

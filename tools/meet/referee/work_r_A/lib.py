# codes: ( ) node, [] = y, {} = a.  Tree = (tag, [children]) ; root = v
def parse(s):
    st=[]; root=None
    for c in s:
        if c in '([{': st.append((c,[]))
        else:
            x=st.pop()
            if st: st[-1][1].append(x)
            else: root=x
    return root
R={'(':')','[':']','{':'}'}
def enc(t): return t[0]+''.join(sorted(map(enc,t[1])))+R[t[0]]
def flat(s):            # parent list, tags (preorder, v = 0)
    par=[];tag=[];st=[]
    for c in s:
        if c in '([{': par.append(st[-1] if st else -1);tag.append(c);st.append(len(par)-1)
        else: st.pop()
    return par,tag
def comes_off(edges,y): # definition: edges cover labels 0..n-1; y a leaf; delete, close the gap, all differences distinct
    n=len(edges)+1; r=[e for e in edges if y not in e]
    if len(r)!=n-2: return False
    z=lambda x:x-(x>y)
    return sorted(abs(z(a)-z(b)) for a,b in r)==list(range(1,n-1))
def graceful(edges):
    n=len(edges)+1
    return sorted({x for e in edges for x in e})==list(range(n)) and sorted(abs(a-b) for a,b in edges)==list(range(1,n))
def check(s,x,also=False): # s: code with [] ; x: labels in preorder.  full certificate check
    par,tag=flat(s); E=[(x[i],x[par[i]]) for i in range(1,len(par))]
    return x[0]==0 and len(set(x))==len(x)==len(par) and graceful(E) and comes_off(E,x[tag.index('[')]) and (not also or comes_off(E,x[tag.index('{')]))

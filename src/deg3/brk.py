"""Small helpers for branch names (nested brackets, root outermost)."""
def parse(nm):
    par=[];dep=[];st=[]
    for ch in nm:
        if ch=='(':
            v=len(par);par.append(st[-1] if st else -1);dep.append(len(st));st.append(v)
        else: st.pop()
    return par,dep
def maxdeg(nm):
    """largest number of edges at a node, the edge above the root counted"""
    par,_=parse(nm);n=len(par);d=[1]+[1]*(n-1)
    for v in range(1,n): d[par[v]]+=1
    return max(d) if n>1 else 1
def kids(nm):
    par,_=parse(nm);return sum(1 for p in par if p==0)
def sides(nm):
    _,dep=parse(nm);f=sum(1 for x in dep if x%2==0);return f,len(dep)-f

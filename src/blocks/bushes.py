"""All rooted trees on n nodes."""
def rooted(n):
    if n==1:return ('()',)
    out=set()
    def rec(left,mxs,parts):
        if left==0: out.add('('+''.join(sorted(parts))+')');return
        for k in range(min(left,mxs),0,-1):
            for s in rooted(k): rec(left-k,k,parts+[s])
    rec(n-1,n-1,[]);return tuple(sorted(out))

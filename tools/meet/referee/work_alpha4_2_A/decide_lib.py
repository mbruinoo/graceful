def colours(a):
    c=[None]*len(a);c[0]=0;st=[0]
    while st:
        x=st.pop()
        for y in a[x]:
            if c[y] is None:c[y]=1-c[x];st.append(y)
    return c
def parity(a):
    """one colour all even degree, other all odd, and m(m-1)/2 - l(l-1)/2 odd"""
    c=colours(a);m=len(a)-1
    for odd in (0,1):
        if all(len(a[v])%2==(c[v]==odd) for v in range(len(a))):
            l=c.count(odd);return (m*(m-1)//2-l*(l-1)//2)%2==1
    return False

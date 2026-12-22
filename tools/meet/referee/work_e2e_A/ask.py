"""Name, size and far of given trees (for enum one)."""
from lib import *
def parse(s):
    st=[[]]
    for c in s:
        if c=='(': st.append([])
        else: x=T(tuple(st.pop()));st[-1].append(x)
    return st[0][0]
C16='(((((()())))(()()())(())(()))())'
if __name__=='__main__':
    for s in ('((((((((())(())(()))())))(())(()))()))','('+C16+'())','('+C16+'()())'):
        t=parse(s);print(t.n,t.far,t.h,s)
    f=[2,3,4,5];n=[2,2,3,4]                    # 26 nodes: legs 4,5,7,9 under Corollary V, by sizes alone
    from itertools import permutations
    ok=[]
    for p in permutations(range(4)):
        t=0;g=True
        for x,i in enumerate(p): g=g and (t<f[i] or (x==3 and n[i]<=t<f[i]+n[i]));t+=n[i]
        if g: ok.append(p)
    print('26-node tree, orders that fit:',ok)

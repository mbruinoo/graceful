"""The write-up's four branches without slots; and trees whose branch C at v has NO slot although a line with a gap and v on 0 exists."""
from lib import *
def parse(s):
    st=[[]]
    for c in s:
        if c=='(': st.append([])
        else: x=T(tuple(st.pop()));st[-1].append(x)
    return st[0][0]
A=slots()
for s in ('(((((()())))(()()())(())(()))())','((((())(())())(()()())(())(()))())','(((((())())(()()()()()())(())(()))))'):
    t=parse(s);print(t.n,t.far,t.h,'in table to 16 nodes:',(bin(A.get(t.h,0)) if t.n<=16 else 'not covered'),s)
R=rooted(12);N=12
print('smallest rooted trees with no slot:',[(n,t.s) for n in range(1,8) for t in R[n] if t.h not in A])
for n in range(2,N+1):
    l=[(t.s,[c.s for c in t.ch if c.h not in A]) for t in R[n] if A.get(t.h,0)&1 and any(c.h not in A for c in t.ch)];e=[t for t in R[n] if any(c.h not in A for c in t.ch)]
    print('n',n,'trees with a slotless branch at v:',len(e),'of them with a gap line, v on 0:',len(l),l[:4])
if len(sys.argv)>1:                           # commands for enum one: every such tree to 11 nodes
    for n in range(9,12):
        for t in R[n]:
            if A.get(t.h,0)&1 and any(c.h not in A for c in t.ch): print(n,t.far,t.h,t.s)

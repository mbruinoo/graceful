# roots.py N: my own list of (T, v), v a dot of largest degree, T on N dots, one per symmetry class: rooted trees whose root has the largest degree
import sys
from cover import rooted
sys.setrecursionlimit(9999)
def bran(s):            # largest degree inside a branch, counting the edge up
    st=[];m=0
    for c in s:
        if c=='(':
            if st:st[-1]+=1
            st.append(1)
        else:m=max(m,st.pop())
    return m
for t in rooted(int(sys.argv[1])):
    d=0;k=0
    for c in t:
        if c=='(':
            d+=1;k+=d==2
        else:d-=1
    # root counted without an edge up
    st=[];m=0
    for i,c in enumerate(t):
        if c=='(':
            if st:st[-1]+=1
            st.append(1 if i else 0)
        else:
            x=st.pop()
            if st:m=max(m,x)
    if k>=m:print(t)

"""The family behind the 3-longest refusals: centre c with L legs of 2 nodes and one more arm c-a-b, b with two leaves x, y.
Longest a-b (b on 0, a on N), next b-x (x on N-1), then b-y (y on N-2). python3 fork_family.py maxL"""
import sys
from settle_k import answer
for L in range(1,int(sys.argv[1])+1):
    par=[]; fix=[]
    for i in range(L): par+=[0,len(par)+1]          # leg: c - p - q
    a=len(par)+1; par+=[0]; b=len(par)+1; par+=[a]; par+=[b,b]; n=len(par)+1; N=n-1
    fix=[(b,0),(a,N),(b+1,N-1),(b+2,N-2)]
    print('L',L,'n',n,'non-leaf',L+3,answer(n,par,fix,60),flush=True)

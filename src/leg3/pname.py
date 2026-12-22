# marked code of: v with j leaves and a bare path of n-1-j nodes, p = its i-th node.   python3 pname.py j i n
import sys; j,i,n=map(int,sys.argv[1:]); s=''
for k in range(n-1-j,0,-1): s=('['+s+']') if k==i else '('+s+')'
print('('+'()'*j+s+')')

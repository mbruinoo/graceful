# spiders.py N : all three-legged spiders on 4..N nodes with some leg of 2 or more, v the centre
import sys; g=lambda k:'('*k+')'*k
for n in range(4,int(sys.argv[1])+1):
    for c in range(1,n):
        for b in range(c,n):
            a=n-1-b-c
            if a>=b and a>1: print('('+g(a)+g(b)+g(c)+')')
